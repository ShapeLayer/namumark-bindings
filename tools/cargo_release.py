"""Run Cargo on the exact release files outside the repository."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, root / "tools" / "prepare.py"], check=True)
with tempfile.TemporaryDirectory() as tmp:
    stage = Path(tmp) / "namumark-sys"
    shutil.copytree(root / "bindings/rust", stage, ignore=shutil.ignore_patterns("target"))
    command = ["cargo", "publish", "--locked"]
    if sys.argv[1:] != ["--publish"]:
        command.append("--dry-run")
    subprocess.run(command, cwd=stage, check=True)
