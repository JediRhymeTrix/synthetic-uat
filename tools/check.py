"""Verify the public evidence slice and example records with Python 3.10+."""
import csv
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]


def verify(value, label):
    if not value:
        raise SystemExit(f"Invalid {label}")


def verify_suite():
    home = root / "skills"
    ids = {"suat", "max-mode", "ultra-mode"}
    verify({p.parent.name for p in home.glob("*/SKILL.md")} == ids, "skill inventory")
    scheduling = []
    for name in sorted(ids):
        folder = home / name
        body = (folder / "SKILL.md").read_text(encoding="utf8")
        meta = (folder / "agents/openai.yaml").read_text(encoding="utf8")
        readme = (folder / "README.md").read_text(encoding="utf8")
        verify(body.startswith(f"---\nname: {name}\nlicense: MIT\ndescription: >-\n"),
               f"{name} metadata")
        verify(f"${name}" in meta and "## Install" in readme and "## Try a plan" in readme,
               f"{name} activation example")
        for page in folder.rglob("*.md"):
            for url in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding="utf8")):
                if not url.startswith("https://"):
                    verify((page.parent / url.split("#")[0]).resolve().is_relative_to(folder),
                           f"nonportable link in {name}")
        if name != "suat":
            verify("allow_implicit_invocation: false" in meta, f"{name} opt-in")
            scheduling.append(body.split("## Scheduling and safeguards\n", 1)[1])
    verify(scheduling[0] == scheduling[1], "Speedup rules diverged")
    print("Three portable skills. Shared scheduling rules agree.")


verify_suite()


def rows(name):
    with (root / f"docs/evidence/{name}.csv").open(encoding="utf8", newline="") as stream:
        records = list(csv.DictReader(stream))
    verify(all(None not in row and None not in row.values() for row in records), name)
    return records


def unique(name, key):
    items = rows(name)
    index = {item[key]: item for item in items}
    verify(len(items) == len(index), f"duplicate {key}")
    return index


packages = unique("packages", "candidate")
rounds = unique("rounds", "round")
issues = unique("issues", "id")
verify(len(packages) == 17 and set(packages) == {r["candidate"] for r in rounds.values()},
       "candidate inventory")
for k, p in packages.items():
    verify(p["files"] == ("47" if k == "R5C2-native" else "41"), k)
    verify(re.fullmatch("[0-9a-f]{64}", p["inventory_sha256"]), k)
    verify(re.fullmatch("[0-9a-f]{64}", p["desktop_sha256"]), "desktop digest")
synthetic = [r for r in packages if r != "R5C2-native"]
binary_ids = [packages[k]["desktop_sha256"] for k in synthetic]
verify(len(set(binary_ids)) == 13, "synthetic desktop count")
verify([k for i, k in enumerate(synthetic) if i and binary_ids[i] == binary_ids[i-1]]
       == ["R3-docs", "R3-docs2", "R5-closure2-docs"], "same-binary revisions")
verify(packages["R5C2-native"]["desktop_sha256"] not in binary_ids, "separate live smoke")
print("16 synthetic packages, 13 distinct desktop binaries, 3 unchanged-binary revisions")
lanes = Counter(r["lane"] for r in rounds.values())
verify(lanes == dict(fresh=5, regression=12, docs=3, blocked=1, live=1), "lanes")
kinds = Counter(i["kind"] for i in issues.values())
verify(kinds == dict(app=28, docs=11, fixture=3), "surfaces")
closed = 0
for key, finding in issues.items():
    start, end = finding["found"], finding["closed"]
    verify(rounds[start]["finder"] == finding["owner"], key)
    if end:
        verify(int(start) < int(end) and rounds[end]["finder"] == finding["owner"]
               and rounds[end]["lane"] in ("docs", "regression"), key)
        closed += 1
verify(closed == 41, "closure count")
for row in rows("coverage"):
    verify(row["round"] in rounds and row["reason"] and row["status"] in
           {"pass", "fail", "blocked", "not exercised", "not measured", "skipped"}, "coverage")
