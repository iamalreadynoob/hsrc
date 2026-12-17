# hsrc skills

The skills run the hsrc workflow in Claude Code. This file gives only the purpose of each skill. The skill files come later.

| Skill | Input → output | Purpose |
| --- | --- | --- |
| init | repository → hsrc + docs | Set up the hsrc structure and `docs/` for the first time |
| flex | user choice → part of hsrc | Use hsrc for only some parts of a project, with no full mirror |
| sync | src changes → updated hsrc + docs | Make the hsrc files and the docs match the code again |
| design | user conversation → hsrc + docs | Change a request into hsrc and the matching docs pages |
| implement | hsrc → src | Change hsrc into Python code, docstrings and changelog entries |
| implement_chain | user conversation → hsrc + docs → src | Do `design`, then `implement`, in one run |
| generalize | hsrc → keywords | Replace repeated patterns with keywords |
| lint | linter findings → fixed hsrc | Fix the findings that need judgement |
| verifywarn | hsrc + src + docs → issues | Find where the code or the docs do not do what hsrc tells, and report it |
| verifyedit | hsrc + src → fixed src | Find the same differences in the code, and fix the code |
| never-again | mistake or danger → `NEVER_AGAIN.md` | Record a dangerous mistake, so that it does not occur again |
| speech | user choice → style of the responses | Set how Claude writes its chat responses for the session |
| triage | session → message | Write a triage message for an issue |
| pr | diff + session → message | Write the title and the description of a pull request |
| im-dumb | question → explanation from zero | Explain a repository to a person who is completely lost |

## Rules for all skills

