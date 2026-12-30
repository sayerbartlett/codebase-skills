#!/usr/bin/env python3
"""Preview, link, verify or remove this checkout's skills without replacing files."""
import argparse
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SKILLS = ("brainstorm", "council", "full-send", "full-stop", "review", "streamline")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", action="store_true", help="use ~/.agents/skills")
    parser.add_argument("--claude", action="store_true", help="use ~/.claude/skills")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--apply", action="store_true", help="create missing links")
    modes.add_argument("--check", action="store_true", help="exit 1 if the install differs")
    modes.add_argument("--remove", action="store_true", help="unlink only this checkout")
    args = parser.parse_args()
    if not (args.codex or args.claude):
        parser.error("choose --codex, --claude, or both")

    destinations = []
    if args.codex:
        destinations.append(Path.home() / ".agents" / "skills")
    if args.claude:
        destinations.append(Path.home() / ".claude" / "skills")

    pending = []
    conflicts = []
    for name in SKILLS:
        source = ROOT / name
        if not args.remove and not (source / "SKILL.md").is_file():
            conflicts.append(f"Missing skill at {source}")
        for directory in destinations:
            target = directory / name
            owned = target.is_symlink() and os.readlink(target) == str(source)
            if args.remove:
                if owned:
                    pending.append((source, target))
            elif not owned:
                if target.exists() or target.is_symlink():
                    conflicts.append(f"Already in use: {target}")
                else:
                    pending.append((source, target))

    if conflicts:
        print(*conflicts, "No changes made.", sep="\n", file=sys.stderr)
        return 1
    for source, target in pending:
        if args.remove:
            target.unlink()
            print(f"Removed {target}")
        elif args.apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to(source, target_is_directory=True)
            print(f"Linked {target} -> {source}")
        else:
            print(f"Would link {target} -> {source}")
    if not pending:
        print("No matching links to remove." if args.remove else "All selected skills are linked.")
    return int(args.check and bool(pending))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except OSError as error:
        sys.exit(f"Installer stopped: {error}")
