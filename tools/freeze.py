"""Build once per candidate, without timestamps or external dependencies."""
import hashlib
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo

src = Path(__file__).resolve().parents[1] / "example"
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)
with ZipFile(out / "rooms.pyz", "x") as bundle:
    for name in ("__main__.py", "rooms.json"):
        entry = ZipInfo(name)
        entry.create_system = 3
        bundle.writestr(entry, (src / name).read_bytes())
(out / "START-HERE.md").write_bytes((src / "START-HERE.md").read_bytes())
manifest = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
                   for p in sorted(out.iterdir(), key=lambda entry: entry.name.casefold()))
(out / "SHA256SUMS").write_bytes(manifest.encode())
print(manifest, end="")
print("Inventory SHA-256", hashlib.sha256(manifest.encode()).hexdigest())
