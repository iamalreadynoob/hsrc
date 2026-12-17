---
name: verifywarn
description: Check where the code or the docs/ pages do not do what hsrc tells, and report each difference to the user and in hsrc/KNOWN_ISSUES.md, without changing code or hsrc. Use when the user asks to verify hsrc against src.
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *)
---

# verifywarn

Find where the code or the docs do not do what hsrc tells, and report the differences. Change no code, no hsrc text and no docs page.

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/README.md`. The path starts at the plugin folder. Read one file in each command.
- If `hsrc/FLEX.md` exists: `../../syntax/flex-state.md`. Its rules are more important than the rules in this skill.
- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.
- `../../syntax/known-issues-file.md` for the format of `hsrc/KNOWN_ISSUES.md`.

## Purpose

- Compare each hsrc section with its code.
- When an Instructions step gives a result that a test can check, write and run a test.
- Compare the docstrings and the docs pages with hsrc. See Parallel with hsrc in `../../syntax/docs-folder.md`.
- When Sphinx is installed, build the docs with `-W`, and run the code examples with the doctest builder and `pytest --doctest-modules`. Report each failure.
- Show the differences to the user.
- Add each difference to `hsrc/KNOWN_ISSUES.md`.

## Rules

1. Change only `hsrc/KNOWN_ISSUES.md` and the tests. Do not change `src/`, `docs/` or other hsrc files.

## Steps

Not written yet.
