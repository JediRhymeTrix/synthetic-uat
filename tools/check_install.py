"""Exercise an already installed skills CLI against this checkout in throwaway homes."""
from hashlib import sha256
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
IDS = ["suat", "max-mode", "ultra-mode"]


def inventory(folder):
    return {f.relative_to(folder).as_posix(): sha256(f.read_bytes()).hexdigest()
            for f in folder.rglob("*") if f.is_file()}


def smoke(cli):
    with tempfile.TemporaryDirectory(prefix="skill-gap-install-") as tmp:
        base = Path(tmp)
        home = base / "home"
        home.mkdir()
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(home / ".codex"),
                   APPDATA=str(home / "roaming"), LOCALAPPDATA=str(home / "local"),
                   XDG_CONFIG_HOME=str(home / "config"), XDG_CACHE_HOME=str(home / "cache"),
                   XDG_DATA_HOME=str(home / "data"), XDG_STATE_HOME=str(home / "state"),
                   SKILLS_NO_TELEMETRY="1", DISABLE_TELEMETRY="1", DO_NOT_TRACK="1",
                   NO_COLOR="1", CI="1", NODE_DISABLE_COMPILE_CACHE="1",
                   GIT_TERMINAL_PROMPT="0", npm_config_offline="true")
        node = shutil.which("node")
        if not node:
            raise SystemExit("Node is required for the optional installer smoke")
        for case, ids in (("list", []), ("legacy", IDS[:1]), ("speedup", IDS[1:]),
                          ("both", IDS), ("ultra", IDS[2:]), ("max", IDS[1:2])):
            project = base / case
            project.mkdir()
            opts = (["--skill", *ids, "--agent", "codex", "--copy", "--yes"]
                    if ids else ["--list"])
            proc = subprocess.run([node, str(cli), "add", str(ROOT), *opts],
                                  cwd=project, text=True, capture_output=True, encoding="utf8",
                                  errors="replace", env=env, timeout=30)
            if proc.returncode:
                raise SystemExit(proc.stderr[-500:] or proc.stdout[-500:])
            if not ids:
                if not all(name in proc.stdout for name in IDS) or list(project.iterdir()):
                    raise SystemExit("Discovery mismatch or project write")
                print("Local discovery:", *IDS)
                continue
            copies = list(project.rglob("SKILL.md"))
            if sorted(f.parent.name for f in copies) != sorted(ids):
                raise SystemExit(f"{case} wrong skill set: {[f.parent.name for f in copies]}")
            for f in copies:
                if f.parent.is_symlink() or inventory(f.parent) != inventory(ROOT / "skills" / f.parent.name):
                    raise SystemExit(f"{case} changed files in {f.parent.name}")
            print(case, "matched", len(copies), "complete project copies")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Pass path to reviewed skills 1.12.2 bin/cli.mjs")
    smoke(Path(sys.argv[1]).resolve(strict=True))
