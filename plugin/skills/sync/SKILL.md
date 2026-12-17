---
name: sync
description: Make the hsrc files and the docs/ pages match the code again after src/ changes. Use when the hsrc hook reports a stale or missing mirror file, or when the user asks to sync hsrc.
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# sync

Make the hsrc files and the `docs/` pages match the code again after the code changes. The code is correct.

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/README.md`. The path starts at the plugin folder. Read one file in each command.
- To run the linter, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" <project root>`.
- If `hsrc/FLEX.md` exists: `../../syntax/flex-state.md`. Its rules are more important than the rules in this skill.
- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.

## Purpose

- Find the Python files that changed since the last sync.
- Update the parts that come from the code: add, remove and update rows and sections. The docstrings are part of the code: when a docstring changed, change the hsrc text that matches it.
- Rewrite the Instructions that do not match the code now.
- Update the `SUMMARY.md` files from the lowest folder up.
- Update the pseudo keyword tables in `hsrc/KEYWORDS.md`: run `python3 ../../scripts/keywords_table.py <project root>`. When the file has LOCK lines, the script stops. Then update the tables outside the locked parts.
- Update the docs pages that match the changed hsrc parts, in the same run. See Parallel with hsrc in `../../syntax/docs-folder.md`.
- Update the API reference pages: run `python3 ../../scripts/docs_scaffold.py <project root>`.
- Add an entry under `## Unreleased` in `docs/changelog.md` for each code change that a user can see.
- Report locked parts that are stale, and do not change them.
- Report hsrc changes that have no code change yet. These changes wait for `implement`.
- When `hsrc/NEVER_AGAIN.md` is missing, make it with only the `# Never again` header. Report the `HS109` findings, and do not change the entries. `never-again` changes them.
- Remove the issues in `hsrc/KNOWN_ISSUES.md` that the new hsrc text fixes. Fix the `docs` issues: the docs always follow hsrc.

## Rules

1. Do not change locked parts. See LOCK lines in `../../syntax/README.md`.
2. All hsrc output must follow the syntax.
3. Keep `docs/` parallel with hsrc. See `../../syntax/docs-folder.md`.

## Steps

Not written yet.
