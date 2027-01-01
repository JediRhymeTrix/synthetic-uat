"""Compare the original demo assertions with documented packaged outcomes.

Only build and execute the repository's own room picker in disposable folders.
No external package paths, services, user configuration or live actions.
"""
import csv
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
# Each edit leaves a runnable archive that passes the original recovery journey.
CASES = {
    "missing command in help": ("__main__.py", "confirm | cancel | status", "confirm | status"),
    "incorrect capacity": ("rooms.json", '"Cedar": 4', '"Cedar": 3'),
    "wrong confirmation feedback": ("__main__.py", 'print(f"Selected {saved}.")',
                                    'print("No selection." if saved == "Cedar" else f"Selected {saved}.")'),
    "stale guide": ("START-HERE.md", "Enter `list`", "Enter `browse`"),
}


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def freeze(folder, edit, *, compare=True):
    src = folder / "src"
    shutil.copytree(ROOT / "example", src / "example")
    (src / "tools").mkdir()
    for name in ("freeze.py", "demo.py"):
        shutil.copyfile(ROOT / "tools" / name, src / "tools" / name)
    if edit:
        name, old, new = edit
        file = src / "example" / name
        original = file.read_text(encoding="utf8")
        check(original.count(old) == 1, f"Update fixture for {name}")
        file.write_text(original.replace(old, new), encoding="utf8", newline="\n")
    # Compare against the existing recovery and identity checks on the same bytes.
    if compare:
        demo = subprocess.check_output([sys.executable, "tools/demo.py"], cwd=src,
                                       text=True, timeout=25)
    out = folder / "frozen"
    subprocess.run([sys.executable, "tools/freeze.py", str(out)], cwd=src, check=True,
                   capture_output=True, timeout=10)
    digest = hashlib.sha256((out / "SHA256SUMS").read_bytes()).hexdigest()
    if compare:
        check(demo.splitlines()[0] == f"Inventory {digest}", "Baseline inventory differs")
    return out, digest


def matches(out, digest):
    names = {"START-HERE.md", "rooms.pyz"}
    if {p.name for p in out.iterdir()} != names | {"SHA256SUMS"}:
        return False
    inventory = "".join(f"{hashlib.sha256((out / name).read_bytes()).hexdigest()}  {name}\n"
                        for name in sorted(names, key=str.casefold)).encode()
    return ((out / "SHA256SUMS").read_bytes() == inventory
            and hashlib.sha256(inventory).hexdigest() == digest)


def verify(out, digest):
    if not matches(out, digest):
        return "blocked before launch"
    guide = (out / "START-HERE.md").read_text(encoding="utf8")
    first = guide.split("1. Enter `", 1)[1].split("`", 1)[0]
    # Only the documented command from this controlled fixture enters stdin.
    result = subprocess.run([sys.executable, "rooms.pyz"], cwd=out, text=True,
                            input=f"help\n{first}\nchoose Cedar\nconfirm\nstatus\nquit\n",
                            check=True, capture_output=True, timeout=5)
    lines = result.stdout.splitlines()
    check(len(lines) == 6, "Unexpected command transcript")
    if "cancel" not in lines[1].split(" | "):
        return "missing command in help"
    if first != "list" or lines[2] == "Enter help for commands.":
        return "stale guide"
    if lines[2] != "Cedar seats 4, Maple seats 8":
        return "incorrect capacity"
    if lines[3:] != ["Review Cedar. Enter confirm or cancel.", "Selected Cedar.",
                    "Selected Cedar | Draft None"]:
        return "wrong confirmation feedback"
    return "pass"


def offline_mode(folder, digest):
    """Separate availability from default state on fresh packaged invocations."""
    check(matches(folder, digest), "Variant identity differs")
    result = subprocess.run([sys.executable, "rooms.pyz"], cwd=folder, text=True,
                            input="help\nlist\noffline\nlist\nonline\nlist\nquit\n",
                            check=True, capture_output=True, timeout=5)
    lines = result.stdout.splitlines()
    listing = "Cedar seats 4, Maple seats 8"
    available = ("offline" in lines[1].split(" | ") and lines[3:] == [
        "Directory offline.", "Directory offline. Enter online to reconnect.",
        "Directory online.", listing])
    return available, lines[2] == listing


def demonstrate_reuse():
    # Reuse only this one pure digest-format check. Never reuse an inventory or UAT.
    with (ROOT / "docs/evidence/packages.csv").open(encoding="utf8", newline="") as f:
        runs = [r for r in csv.DictReader(f) if r["candidate"] != "R5C2-native"]
    inventory = {r["inventory_sha256"] for r in runs}
    ids = [r["desktop_sha256"] for r in runs]

    def inspect(digest):
        return len(digest) == 64 and all(c in "0123456789abcdef" for c in digest)

    naive = [inspect(d) for d in ids]
    cache = {d: inspect(d) for d in set(ids)}
    check(len(runs) == len(inventory) == 16 and len(cache) == 13, "Package counts")
    check(all(naive) and naive == [cache[d] for d in ids], "Result parity")
    print(f"Digest format checks: {len(ids)} uncached, {len(cache)} cached. "
          f"{len(inventory)} distinct inventories retained.")


def main():
    with tempfile.TemporaryDirectory() as temp:
        base = Path(temp)
        original, trusted = freeze(base / "control", None)
        check(verify(original, trusted) == "pass", "Clean package")
        print("Clean package: both checks passed.")
        check(offline_mode(original, trusted) == (True, True), "Control capability and default")
        missing = ("__main__.py", 'elif command in ("offline", "online"):',
                   'elif command == "online":')
        wrong = ("__main__.py", "self.online = True", "self.online = False")
        for key, edit, expected in [("missing", missing, (False, True)),
                                    ("wrong-default", wrong, (True, False))]:
            variant, sha = freeze(base / key, edit, compare=False)
            check(offline_mode(variant, sha) == expected, key)
        print("Three variants distinguished: correct, missing action, wrong clean default.")
        for number, (name, edit) in enumerate(CASES.items()):
            out, digest = freeze(base / str(number), edit)
            check(digest != trusted, "Missing fixture change")
            check(verify(out, trusted) == "blocked before launch", "Replaced inventory")
            observed = verify(out, digest)
            check(observed == name, f"Expected {name}, got {observed}")
            print(f"Demo passed, targeted check caught {observed}.")
        with (original / "START-HERE.md").open("ab") as f:
            f.write(b"changed")
        check(verify(original, trusted) == "blocked before launch", "Guide change accepted")
        print("Four substituted inventories and a post-freeze guide edit blocked before launch.")
    demonstrate_reuse()


if __name__ == "__main__":
    main()
