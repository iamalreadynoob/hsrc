---
name: implement
description: Change hsrc sections into Python code in src/. Use when hsrc has sections with no matching code, or sections that changed after the code.
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *)
---

# implement

Change hsrc into Python code.

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/README.md`. The path starts at the plugin folder. Read one file in each command.
- If `hsrc/FLEX.md` exists: `../../syntax/flex-state.md`. Its rules are more important than the rules in this skill.
- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.

## Purpose

- Find the hsrc sections that have no matching code, or that changed after the code.
- Write or change the code in `src/`, so that the code does what the Instructions tell.
- Use the definition of each keyword from the nearest scope.
- Write the docstrings from hsrc. See Docstrings in `../../syntax/docs-folder.md`.
- When modules are added or removed, update the API reference pages: run `python3 ../../scripts/docs_scaffold.py <project root>`.
- Add an entry under `## Unreleased` in `docs/changelog.md` for each change that a user can see.
- Do not change hsrc. When an hsrc section is not clear, stop and report the problem.
- Do not change the docs pages, except the changelog. When a docs page does not agree with hsrc, report the problem.

## Rules

1. Do not change hsrc. In `docs/`, change only `changelog.md`. The script changes `reference/api/`.
2. Follow the keyword scope rules in `../../syntax/keywords-file.md`.

## Steps

Not written yet.
