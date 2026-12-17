#!/usr/bin/env python3
"""Save the speech mode of a session, and give the reminder for each prompt.

Usage: python3 speech.py <humanoid|instruct|off> --session ID --data DIR

The skill `speech` calls this script. The mode is one small file for each
session: DIR/speech/ID. hook.py reads the file on each prompt and reminds
Claude of the mode, so that the mode stays after the context is compacted.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "speech" / "SKILL.md"
MODES = {
    "humanoid": "Write the usual summary first, in your usual style. Then add an "
                "`## Explanation` section in hsrc style. Omit the section when the "
                "full answer is one or two sentences.",
    "instruct": "Write the full response in hsrc style, the summary too.",
}
STYLE = ("hsrc style: `###` topic headers, one short sentence and then bullet points, "
         "numbered steps below the labels **What I did**, **How it works** or **What "
         "you do**, one instruction in each step, 20 words or fewer, active voice, no "
         "paragraphs. Only chat responses change, not files or code. Keep all facts, "
         "failures and warnings.")


def state_file(data: str | Path, session: str) -> Path:
    if not re.fullmatch(r"[\w-]+", session):
        raise ValueError(f"not a session ID: {session!r}")
    return Path(data) / "speech" / session


def save(data: str | Path, session: str, mode: str) -> None:
    path = state_file(data, session)
    if mode == "off":
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(mode, encoding="utf-8")


def reminder(data: str | Path, session: str) -> str:
    """Return the text for Claude, or an empty string when no mode is set."""
    path = state_file(data, session)
    mode = path.read_text(encoding="utf-8").strip() if path.is_file() else ""
    if mode not in MODES:
        return ""
    return (f"Speech mode of this session: {mode} (the user set it with /hsrc:speech). "
            f"{MODES[mode]} {STYLE} If the full rules are not in your context, read "
            f"{SKILL}.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Save the speech mode of a session.")
    parser.add_argument("mode", choices=[*MODES, "off"])
    parser.add_argument("--session", required=True)
    parser.add_argument("--data", required=True)
    args = parser.parse_args()
    try:
        save(args.data, args.session, args.mode)
    except (OSError, ValueError) as error:
        print(f"speech mode not saved: {error}", file=sys.stderr)
        return 1
    print(f"speech mode: {args.mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
