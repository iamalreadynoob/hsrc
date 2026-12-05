---
name: sync
description: Make the hsrc files match the code again after src/ changes. Use when the hsrc hook reports a stale or missing mirror file, or when the user asks to sync hsrc.
disable-model-invocation: true
---

# sync

Make the hsrc files match the code again after the code changes. The code is correct.

## Read first

- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.

## Purpose

- Find the Python files that changed since the last sync.
- Update the parts that come from the code: add, remove and update rows and sections.
- Rewrite the Instructions that do not match the code now.
- Update the `SUMMARY.md` files from the lowest folder up.
- Update the pseudo keyword tables in `hsrc/KEYWORDS.md`: run `python3 ../../scripts/keywords_table.py <project root>`. When the file has LOCK lines, the script stops. Then update the tables outside the locked parts.
- Report locked parts that are stale, and do not change them.
- Report hsrc changes that have no code change yet. These changes wait for `implement`.
- Remove the issues in `hsrc/KNOWN_ISSUES.md` that the new hsrc text fixes.

## Rules

1. Do not change locked parts. See LOCK lines in `../../syntax/README.md`.
2. All hsrc output must follow the syntax.

## Steps

Not written yet.
