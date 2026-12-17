---
name: verifyedit
description: Check where the code does not do what hsrc tells, and change the code to match hsrc. hsrc is correct. Use when the user asks to fix the code from hsrc or to fix the known issues.
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *)
---

# verifyedit

Find where the code does not do what hsrc tells, and change the code. hsrc is correct.

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/README.md`. The path starts at the plugin folder. Read one file in each command.
- If `hsrc/FLEX.md` exists: `../../syntax/flex-state.md`. Its rules are more important than the rules in this skill.
- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.
- `../../syntax/known-issues-file.md` for the format of `hsrc/KNOWN_ISSUES.md`.

## Purpose

- Find the differences in the same way as `verifywarn`. Also read the open issues in `hsrc/KNOWN_ISSUES.md`.
- Change the code in `src/`, so that the code does what the Instructions tell. Fix the docstrings that do not agree with hsrc.
- Add an entry under `### Fixed` in the `## Unreleased` section of `docs/changelog.md` for each fix that a user can see.
- Run the tests again. A difference is fixed only when its tests pass.
- Remove the fixed issues from `hsrc/KNOWN_ISSUES.md`.
- Do not change hsrc. When an hsrc section is not clear, stop and report the problem.

## Rules

1. Do not change hsrc, except to remove fixed issues from `hsrc/KNOWN_ISSUES.md`.
2. In `docs/`, change only `changelog.md`. Leave the `docs` issues in `hsrc/KNOWN_ISSUES.md` for `sync`.

## Steps

Not written yet.
