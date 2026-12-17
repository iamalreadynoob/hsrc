---
name: never-again
description: Record a past mistake or a known danger in hsrc/NEVER_AGAIN.md, as a rule that Claude sees again before the same work. Use right after a mistake that caused, or could cause, damage that is hard to undo (lost data, a broken release, leaked secrets, wrong payments), when the user says "never again", "never do that", "remember this danger" or similar, or when a danger is found that a person cannot see in the code. Also use to change or check the entries. Only for projects with an hsrc/ folder. Not for usual bugs, style preferences, or differences between hsrc and src.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/never_again.py" *)
---

# never-again

Record a dangerous mistake or a known danger one time, so that it does not occur again.

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/never-again-file.md`. The path starts at the plugin folder. Read one file in each command.
- If `hsrc/FLEX.md` exists: `../../syntax/flex-state.md`. Its rules are more important than the rules in this skill.
- `../../syntax/never-again-file.md` for the format of `hsrc/NEVER_AGAIN.md`.
- `../../syntax/README.md` for the LOCK lines, and `../../syntax/instructions.md` for the writing rules. These paths are relative to the folder of this skill.

## Purpose

- Write a draft of an entry from the mistake or the danger. The user approves it before you add it.
- Make sure that `Applies to` matches the files and the commands where the mistake can occur. The hooks use these patterns to show the entry.
- Change entries that are stale or not clear, after the user approves.

## Rules

1. Do not write to `hsrc/NEVER_AGAIN.md` before the user approves the exact text. This rule also applies when you start this skill yourself.
2. Do not remove an entry. Do not change a locked part. Report the problem to the user.
3. Do not write, change or remove LOCK lines. When a part must not change, tell the user that a LOCK line is possible.
4. Do not invent facts. When you do not know the cause, the date or the damage, ask the user.
5. Do not write secrets, passwords or personal data in an entry.
6. Change only `hsrc/NEVER_AGAIN.md`. When a missing test or a code fix is necessary, propose it separately.

## Steps

### Add an entry

1. If the project has no `hsrc/` folder, stop. Tell the user that `/hsrc:init` makes the full structure, and `/hsrc:flex` makes only a small `hsrc/` folder.
2. Decide if the danger belongs in the file. The result must be dangerous, and the same mistake must be possible again. If you started this skill yourself and the answer is no, continue your work and do not tell the user.
3. Read all the entries in `hsrc/NEVER_AGAIN.md`. If an entry has the same rule, do [Change an entry](#change-an-entry) in place of these steps.
4. Find the facts in the conversation, the code and the git history: what occurred, the cause, the damage and the safe procedure.
5. Get the ID: run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/never_again.py" <project root> --next-id`.
6. Write the draft:
   1. Write the rule in the header. It starts with "Do not" or "Always".
   2. Write the narrowest patterns in `Applies to` that include all the dangerous places. Use a `$` pattern when a command causes the damage. Use `all` only when no other pattern is possible.
   3. Write the safe procedure in `Do`, so that a reader can follow it with no other information.
   4. Write a test in `Check` only when the test exists. Else write `None.` and the reason.
7. Show the full draft to the user. Tell which files and commands it matches. Ask the user to approve it.
8. When the user approves, add the entry at the end of `hsrc/NEVER_AGAIN.md`. If the file does not exist, make it with the `# Never again` header.
9. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/never_again.py" <project root>`. Fix the `HS108` errors in the new entry. If a fix changes the meaning, ask the user again.
10. When `Check` is `None.` and a test is possible, offer to write the test.

### Change an entry

1. Read the LOCK lines of the entry. If the change touches a locked part, report the problem and stop.
2. When the same mistake occurred again, add the new date to `Origin`. Then find why the entry did not prevent the mistake, and improve `Applies to` or `Do`.
3. Show the old text and the new text to the user. Ask the user to approve the change.
4. When the user approves, change the entry. Keep its ID.
5. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/never_again.py" <project root>`, and fix the `HS108` errors in the entry.

### Check the entries

1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/never_again.py" <project root>`.
2. For each `HS109` finding, find the new path of the file or the test.
3. Read the entries and the code that they apply to. Find the entries that are wrong now.
4. Propose each correction with [Change an entry](#change-an-entry). When an entry is not necessary now, tell the user. Only a person removes it.
