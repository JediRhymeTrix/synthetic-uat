"""Compare a deliberately broken teaching copy with the unchanged sample."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]


def change(path, old, new):
    text = path.read_text(encoding="utf8")
    if text.count(old) != 1:
        raise ValueError("Example has changed. Review the teaching edits.")
    path.write_text(text.replace(old, new), encoding="utf8", newline="\n")


def exercise(base, broken):
    label = "seeded" if broken else "corrected"
    out = base / label
    src = root
    if broken:
        src = base / "lesson"
        shutil.copytree(root / "example", src / "example")
        (src / "tools").mkdir()
        shutil.copyfile(root / "tools/freeze.py", src / "tools/freeze.py")
        change(src / "example/START-HERE.md", "Enter `list`", "Enter `browse`")
        change(src / "example/__main__.py", 'draft = None\n            print("Draft cleared.")',
               'saved, draft = "None", None\n            print("Draft cleared.")')
    built = subprocess.check_output([sys.executable, str(src / "tools/freeze.py"), str(out)],
                                    text=True)
    guide = (out / "START-HERE.md").read_text(encoding="utf8")
    first = guide.split("1. Enter `")[1].split("`")[0]
    commands = [first, "choose Cedar", "confirm", "choose Maple", "cancel", "status", "quit"]
    lines = subprocess.run([sys.executable, "rooms.pyz"], input="\n".join(commands) + "\n",
                           cwd=out, text=True, capture_output=True, check=True,
                           timeout=5).stdout.splitlines()
    print(label, built.splitlines()[-1])
    print(first, "->", lines[1])
    print("confirm Cedar, draft Maple, cancel, status ->", lines[-1])
    return lines[1], lines[-1]


with tempfile.TemporaryDirectory() as temp:
    before = exercise(Path(temp), True)
    after = exercise(Path(temp), False)
    if before != ("Enter help for commands.", "Selected None | Draft None"):
        raise SystemExit("Seeded observation changed")
    if after != ("Cedar seats 4, Maple seats 8", "Selected Cedar | Draft None"):
        raise SystemExit("Correction did not hold")
