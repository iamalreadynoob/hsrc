---
name: init
description: Set up the hsrc structure in a repository for the first time, as a mirror of src/. Use when the user asks to start hsrc in a new or existing Python project.
disable-model-invocation: true
---

# init

Set up hsrc in a repository for the first time.

## Read first

- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.

## Purpose

- Make `hsrc/` as a mirror of `src/`: one `.md` file for each `.py` file, and one `SUMMARY.md` and one `KEYWORDS.md` in each folder.
- Make an empty `hsrc/KNOWN_ISSUES.md`.
- Write the pseudo keyword tables at the top of `hsrc/KEYWORDS.md`: run `python3 ../../scripts/keywords_table.py <project root>`.
- Fill the parts that come from the code: headers, names, types, scopes and default values.
- Write the first drafts of the human parts: summaries, Description cells and Instructions.
- Work on a new repository with no code, and on a repository with existing code.

## Rules

1. Do not change locked parts. See LOCK lines in `../../syntax/README.md`.
2. All hsrc output must follow the syntax.

## Steps

Not written yet.
