#!/usr/bin/env python3
"""Print Markdown files of the plugin, for the skills.

Usage: python3 read.py <path> [<path> ...]   (paths from the plugin folder)

Claude has no permission to read files outside the project, and the plugin is
outside the project. A skill can allow this script in its `allowed-tools`, so
the syntax files open with no permission prompt. The script prints only .md
files in the plugin folder.
"""

from __future__ import annotations

import sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent


def main(argv: list[str]) -> int:
    failed = not argv[1:]
    if failed:
        print("usage: read.py syntax/README.md ...", file=sys.stderr)
    for name in argv[1:]:
        path = (PLUGIN / name).resolve()
        if path.suffix != ".md" or not path.is_relative_to(PLUGIN) or not path.is_file():
            print(f"{name}: not a Markdown file of the plugin", file=sys.stderr)
            failed = True
            continue
        print(f"===== {name}\n{path.read_text(encoding='utf-8')}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
