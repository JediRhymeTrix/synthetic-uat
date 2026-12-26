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
for tool in ("demo", "lesson"):
    output = subprocess.check_output([sys.executable, str(root / f"tools/{tool}.py")], text=True)
    verify(output == (root / f"docs/{tool}-output.txt").read_text(encoding="utf8"), tool)
print(dict(lanes), dict(kinds), closed, "scoped closures")
print(links, "local links checked. Demo and lesson reproduced.")
