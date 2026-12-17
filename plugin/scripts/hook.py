#!/usr/bin/env python3
"""Claude Code hook entry point for the hsrc plugin.

Usage: hook.py <lock|edited|commit|never|session|speech>   (hook input JSON on stdin)

  lock    PreToolUse on Edit/Write: show the LOCK lines of the hsrc or docs
          file, and warn before a hand edit of the script-owned API pages.
  edited  PostToolUse on Edit/Write: lint an edited hsrc file, or flag the
          mirror and the docs of an edited src file as stale.
  commit  PreToolUse on `git commit`: run the linter on the full tree and
          block the commit when there is an error.
  never   PreToolUse on Read/Edit/Write and Bash: show the NEVER_AGAIN.md
          entries that apply to the file. For a command, the user must confirm.
  session SessionStart: show the NEVER_AGAIN.md entries that apply to `all`.
  speech  UserPromptSubmit: remind Claude of the speech mode of the session.

Every mode except speech does nothing when the project has no hsrc/ folder.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint  # noqa: E402
import never_again  # noqa: E402
import speech  # noqa: E402


def emit(event: str, text: str) -> None:
    """Give text to Claude without blocking the tool call."""
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event,
                                             "additionalContext": text}}))


def edited_path(data: dict, root: Path) -> Path | None:
    """Return the edited file path relative to the project root, or None."""
    file_path = (data.get("tool_input") or {}).get("file_path")
    if not file_path:
        return None
    try:
        return Path(file_path).resolve().relative_to(root)
    except ValueError:
        return None


def on_lock(root: Path, rel: Path | None) -> int:
    if rel is None or rel.suffix != ".md" or rel.parts[0] not in ("hsrc", "docs"):
        return 0
    if rel.parts[0] == "docs" and lint.is_flex(root):
        return 0  # in the flex state, docs/ is not part of hsrc
    if rel.parts[:3] == ("docs", "reference", "api"):
        emit("PreToolUse",
             f"{rel} is in the API reference tree. A script writes these pages "
             "from src/: do not edit them by hand. Change the docstrings in "
             "src/, then run scripts/docs_scaffold.py.")
        return 0
    md_file = root / rel
    if not md_file.exists() or rel.parts[:2] == ("docs", "_build"):
        return 0
    prefix = lint.HSRC_LOCK if rel.parts[0] == "hsrc" else lint.DOCS_LOCK
    if rel == never_again.FILE:  # here the LOCK lines are in the entries
        locks = [f"{entry.id or entry.header}: {text}"
                 for entry in never_again.load(root) for text in entry.locks]
    else:
        locks = lint.lock_lines(md_file, prefix)
    if locks:
        listed = "\n".join(f"- {text}" for text in locks)
        emit("PreToolUse",
             f"{rel} has LOCK lines. Do not change these parts, and do not "
             f"change the LOCK lines:\n{listed}")
    return 0


def on_edited(root: Path, rel: Path | None) -> int:
    if rel is None:
        return 0
    if rel.parts[0] == "hsrc" and rel.suffix == ".md":
        findings = lint.check_file(root, root / rel)
        if findings:
            listed = "\n".join(f.render(root) for f in findings)
            emit("PostToolUse",
                 f"hsrc linter findings:\n{listed}\n"
                 "Fix them. Use /hsrc:lint for findings that need rewording.")
    elif rel.suffix == ".py" and lint.is_flex(root):
        mirror = lint.mirror_of(root, root / rel)
        if mirror.exists():  # a missing mirror is correct, so say nothing
            emit("PostToolUse",
                 f"{mirror.relative_to(root)} covers parts of {rel} and can be stale "
                 "now. If this edit changed a covered part, tell the user one time "
                 "that /hsrc:sync updates it.")
    elif rel.parts[0] == "src" and rel.suffix == ".py":
        mirror = lint.mirror_of(root, root / rel)
        mirror_rel = mirror.relative_to(root)
        if mirror.exists():
            emit("PostToolUse",
                 f"{mirror_rel} and the docs/ pages about {rel.name} can be "
                 "stale now. Run /hsrc:sync when the code changes are complete.")
        else:
            emit("PostToolUse",
                 f"{rel} has no mirror file ({mirror_rel}). Run /hsrc:sync "
                 "when the code changes are complete.")
    return 0


def on_commit(root: Path) -> int:
    findings = lint.check_tree(root)
    for md_file in sorted((root / "hsrc").rglob("*.md")):
        findings.extend(lint.check_file(root, md_file))
    errors = [f for f in findings if f.error]
    if not errors:
        return 0
    listed = "\n".join(f.render(root) for f in errors)
    print(f"hsrc check failed. Fix these errors before the commit "
          f"(/hsrc:sync, /hsrc:lint):\n{listed}", file=sys.stderr)
    return 2  # exit code 2 blocks the tool call and shows stderr to Claude


def on_never(data: dict) -> int:
    """Show the entries for a file, or ask the user to confirm a command."""
    tool_input = data.get("tool_input") or {}
    cwd = Path(data.get("cwd") or ".").resolve()
    if tool_input.get("file_path"):
        path = (cwd / tool_input["file_path"]).resolve()
        root = never_again.find_root(path.parent)
        entries = never_again.for_path(root, path.relative_to(root)) if root else []
        if entries:
            # Claude gets this text together with the result of the tool call.
            # A Read comes before an edit, so the matcher includes Read.
            listed = "\n".join(entry.render() for entry in entries)
            emit("PreToolUse",
                 f"{never_again.FILE} has rules for {path.relative_to(root)}. They "
                 "are dangerous not to follow. Follow them in each edit of this "
                 f"file. If an edit does not follow them, correct it now:\n{listed}")
    elif tool_input.get("command"):
        root = never_again.find_root(cwd)
        entries = never_again.for_command(root, tool_input["command"]) if root else []
        if entries:
            listed = "\n".join(entry.render() for entry in entries)
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "ask",
                "permissionDecisionReason":
                    f"{never_again.FILE} has rules for this command:\n{listed}",
                "additionalContext":
                    f"{never_again.FILE} has rules for this command. Follow them "
                    f"before you run it again:\n{listed}"}}))
    return 0


def on_session(data: dict) -> int:
    root = never_again.find_root(Path(data.get("cwd") or ".").resolve())
    entries = never_again.for_session(root) if root else []
    if entries:
        listed = "\n".join(entry.render() for entry in entries)
        emit("SessionStart",
             f"{never_again.FILE} has rules for all work in this project. They are "
             f"dangerous not to follow:\n{listed}")
    return 0


def on_speech(data: dict) -> int:
    store, session = os.environ.get("CLAUDE_PLUGIN_DATA"), data.get("session_id")
    text = speech.reminder(store, session) if store and session else ""
    if text:
        emit("UserPromptSubmit", text)
    return 0


def main(argv: list[str]) -> int:
    mode = argv[1] if len(argv) > 1 else ""
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if mode == "speech":
        return on_speech(data)
    # These two modes find the project from the file or from a parent folder.
    if mode == "never":
        return on_never(data)
    if mode == "session":
        return on_session(data)
    root = Path(data.get("cwd") or ".").resolve()
    if not (root / "hsrc").is_dir():
        return 0
    if mode == "lock":
        return on_lock(root, edited_path(data, root))
    if mode == "edited":
        return on_edited(root, edited_path(data, root))
    if mode == "commit":
        return on_commit(root)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
