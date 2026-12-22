"""Stage the pinned namumark submodule for standalone package builds."""
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "vendor/namumark"
BINDINGS = ROOT / "bindings"
MANIFESTS = ("python/pyproject.toml", "rust/Cargo.toml", "node/package.json")


def git(*args, repo=UPSTREAM):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


def check_checkout():
    if not (UPSTREAM / ".git").exists():
        raise ValueError("Run git submodule update --init vendor/namumark")
    entry = git("ls-files", "--stage", "vendor/namumark", repo=ROOT).split()
    if entry[:2] != ["160000", git("rev-parse", "HEAD")]:
        raise ValueError("Submodule differs from index. Run git submodule update vendor/namumark")
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Expected a clean vendor/namumark checkout")


def check_release(commit, version):
    header = git("show", f"{commit}:lib/version.h")
    if not re.search(r'^#define\s+NAMUMARK_LIB_VERSION\s+"' + re.escape(version) + '"',
                     header, re.M):
        raise ValueError("Release and C source versions differ")
    # Upstream ships the three notices together. Track its reviewed Git blob.
    if git("rev-parse", f"{commit}:LICENSE") != "3e0631398c6b0ba513bb3f017d4b765ef4199218":
        raise ValueError("Review upstream license change manually")


def sync(version, previous):
    if tuple(map(int, version.split("."))) <= tuple(map(int, previous.split("."))):
        raise ValueError("Expected newer tag")
    git("fetch", "--no-tags", "origin", f"refs/tags/{version}:refs/tags/{version}")
    commit = git("rev-parse", f"refs/tags/{version}^{{commit}}")
    check_release(commit, version)
    updates = {}
    for name in (*MANIFESTS, "rust/Cargo.lock", "node/package-lock.json"):
        path = BINDINGS / name
        content = path.read_text()
        prefix = 'name = "namumark-sys"\nversion = ' if name == "rust/Cargo.lock" else ""
        old = prefix + f'"{previous}"'
        if content.count(old) != (2 if name == "node/package-lock.json" else 1):
            raise ValueError(f"Unexpected version entries in {name}")
        updates[path] = content.replace(old, prefix + f'"{version}"')
    git("checkout", "--detach", commit)
    git("add", "vendor/namumark", repo=ROOT)
    for path, content in updates.items():
        path.write_text(content)


def stage(version):
    check_release("HEAD", version)
    source = UPSTREAM / "lib"
    files = {p.name: p for p in source.iterdir() if p.suffix in (".c", ".h")}
    if "namumark.c" not in files or any(p.is_symlink() for p in files.values()):
        raise ValueError("Unexpected upstream sources")
    for name in MANIFESTS:
        manifest = BINDINGS / name
        if not re.search(r'^\s*"?version"?\s*[:=]\s*"' + re.escape(version) + '"',
                         manifest.read_text(), re.M):
            raise ValueError(f"Version mismatch in {manifest}")
        dest = manifest.parent / "native"
        dest.mkdir(exist_ok=True)
        for path in dest.iterdir():
            if path.suffix in (".c", ".h") and path.name not in files:
                path.unlink()
        for filename, path in files.items():
            shutil.copyfile(path, dest / filename)
        shutil.copyfile(UPSTREAM / "LICENSE", manifest.parent / "LICENSE")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sync", action="store_true", help="Fetch and stage a newer tag")
    parser.add_argument("--tag")
    args = parser.parse_args()
    version = json.loads((BINDINGS / "node/package.json").read_text())["version"]
    if args.sync and not args.tag:
        parser.error("--sync requires --tag X.Y.Z")
    tag = args.tag or version
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", tag):
        parser.error("Expected X.Y.Z")
    try:
        check_checkout()
        if args.sync:
            sync(tag, version)
        stage(tag)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
