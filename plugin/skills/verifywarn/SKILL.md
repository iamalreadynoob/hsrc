---
name: verifywarn
description: Check where the code does not do what hsrc tells, and report each difference to the user and in hsrc/KNOWN_ISSUES.md, without changing code or hsrc. Use when the user asks to verify hsrc against src.
disable-model-invocation: true
---

# verifywarn

Find where the code does not do what hsrc tells, and report the differences. Change no code and no hsrc text.

## Read first

- `../../syntax/README.md`, then the syntax files that it lists. These paths are relative to the folder of this skill.
- `../../syntax/known-issues-file.md` for the format of `hsrc/KNOWN_ISSUES.md`.

## Purpose

- Compare each hsrc section with its code.
- When an Instructions step gives a result that a test can check, write and run a test.
- Show the differences to the user.
- Add each difference to `hsrc/KNOWN_ISSUES.md`.

## Rules

1. Change only `hsrc/KNOWN_ISSUES.md` and the tests. Do not change `src/` or other hsrc files.

## Steps

Not written yet.
