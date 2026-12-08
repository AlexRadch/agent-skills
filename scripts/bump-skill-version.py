#!/usr/bin/env python3
"""Increment the patch component of `version: X.Y.N` in a SKILL.md.

Dry-run by default: prints the old and new version. Pass --apply to write.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_PATH = (
    Path(__file__).resolve().parents[1] / "skills" / "eleventy-docs-map" / "SKILL.md"
)
VERSION_RE = re.compile(r"^version:\s*(\d+)\.(\d+)\.(\d+)\s*$", re.M)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", type=Path, default=SKILL_PATH)
    parser.add_argument("--apply", action="store_true", help="write the new version")
    args = parser.parse_args()

    with open(args.skill, encoding="utf-8", newline="") as handle:
        text = handle.read()

    match = VERSION_RE.search(text)
    if not match:
        print(f"No `version: X.Y.N` line in {args.skill}", file=sys.stderr)
        return 1

    major, minor, patch = match.groups()
    old = match.group(0)
    new = f"version: {major}.{minor}.{int(patch) + 1}"
    print(f"{old} -> {new}")

    if not args.apply:
        print("Dry run: nothing written. Use --apply to bump.")
        return 0

    text = text[: match.start()] + new + text[match.end() :]
    with open(args.skill, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"Updated {args.skill}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
