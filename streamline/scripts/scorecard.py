"""Count working-tree source consistently. Run from the target Git repository."""
import argparse
from collections import Counter
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import re
import subprocess
import sys


EXTENSIONS = set("""
.c .h .cc .cpp .cxx .hpp .m .mm .swift .cs .fs .java .kt .kts .scala .go
.rs .zig .dart .py .pyi .rb .php .lua .ex .exs .erl .hs .clj .r .jl .pl
.js .jsx .ts .tsx .mjs .cjs .mts .cts .vue .svelte .astro .html .htm .css
.scss .sass .less .sql .graphql .sh .zsh .bash .ps1 .fish .groovy .tf .sol
""".split())
SKIP_DIRS = {".next", ".nuxt", ".venv", "venv", "node_modules", "vendor",
             "generated", "__generated__", "target", "coverage", "dist", "build"}
TEST_DIRS = {"test", "tests", "__tests__", "spec", "specs", "e2e", "androidtest"}
TEST_NAME = re.compile(r"(^|[._-])(test|tests|spec)([._-]|$)|Tests?\.")
METRICS = ("production_files", "production_lines", "test_files", "test_lines")


def git(*args):
    return subprocess.check_output(["git", *args])


def classify(path, rules):
    parts = {part.lower() for part in path.parts[:-1]}
    name = path.name.lower()
    if (parts & SKIP_DIRS or any(fnmatchcase(str(path), p) for p in rules["exclude"])
            or any(s in name for s in (".min.", ".generated.", ".g.dart", ".pb.go"))):
        return "excluded"
    if path.suffix.lower() not in EXTENSIONS.union(rules["extension"]):
        return "other"
    if (parts & TEST_DIRS or TEST_NAME.search(path.name)
            or any(fnmatchcase(str(path), p) for p in rules["test"])):
        return "test"
    return "production"


def snapshot(args):
    root = Path(os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\n")))
    rules = {k: sorted(set(getattr(args, k))) for k in ("scope", "exclude", "test", "extension")}
    for scope in rules["scope"]:
        if not scope or Path(scope).is_absolute() or ".." in Path(scope).parts:
            raise ValueError("Use repository-relative paths for --scope")
    raw = git("-C", str(root), "--literal-pathspecs", "ls-files", "-z", "--cached",
              "--others", "--exclude-standard", "--", *rules["scope"])
    files = {}
    skipped = Counter()
    totals = dict.fromkeys(METRICS, 0)
    for item in sorted(set(raw.split(b"\0")) - {b""}):
        path = Path(os.fsdecode(item))
        kind = classify(path, rules)
        if kind == "other":
            skipped[path.suffix.lower() or "(no extension)"] += 1
            continue
        full = root / path
        if kind == "excluded":
            files[str(path)] = {"kind": kind}
            continue
        if full.resolve() != full or not full.is_file():
            files[str(path)] = {"kind": "missing or non-regular"}
            continue
        with full.open("rb") as stream:
            if b"\0" in stream.read(8192):
                files[str(path)] = {"kind": "binary"}
                continue
            stream.seek(0)
            lines = sum(1 for line in stream if line.strip())
        totals[kind + "_files"] += 1
        totals[kind + "_lines"] += lines
        files[str(path)] = {"kind": kind, "lines": lines}
    if not files and not skipped and rules["scope"]:
        raise ValueError("No files matched the requested scope")
    head = subprocess.run(["git", "rev-parse", "--verify", "--quiet", "HEAD"],
                          stdout=subprocess.PIPE, check=False)
    return {"version": 1, "root": str(root), "head": head.stdout.decode().strip() or None,
            "rules": rules, "counts": totals, "files": files, "other_extensions": skipped}


def compare(before, after):
    for key in ("version", "root", "rules"):
        if before[key] != after[key]:
            raise ValueError("Incompatible snapshots: different " + key)
    print("| Metric | Before | After | Delta | Change |")
    print("|---|---:|---:|---:|---:|")
    for key in METRICS:
        old, new = before["counts"][key], after["counts"][key]
        delta = new - old
        pct = f"{delta / old:+.1%}" if old else "n/a"
        print(f"| {key.replace('_', ' ')} | {old} | {new} | {delta:+} | {pct} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    snap = commands.add_parser("snapshot", help="write a JSON source inventory to stdout")
    for flag, help_text in [
        ("scope", "repository-relative file or directory, default entire repository"),
        ("exclude", "exclude a matching path, e.g. 'src/compiled/*'"),
        ("test", "count a matching source path as tests, e.g. 'qa/*'"),
        ("extension", "additional lowercase source extension, e.g. .elm"),
    ]:
        snap.add_argument("--" + flag, action="append", default=[], help=help_text + " (repeatable)")
    diff = commands.add_parser("compare", help="write Markdown deltas for comparable inventories")
    diff.add_argument("before", type=Path)
    diff.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "snapshot":
            print(json.dumps(snapshot(args), indent=2, sort_keys=True))
        else:
            compare(json.loads(args.before.read_text()), json.loads(args.after.read_text()))
    except (KeyError, ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"scorecard: {error}")


if __name__ == "__main__":
    main()