1. Read the `plugin/syntax/` folder before you write or change hsrc.
2. Do not change locked parts. See [LOCK lines](plugin/syntax/README.md#lock-lines).
3. All hsrc output must follow the syntax. The linter checks it.
4. Keep `docs/` parallel with hsrc. A skill that changes hsrc also changes the matching `docs/` pages, in the same run. See [docs-folder.md](plugin/syntax/docs-folder.md).
5. Follow the entries in `hsrc/NEVER_AGAIN.md`. See [never-again-file.md](plugin/syntax/never-again-file.md).

## Flex state

When `hsrc/FLEX.md` exists, `hsrc/` covers only some parts of the project. Then all skills follow [flex-state.md](plugin/syntax/flex-state.md), which is more important than this file. The skills work only on the covered parts. They do not ask for more coverage, and they do not change `docs/`.

## hsrc and docs

`docs/` is the traditional documentation of the project: Sphinx with MyST Markdown, in the Diátaxis sections, with the API reference from the docstrings. hsrc is for the people and agents that change the code. `docs/` is for the people that use the code.

No skill is only for the docs. Each skill keeps `docs/` parallel with hsrc as part of its own work:

| Skill | hsrc | docs |
| --- | --- | --- |
| init | Makes hsrc | Makes `docs/`, the introduction and the architecture page |
| flex | Makes the parts that the user names | No change |
| sync | Follows the code | Follows hsrc; API pages; changelog |
| design | Gets the new sections | Pages that tell the new behavior |
| implement | No change | Docstrings; API pages; changelog |
| generalize | Gets keywords | No change: the docs do not use keywords |
| lint | Gets fixes | Fixes `HS106` and `HS107` |
| verifywarn | Gets issues | Reports pages and docstrings that do not agree with hsrc |
| verifyedit | No change | Docstrings; changelog |
| never-again | Gets entries in `NEVER_AGAIN.md` | No change |
| speech | No change | No change |
| im-dumb | No change | No change |
| triage, pr | No change | No change |

## When hsrc and src do not agree

Three skills handle a difference between hsrc and src. Each skill starts from a different decision.

| Decision | Skill | What changes |
| --- | --- | --- |
| The code is correct. | `sync` | hsrc and docs |
| hsrc is correct. | `verifyedit` | src |
| No decision yet | `verifywarn` | Only `hsrc/KNOWN_ISSUES.md` |

## init

Set up hsrc in a repository for the first time.

- Make `hsrc/` as a mirror of `src/`: one `.md` file for each `.py` file, and one `SUMMARY.md` and one `KEYWORDS.md` in each folder.
- Make an empty `hsrc/KNOWN_ISSUES.md` and an empty `hsrc/NEVER_AGAIN.md`.
- Write the pseudo keyword tables at the top of `hsrc/KEYWORDS.md`.
- Fill the parts that come from the code: headers, names, types, scopes and default values.
- Write the first drafts of the human parts: summaries, Description cells and Instructions.
- Make `docs/` with `docs_scaffold.py`. Write the first drafts of the introduction and the architecture page from the `SUMMARY.md` files.
- Report the public names with no docstring. Add the docstrings only when the user agrees.
- Work on a new repository with no code, and on a repository with existing code.

## flex

Use hsrc in a project that cannot have the full structure. It is the opposite of `init`.

- Make only `hsrc/FLEX.md`. Hide `hsrc/` from git with `.git/info/exclude`.
- Cover only the files, classes and functions that the user names.
- Do not push the user to cover more.

## sync

Make the hsrc files and the docs match the code again after the code changes.

- Find the Python files that changed since the last sync.
- Update the parts that come from the code: add, remove and update rows and sections.
- Rewrite the Instructions that do not match the code now.
- Update the `SUMMARY.md` files from the lowest folder up.
- Update the docs pages that match the changed hsrc parts. Update the API pages with `docs_scaffold.py`.
- Add a changelog entry for each code change that a user can see.
- Update the pseudo keyword tables in `hsrc/KEYWORDS.md` when the plugin version changes.
- Report locked parts that are stale, and do not change them.
- Report hsrc changes that have no code change yet. These changes wait for `implement`.
- Make `hsrc/NEVER_AGAIN.md` when it is missing. Report its stale paths.
- Remove the issues in `KNOWN_ISSUES.md` that the new hsrc text fixes.

## design

Change a user request into hsrc.

- Talk with the user until the request is clear. Ask questions when a part of the request is not clear.
- Write the new or changed sections in hsrc.
- Use the keywords that exist when they fit.
- Change the docs pages that match the new hsrc sections.
- Do not change `src/`.

## implement

Change hsrc into Python code.

- Find the hsrc sections that have no matching code, or that changed after the code.
- Write or change the code in `src/`, so that the code does what the Instructions tell.
- Use the definition of each keyword from the nearest scope.
- Write the docstrings from hsrc. Add a changelog entry for each change that a user can see.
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
- Do not change `docs/`: the docs do not use keywords.

## lint

Fix the linter findings that a script cannot fix.

- The linter is a script, not a skill. Hooks run it automatically (see [Hooks](#hooks)). The script fixes the mechanical findings: tables, header levels, missing files.
- This skill fixes the findings that need judgement: long sentences, more than one instruction in a step, passive voice, unapproved words, unclear "it" and "this", empty Description cells.
- Rewrite the text and keep its meaning. When the meaning is not clear, ask the user.
- Do not change locked parts. Report the findings in them.

## verifywarn

Find where the code does not do what hsrc tells, and report the differences. Change no code and no hsrc text.

- Compare each hsrc section with its code.
- Compare the docstrings and the docs pages with hsrc. Build the docs and run their code examples.
- When an Instructions step gives a result that a test can check, write and run a test.
- Show the differences to the user.
- Add each difference to `hsrc/KNOWN_ISSUES.md` (see [known-issues-file.md](plugin/syntax/known-issues-file.md)).

## verifyedit

Find where the code does not do what hsrc tells, and change the code. hsrc is correct.

- Find the differences in the same way as `verifywarn`. Also read the open issues in `KNOWN_ISSUES.md`.
- Change the code in `src/`, so that the code does what the Instructions tell. Fix the docstrings too.
- Add a changelog entry for each fix that a user can see.
- Run the tests again. A difference is fixed only when its tests pass.
- Remove the fixed issues from `KNOWN_ISSUES.md`.
- Do not change hsrc. When an hsrc section is not clear, stop and report the problem.

## never-again

Record a dangerous mistake or a known danger in `hsrc/NEVER_AGAIN.md`.

- Start after a dangerous mistake, or when the user asks. Claude can start this skill itself.
- Write a draft from the facts. Add it only when the user approves the exact text.
- Change stale entries after the user approves. Do not change locked parts.
- Do not remove entries. Only a person removes them.

## speech

Set the style of the chat responses for the full session.

- Ask the user to pick `humanoid` or `instruct`. With an argument, set the mode directly. `off` stops the mode.
- `humanoid`: the usual summary, then an Explanation section in hsrc style.
- `instruct`: everything in hsrc style, the summary too.
- Change only the chat responses. Do not change files, code or commit messages.

## im-dumb

Explain a question about a repository to a person who is completely lost.

- Made for large open source projects. It works in any repository, also with no `hsrc/` folder.
- Read the real code, and follow one path with one real example. Do not show everything.
- Give a short answer, a map, a comparison, the necessary words, the steps, and the first file to open.
- Change no files. Claude can start this skill itself.

## triage

Write a triage message for an issue from the work of the session.

- Give the status, the behavior, the steps to reproduce, the cause, the impact and the next step.
- Write only facts from the session. Tell what nobody checked.
- Return the message in the chat. Do not post it.

## pr

Write the title and the description of a pull request from the diff and the session.

- Use the default template. When the user gives the template of the project, fill that template and keep its headers.
- Tick only the checkboxes that the facts show. Leave the personal statements to the user.
- Return the message in the chat. Do not open the pull request.

Both messages follow [messages.md](plugin/syntax/messages.md): the structure of hsrc, without keywords and other hsrc words.

## Hooks

Hooks run scripts automatically. They do not need a skill call.

| When | Runs | Result |
| --- | --- | --- |
| After Claude edits a file in `hsrc/` | The linter, on that file | Claude sees the findings. The script fixes the mechanical findings. `lint` fixes the rest. |
| After Claude edits a file in `src/` | The drift check, on that file | Claude sees that the mirror file is stale and that `sync` must run. |
| Before Claude edits an hsrc file with LOCK lines | A script that reads the LOCK lines | Claude sees the LOCK lines before the edit. |
| At the start of a session, and when Claude reads or edits a file | A script that reads `hsrc/NEVER_AGAIN.md` | Claude sees the entries that apply. |
| Before Claude runs a shell command | The same script | The user must confirm a command that matches an entry. |
| On each prompt | A script that reads the speech mode of the session | Claude keeps the style that the user picked. |
| Before a git commit (pre-commit) | The linter and the drift check, on all files, `docs/` included | The commit stops when there is an error. |

## Packaging

All parts are in one Claude Code plugin, in [plugin/](plugin/):

- The skills in this file: `plugin/skills/`
- The hooks: `plugin/hooks/hooks.json`
- The linter, the hook scripts and the docs script: `plugin/scripts/`
- The syntax, so that all skills read the same version: `plugin/syntax/`

The plugin name is the prefix of each skill name: `/hsrc:init`, `/hsrc:sync`, `/hsrc:verifywarn`. Thus the skill names do not include `hsrc`.
