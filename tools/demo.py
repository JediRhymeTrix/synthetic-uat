"""Exercise the packaged entry point in two disposable directories."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]


def run(folder, commands):
    return subprocess.run([sys.executable, "rooms.pyz"], cwd=folder, input=commands,
                          text=True, capture_output=True, timeout=5, check=True).stdout


def require(ok, message):
    if not ok:
        raise SystemExit(message)


with tempfile.TemporaryDirectory() as temp:
    base = Path(temp)
    for name in ("first", "repeat"):
        subprocess.run([sys.executable, str(root / "tools/freeze.py"), str(base / name)],
                       capture_output=True, check=True)
    first = base / "first"
    inventory = (first / "SHA256SUMS").read_bytes()
    require(inventory == (base / "repeat/SHA256SUMS").read_bytes(), "Build mismatch")
    for folder in (first, base / "repeat"):
        for line in inventory.decode().splitlines():
            digest, name = line.split("  ")
            require(hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest, name)
    print("Inventory", hashlib.sha256(inventory).hexdigest())
    commands = """list
choose Cedar
confirm
choose Maple
cancel
status
choose Maple
offline
confirm
status
online
confirm
choose Oak
status
quit
"""
    output = run(first, commands)
    print(output, end="")
    require(output.splitlines()[6:] == [
        "Selected Cedar | Draft None", "Review Maple. Enter confirm or cancel.",
        "Directory offline.", "Directory offline. Enter online to reconnect.",
        "Selected Cedar | Draft Maple", "Directory online.", "Selected Maple.",
        "Unknown room. Enter list to see rooms.", "Selected Maple | Draft None"
    ], "Unexpected selection or recovery")
    require(run(base / "repeat", "status\nquit\n").endswith("Selected None | Draft None\n"),
            "State leaked between copies")
    bad = base / "broken"
    bad.mkdir()
    with ZipFile(first / "rooms.pyz") as source, ZipFile(bad / "rooms.pyz", "x") as broken:
        broken.writestr("__main__.py", source.read("__main__.py"))
    try:
        run(bad, "list\nquit\n")
    except subprocess.CalledProcessError as error:
        require("rooms.json" in error.stderr, "Unexpected fixture failure")
    else:
        raise SystemExit("Missing fixture accepted")
    print("Developer checks passed. Independent acceptance and live smoke unexecuted.")
