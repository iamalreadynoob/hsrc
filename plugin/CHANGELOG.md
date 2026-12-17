# Changelog

## 1.1.0 · 2026-12-17

- New file `hsrc/NEVER_AGAIN.md`: the past mistakes and the known dangers of the project. Each entry gives one rule, where it applies, the danger, the safe procedure, the origin and the test. The format is in `syntax/never-again-file.md`.
- New skill `never-again`: it adds, changes and checks the entries. Claude can start it without a user call, and the user approves each entry before Claude writes it.
- Each entry can have its own LOCK lines, directly after its `##` header. The lock hook shows them.
- New hooks show the entries that apply: when Claude reads or edits a matching file, and at the start of a session for `all`. The user must confirm a command that matches a `$` pattern.
- New skill `speech`: the user picks how Claude writes its chat responses for the rest of the session. `humanoid` gives the usual summary and then an explanation in hsrc style. `instruct` gives everything in hsrc style. `/hsrc:speech off` stops the mode. A hook reminds Claude of the mode on each prompt. This skill also works in a project with no `hsrc/` folder.
- New skill `im-dumb`: it explains a question about a repository from zero, for a person who is completely lost. It is made for large open source projects, and works in any repository, also with no `hsrc/` folder. Claude can start it without a user call.
- New skill `flex`: it starts hsrc in the flex state, for projects that cannot use the full structure, such as open source projects of other people. `hsrc/` then covers only the parts that the user names or that a task needs. The code does not have to be in `src/`.
- In the flex state (`hsrc/FLEX.md` exists), all skills, hooks and scripts follow `syntax/flex-state.md`: a missing part is correct, `docs/` belongs to the project, and the linter gives only warnings that never stop a commit. `hsrc/` stays out of git through `.git/info/exclude`.
- New skill `triage`: it writes a triage message for an issue from the work of the session.
- New skill `pr`: it writes the title and the description of a pull request. It uses its own template, or fills the template of the project when the user gives one.
- `triage` and `pr` return the message in the chat and post nothing. The messages use the structure of hsrc without the keywords and other hsrc words. The rules are in `syntax/messages.md`. Both skills work in any repository, and Claude can start them without a user call.
- Fixed: Claude had no permission to read the syntax files of the plugin from a different project. The new script `scripts/read.py` prints them, and each skill that needs them allows it.
- New script `scripts/never_again.py`: it reads and checks the entries, and gives the next free ID.
- New linter checks `HS108` (the format of an entry is wrong) and `HS109` (a path or a test in an entry does not exist). `HS108` stops a commit. `HS109` does not.
- `HS103` also reports a missing `NEVER_AGAIN.md`. Upgrade: run `/hsrc:sync` in a project from 1.0.0, so that the file exists and the pseudo keyword tables match again.

## 1.0.0 · 2026-12-08

- The project has a full name: Human Source. The short name hsrc stays for the plugin, the skill prefix (`/hsrc:<name>`) and the `hsrc/` folder.
- New logo in `assets/`: a square pixel-art icon, and a banner with the hsrc wordmark. The README shows the banner.
- The project is licensed under the Apache License 2.0. The license text is in `LICENSE` at the repository root, and the manifest gives `"license": "Apache-2.0"`.
- The pseudo keyword tables give `plugin 1.0.0` in their start marker. Upgrade: run `/hsrc:sync` in a project from 0.3.0, so that the tables match again.

## 0.3.0 · 2026-12-07

- The skills keep a `docs/` folder parallel with hsrc: the traditional documentation for the users of the code. No new skill: each skill that changes hsrc also changes the matching docs pages, in the same run.
- The docs follow the common practice of the Python community: Sphinx with MyST Markdown, the Diátaxis sections, the API reference from Google-style docstrings through autodoc, a Keep a Changelog file and a Read the Docs configuration.
- New syntax file `syntax/docs-folder.md`: the docs structure, the map from each hsrc part to its docs part, the docstring rules, the page rules and the changelog rules.
- New script `scripts/docs_scaffold.py`: it makes the `docs/` starter files, and writes the API reference tree `docs/reference/api/` from `src/`.
- New linter checks `HS106` (a required docs file is missing) and `HS107` (the API reference pages are missing or out of date). The commit hook stops a commit on these errors. Upgrade: run `/hsrc:sync` in a project from 0.2.0.
- Docs pages can have LOCK lines, written as MyST comments: `% LOCK:`. The lock hook shows them, and warns before a hand edit of the API reference pages.
- `KNOWN_ISSUES.md` can hold differences between hsrc and a docs page. `sync` fixes them.

## 0.2.0 · 2026-11-27

- The root `hsrc/KEYWORDS.md` shows the pseudo keywords and the source keywords in two tables at the top. A developer sees all standard keywords and their meaning in the project.
- New script `scripts/keywords_table.py` writes and checks the tables. It marks pseudo keywords that the project overrides. It does not edit a file with LOCK lines.
- New linter check `HS105`: the pseudo keyword tables are missing or out of date. The commit hook stops a commit on this error.
- `init` writes the tables. `sync` updates them.
- `lock_lines` moved from `hook.py` to `lint.py`, so all scripts use one parser for LOCK lines.

## 0.1.0 · 2026-11-26

- First plugin structure: manifest, hooks, nine skills with their purpose (steps not written), and the `syntax/` folder.
- Hooks: show LOCK lines before an hsrc edit, lint after an hsrc edit, flag stale mirrors after a src edit, check the tree before `git commit`.
- Linter: tree checks `HS101`–`HS104`.