# Counts describe the selected historical evidence, not all product defects.
by_lane = Counter(rounds[i["found"]]["lane"] for i in issues.values())
verify(by_lane == dict(fresh=23, regression=15, blocked=4), "finding origins")
verify(len({i["found"] for i in issues.values()}) == 14, "rounds with new findings")
verify(all(any(i["found"] == k for i in issues.values())
           for k, r in rounds.items() if r["lane"] == "fresh"), "fresh journeys")
print("New findings by lane", dict(by_lane))

observations = rows("timing")


def interval(phase, run, first, last, start, finish):
    events = [r for r in observations if r["phase"] == phase and r["round"] == run]
    verify(events[0]["event"] == start and events[-1]["event"] == finish, phase)
    numbers = [int(r["record"]) for r in events]
    times = [int(r["elapsed_ms"]) for r in events]
    verify(numbers == sorted(set(numbers)) and (numbers[0], numbers[-1]) == (first, last),
           "record order")
    verify(times == sorted(set(times)) and times[0] == 0, "clock order")
    if phase == "schedule":
        verify(numbers == list(range(first, last + 1)), "consecutive setup records")
    return times[-1], events


for phase in ("verification", "schedule", "run"):
    pair = ("09", "13") if phase == "verification" else ("16", "17")
    verify(rounds[pair[0]]["finder"] == rounds[pair[1]]["finder"], "paired tester")

before, first_run = interval("verification", "09", 71, 83, "draft matches Sit", "verification passed")
after, repeat = interval("verification", "13", 37, 48, "draft matches Sit", "verification passed")
failures = [r for r in first_run if r["event"] == "verification failed"]
verify(len(failures) == 1 and len(repeat) == 2, "recorded failure and pass")
recovery = before - int(failures[0]["elapsed_ms"])
verify((before, after, recovery) == (796000, 152000, 608000), "draft comparison")
print(f"Draft to pass {before/1000:g}s vs {after/1000:g}s. Recovery {recovery/1000:g}s.")

manual, entries = interval("schedule", "16", 71, 123, "focus hold at start", "queue room")
preset, loaded = interval("schedule", "17", 14, 17, "load tuning example with custom queue",
                          "replace temporary example queue")
verify(sum(r["event"] == "queue room" for r in entries) == 9, "nine additions")
verify((manual, preset) == (167220, 10982), "schedule comparison")
print(f"Schedule {len(entries)} vs {len(loaded)} records. Difference {(manual-preset)/1000:g}s.")
run_a, _ = interval("run", "16", 124, 148, "run", "finish verification")
run_b, _ = interval("run", "17", 36, 63, "run", "finish verification")
verify((run_a, run_b) == (238267, 239148), "run comparison")
print(f"Execution {run_a/1000:g}s vs {run_b/1000:g}s.")

links = 0
for path in root.rglob("*.md"):
    if set(path.relative_to(root).parts) & {".git", "build", "private"}:
        continue
    for link in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', path.read_text(encoding="utf8")):
        url = link[0] or link[1]
        if url.startswith("https://"):
            continue
        name, _, anchor = url.partition("#")
        target = (path.parent / name).resolve() if name else path
        verify(target.is_relative_to(root) and target.is_file(), url)
        if anchor:
            headings = [re.sub("[^a-z0-9 -]", "", h.lstrip("# ").lower()).replace(" ", "-")
                        for h in target.read_text(encoding="utf8").splitlines() if h.startswith("#")]
            verify(anchor in headings, url)
        links += 1
for path in (root / "assets").glob("*.svg"):
    ET.parse(path)
for tool in ("demo", "lesson", "features"):
    output = subprocess.check_output([sys.executable, str(root / f"tools/{tool}.py")], text=True)
    name = "feature" if tool == "features" else tool
    verify(output == (root / f"docs/{name}-output.txt").read_text(encoding="utf8"), tool)
print(dict(lanes), dict(kinds), closed, "scoped closures")
print(links, "local links checked. Demo, lesson and packaged feature checks reproduced.")
