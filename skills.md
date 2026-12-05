# hsrc skills

The skills run the hsrc workflow in Claude Code. This file gives only the purpose of each skill. The skill files come later.

| Skill | Input → output | Purpose |
| --- | --- | --- |
| init | repository → hsrc | Set up the hsrc structure for the first time |
| sync | src changes → updated hsrc | Make the hsrc files match the code again |
| design | user conversation → hsrc | Change a request into hsrc |
| implement | hsrc → src | Change hsrc into Python code |
| implement_chain | user conversation → hsrc → src | Do `design`, then `implement`, in one run |
| generalize | hsrc → keywords | Replace repeated patterns with keywords |
| lint | linter findings → fixed hsrc | Fix the findings that need judgement |
| verifywarn | hsrc + src → issues | Find where the code does not do what hsrc tells, and report it |
| verifyedit | hsrc + src → fixed src | Find the same differences, and fix the code |

## Rules for all skills

1. Read the `plugin/syntax/` folder before you write or change hsrc.
2. Do not change locked parts. See [LOCK lines](plugin/syntax/README.md#lock-lines).
3. All hsrc output must follow the syntax. The linter checks it.

## When hsrc and src do not agree

Three skills handle a difference between hsrc and src. Each skill starts from a different decision.

| Decision | Skill | What changes |
| --- | --- | --- |
| The code is correct. | `sync` | hsrc |
| hsrc is correct. | `verifyedit` | src |
| No decision yet | `verifywarn` | Only `hsrc/KNOWN_ISSUES.md` |

## init

Set up hsrc in a repository for the first time.

- Make `hsrc/` as a mirror of `src/`: one `.md` file for each `.py` file, and one `SUMMARY.md` and one `KEYWORDS.md` in each folder.
- Make an empty `hsrc/KNOWN_ISSUES.md`.
- Write the pseudo keyword tables at the top of `hsrc/KEYWORDS.md`.
- Fill the parts that come from the code: headers, names, types, scopes and default values.
- Write the first drafts of the human parts: summaries, Description cells and Instructions.
- Work on a new repository with no code, and on a repository with existing code.

## sync

Make the hsrc files match the code again after the code changes.

- Find the Python files that changed since the last sync.
- Update the parts that come from the code: add, remove and update rows and sections.
- Rewrite the Instructions that do not match the code now.
- Update the `SUMMARY.md` files from the lowest folder up.
- Update the pseudo keyword tables in `hsrc/KEYWORDS.md` when the plugin version changes.
- Report locked parts that are stale, and do not change them.
- Report hsrc changes that have no code change yet. These changes wait for `implement`.
- Remove the issues in `KNOWN_ISSUES.md` that the new hsrc text fixes.

## design

Change a user request into hsrc.

- Talk with the user until the request is clear. Ask questions when a part of the request is not clear.
- Write the new or changed sections in hsrc.
- Use the keywords that exist when they fit.
- Do not change `src/`.

## implement

Change hsrc into Python code.

- Find the hsrc sections that have no matching code, or that changed after the code.
- Write or change the code in `src/`, so that the code does what the Instructions tell.
- Use the definition of each keyword from the nearest scope.
- Do not change hsrc. When an hsrc section is not clear, stop and report the problem.

## implement_chain

Change a user request into hsrc, then into code, in one run.

- Do `design`.
- When `design` is complete, start `implement` automatically.

## generalize

Find patterns that repeat in hsrc, and replace them with keywords.

- Find sequences of steps that repeat in the Instructions.
- Find steps that an existing keyword covers already.
- Propose a keyword for each new pattern, in the `KEYWORDS.md` of the lowest folder that holds all uses of the pattern.
- Replace the repeated steps with the keyword.

## lint

Fix the linter findings that a script cannot fix.

- The linter is a script, not a skill. Hooks run it automatically (see [Hooks](#hooks)). The script fixes the mechanical findings: tables, header levels, missing files.
- This skill fixes the findings that need judgement: long sentences, more than one instruction in a step, passive voice, unapproved words, unclear "it" and "this", empty Description cells.
- Rewrite the text and keep its meaning. When the meaning is not clear, ask the user.
- Do not change locked parts. Report the findings in them.

## verifywarn

Find where the code does not do what hsrc tells, and report the differences. Change no code and no hsrc text.

- Compare each hsrc section with its code.
- When an Instructions step gives a result that a test can check, write and run a test.
- Show the differences to the user.
- Add each difference to `hsrc/KNOWN_ISSUES.md` (see [known-issues-file.md](plugin/syntax/known-issues-file.md)).

## verifyedit

Find where the code does not do what hsrc tells, and change the code. hsrc is correct.

- Find the differences in the same way as `verifywarn`. Also read the open issues in `KNOWN_ISSUES.md`.
- Change the code in `src/`, so that the code does what the Instructions tell.
- Run the tests again. A difference is fixed only when its tests pass.
- Remove the fixed issues from `KNOWN_ISSUES.md`.
- Do not change hsrc. When an hsrc section is not clear, stop and report the problem.

## Hooks

Hooks run scripts automatically. They do not need a skill call.

| When | Runs | Result |
| --- | --- | --- |
| After Claude edits a file in `hsrc/` | The linter, on that file | Claude sees the findings. The script fixes the mechanical findings. `lint` fixes the rest. |
| After Claude edits a file in `src/` | The drift check, on that file | Claude sees that the mirror file is stale and that `sync` must run. |
| Before Claude edits an hsrc file with LOCK lines | A script that reads the LOCK lines | Claude sees the LOCK lines before the edit. |
| Before a git commit (pre-commit) | The linter and the drift check, on all files | The commit stops when there is an error. |

## Packaging

All parts are in one Claude Code plugin, in [plugin/](plugin/README.md):

- The skills in this file: `plugin/skills/`
- The hooks: `plugin/hooks/hooks.json`
- The linter and the hook scripts: `plugin/scripts/`
- The syntax, so that all skills read the same version: `plugin/syntax/`

The plugin name is the prefix of each skill name: `/hsrc:init`, `/hsrc:sync`, `/hsrc:verifywarn`. Thus the skill names do not include `hsrc`.
