# Flex state

In the flex state, `hsrc/` covers only the parts of a project that somebody asked for or that a task needs. It is for projects that cannot use the full hsrc structure, such as an open source project of other people.

A project is in the flex state when `hsrc/FLEX.md` exists. The skill `flex` makes this file. In the flex state, the rules in this file are more important than all other rules in this folder and in the skills. Rules that this file does not change stay the same: the writing rules, the keywords, the LOCK lines and the header levels.

## Main rules

1. **Cover only what is necessary.** Add a part to hsrc in two cases only: the user asks for it, or the current task changes it or cannot continue without it.
2. **Do not push.** Do not tell the user that parts are missing. Do not propose more coverage, a full mirror or `init`. Do not show a coverage count.
3. **A missing part means "not covered".** It does not mean that the code does not exist, and it is not a difference, an issue or an error.
4. **The project belongs to other people.** hsrc adapts to the project. Do not change the project to agree with hsrc.

## Differences from the full structure

| Subject | Full structure | Flex state |
| --- | --- | --- |
| Code folder | All code is in `src/` | The code stays where it is |
| Mirror path | `src/a/b.py` → `hsrc/a/b.md` | The path from the project root: `django/db/models/query.py` → `hsrc/django/db/models/query.md`. Also `src/a/b.py` → `hsrc/src/a/b.md`. |
| Mirror files | One for each Python file | Only for the covered files |
| Sections in a mirror file | All classes and methods | Only the covered ones. The Arguments and Methods tables list only the covered names. |
| `SUMMARY.md` | One in each folder | Only when the user asks. It lists only the covered objects. |
| `KEYWORDS.md` | One in each folder | Only when the project defines a keyword. The pseudo keyword tables are not necessary. |
| `KNOWN_ISSUES.md`, `NEVER_AGAIN.md` | Always in the root | Made when there is a first entry |
| `docs/` | Parallel with hsrc | Not part of hsrc. The docs of the project follow the rules of the project. |
| Type hints | Required | Not required. Write `-` for the type when the code has no type hint. Do not add type hints to the code. |
| Docstrings | Come from hsrc | Follow the style of the project |
| Linter | Errors stop a commit | All findings are warnings. They never stop a commit. |

## Template of FLEX.md

`scripts/flex.py` writes this file. The user can add notes below the text. Agents read the notes and do not change them.

```markdown
# Flex

This project uses hsrc in the flex state: `hsrc/` covers only some parts of the code. A part that is not here is not covered. That is correct, and not an error.
```

## Git

1. `scripts/flex.py` adds `/hsrc/` to `.git/info/exclude`. Thus `hsrc/` does not go into a commit or a pull request, and no file of the project changes. With `--keep-in-git`, the script does not do this.
2. Search tools usually skip files that git ignores. To find the hsrc files, run `find hsrc -name '*.md'`, then read them by path.
3. Git does not keep a history of an excluded `hsrc/`. Thus look at a file before you remove text from it. `git clean -x` deletes the full folder.

## What each skill does

| Skill | In the flex state |
| --- | --- |
| `flex` | Makes `hsrc/FLEX.md`. Covers the parts that the user names. |
| `init` | Does not start by itself on a flex project. See its Rules. |
| `design` | Covers the parts that the request changes, then writes the change there. Does not change `docs/`. |
| `implement` | Changes the code from the covered sections that changed. The code, the docstrings, the tests and the changelog follow the rules of the project, such as `CONTRIBUTING`. |
| `implement_chain` | `design`, then `implement`, as above |
| `sync` | Updates only the covered parts. Does not add new files or members. When the source of a covered part moved or was removed, for example after `git pull`, asks the user before it moves or removes the hsrc part. |
| `generalize` | Looks only at the covered parts |
| `lint` | Fixes findings only in the files that the user names, or in all covered files when the user names none. Does not make missing files. |
| `verifywarn` | Compares only the covered parts. Puts its tests in `hsrc/_checks/`, not in the tests of the project. |
| `verifyedit` | Changes the code only for the covered parts. Follows the rules of the project. |
| `never-again` | No difference. The paths in `Applies to` start at the project root. Without a git history, the ID of a removed entry can come back: look for the ID in the code before you use it. |
| `speech`, `im-dumb`, `triage`, `pr` | No difference |

Skills do not run `docs_scaffold.py` and `keywords_table.py` in the flex state.
