#!/usr/bin/env python3
"""Start the flex state: make hsrc/FLEX.md and hide hsrc/ from git.

Usage: python3 flex.py [project_root] [--keep-in-git]

The script makes no mirror files and no other hsrc files. It adds /hsrc/ to
.git/info/exclude, a local file that git does not commit, so hsrc/ does not go
into a pull request. The rules are in ../syntax/flex-state.md.

--keep-in-git   Do not change .git/info/exclude.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint  # noqa: E402

TEXT = """# Flex

This project uses hsrc in the flex state: `hsrc/` covers only some parts of the code. \
A part that is not here is not covered. That is correct, and not an error.
"""


def git(root: Path, *args: str) -> str | None:
    """Return the output of a git command, or None when it fails."""
    try:
        done = subprocess.run(["git", "-C", str(root), *args],
                              capture_output=True, text=True)
    except FileNotFoundError:
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def hide_from_git(root: Path) -> str:
    """Add hsrc/ to the local exclude file, and return a message."""
    prefix = git(root, "rev-parse", "--show-prefix")
    if prefix is None:
        return "no git repository: nothing to exclude"
    if git(root, "check-ignore", "-q", "hsrc/FLEX.md") is not None:
        return "git ignores hsrc/ already"
    # The path is relative to root. In a worktree it is in the main repository.
    exclude = root / git(root, "rev-parse", "--git-path", "info/exclude")
    old = exclude.read_text(encoding="utf-8") if exclude.exists() else ""
    if old and not old.endswith("\n"):
        old += "\n"
    exclude.parent.mkdir(parents=True, exist_ok=True)
    exclude.write_text(f"{old}/{prefix}hsrc/\n", encoding="utf-8")
    return f"added /{prefix}hsrc/ to .git/info/exclude (a local file)"


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    root = Path(args[0] if args else ".").resolve()
    if not root.is_dir():
        print(f"{root} is not a folder", file=sys.stderr)
        return 1
    hsrc = root / "hsrc"
    if not lint.is_flex(root):
        if hsrc.exists() and (not hsrc.is_dir() or any(hsrc.iterdir())):
            print(f"{hsrc} exists and has no FLEX.md. The script does not change it.",
                  file=sys.stderr)
            return 1
        hsrc.mkdir(exist_ok=True)
        (root / lint.FLEX).write_text(TEXT, encoding="utf-8")
        print(f"made {lint.FLEX}")
    if "--keep-in-git" not in argv:
        print(hide_from_git(root))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
