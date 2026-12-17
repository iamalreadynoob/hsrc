<p align="center">
  <img src="plugin/assets/human-source-banner.svg" alt="Human Source logo: a white pixel-art figure with a red halo holding a lit match, next to the word hsrc" width="480">
</p>

<h1 align="center">Human Source</h1>

<p align="center">
  A human-readable source layer for Python codebases, as a Claude Code plugin.
</p>

**Human Source** (short name **hsrc**) keeps a controlled-language mirror of `src/` in `hsrc/`, and a Sphinx `docs/` folder parallel with it. Skills design, implement, sync, lint and verify both. The design is in [skills.md](skills.md) and [plugin/syntax/README.md](plugin/syntax/README.md).

The plugin, the skill prefix (`/hsrc:<name>`) and the project folder (`hsrc/`) all use the short name.

## Contents

```
plugin/
├── .claude-plugin/plugin.json   # plugin manifest
├── CHANGELOG.md                 # version history
├── assets/
│   ├── human-source.svg         # project logo (square icon)
│   └── human-source-banner.svg  # logo with the hsrc wordmark, used above
├── hooks/hooks.json             # hook configuration
├── scripts/
│   ├── docs_scaffold.py         # writes the docs/ starter files and the API reference pages
│   ├── hook.py                  # hook entry point (lock, edited, commit, never, session, speech)
│   ├── never_again.py           # reads and checks hsrc/NEVER_AGAIN.md
│   ├── speech.py                # saves the speech mode of a session
│   ├── flex.py                  # starts the flex state
│   ├── read.py                  # prints the syntax files for the skills
│   ├── keywords_table.py        # writes the pseudo keyword tables in hsrc/KEYWORDS.md
│   └── lint.py                  # linter, also usable from the command line
├── skills/                      # one folder per skill: /hsrc:<name>
│   ├── init/  sync/  design/  implement/  implement_chain/
│   ├── generalize/  lint/  verifywarn/  verifyedit/  never-again/  speech/  im-dumb/  flex/
│   └── triage/  pr/
└── syntax/                      # the hsrc syntax, read by all skills
```

## Hooks

| Event | Files | What happens |
| --- | --- | --- |
| Before an edit | `hsrc/**/*.md` and `docs/**/*.md` with LOCK lines | Claude sees the LOCK lines before the edit. |
| Before an edit | `docs/reference/api/**/*.md` | Claude sees that a script writes these pages. |
| After an edit | `hsrc/**/*.md` | The linter checks the file. Claude sees the findings. |
| After an edit | `src/**/*.py` | Claude sees that the mirror file and the docs can be stale, or that the mirror file is missing. |
| Session start | `hsrc/NEVER_AGAIN.md` | Claude sees the entries that apply to `all`. |
| Before a read or an edit | Files that match an entry in `hsrc/NEVER_AGAIN.md` | Claude sees the danger and the safe procedure. |
| Before a shell command | Commands that match an entry in `hsrc/NEVER_AGAIN.md` | You must confirm the command. The prompt shows the entry. |
| Each prompt | None | Claude sees the speech mode, when you picked one with `/hsrc:speech`. |
| Before `git commit` | Full tree, `docs/` included | The linter checks the tree. An error stops the commit. |

All hooks except the speech hook do nothing in a project with no `hsrc/` folder.

## Flex: only the parts you need

For a project that cannot use the full structure, such as an open source project of other people:

```
/hsrc:flex                     # start, with an empty hsrc/
/hsrc:flex QuerySet.filter     # cover only this part
```

- `hsrc/` covers only the parts that you name or that a task needs. A missing part is not an error, and no skill asks you for more.
- The code can be in any folder. The mirror path is the path from the project root.
- `hsrc/` stays out of git, through the local file `.git/info/exclude`. Thus `git clean -x` deletes it, and git keeps no history of it. Add `--keep-in-git` to change this.
- The linter never stops a commit, and `docs/` stays as the project has it.

All other skills follow the same rules in such a project. The rules are in [plugin/syntax/flex-state.md](plugin/syntax/flex-state.md).

## Messages for issues and pull requests

```
/hsrc:triage 1234              # triage message from the work of this session
/hsrc:pr                       # PR title and description, with the hsrc template
/hsrc:pr .github/pull_request_template.md   # the same, in the template of the project
```

The message comes back in the chat, ready to copy. The skills post nothing. The readers do not need to know hsrc: the messages have no keywords and no `hsrc/` paths. You can also paste a template or give a link. The rules are in [plugin/syntax/messages.md](plugin/syntax/messages.md).

## Speech modes

`/hsrc:speech` asks which mode you want. `/hsrc:speech humanoid` or `/hsrc:speech instruct` sets the mode directly. The mode stays until the session ends, or until you change it.

| Mode | Responses |
| --- | --- |
| `humanoid` | The usual summary, then an Explanation section in hsrc style |
| `instruct` | Everything in hsrc style, the summary too |
| `off` | No change to the usual style |

## Try it locally

From a Python project with `src/` and `hsrc/`:

```sh
claude --plugin-dir /path/to/hsrc/plugin
```

Or add this repository as a marketplace, then install:

```
/plugin marketplace add /path/to/hsrc
/plugin install hsrc@hsrc
```

## Lost in a repository?

`/hsrc:im-dumb <your question>` explains the answer from zero: where you are, what the words mean, what happens step by step, and which file to open first. Without a question, it explains what the project is and where to start. It works in any repository, also with no `hsrc/` folder, and it changes no files.

## docs/

The skills keep a `docs/` folder parallel with hsrc: Sphinx with MyST Markdown, in the Diátaxis sections, with the API reference from the docstrings. The rules are in [plugin/syntax/docs-folder.md](plugin/syntax/docs-folder.md).

Write the starter files and the API reference pages by hand:

```sh
python3 /path/to/hsrc/plugin/scripts/docs_scaffold.py /path/to/project
```

Build the docs:

```sh
python -m pip install -r docs/requirements.txt
python -m sphinx -W --keep-going -b html docs docs/_build/html
```

Run the linter by hand:

```sh
python3 /path/to/hsrc/plugin/scripts/lint.py /path/to/project
```

## Status

| Part | Status |
| --- | --- |
| Skills | `never-again`, `speech`, `im-dumb`, `flex`, `triage` and `pr` are complete. Claude can start `never-again`, `im-dumb`, `triage` and `pr` itself. The other skills have their purpose only: the Steps sections are not written, and they are user-invoked only (`disable-model-invocation: true`). |
| Linter | Tree checks (HS101–HS107) and the checks of `NEVER_AGAIN.md` (HS108, HS109). The other per-file checks are not written. |
| Keyword tables | Working. `keywords_table.py` writes and checks the pseudo keyword tables. |
| Docs scaffold | Working. `docs_scaffold.py` writes the `docs/` starter files and the API reference pages. |
| Hooks | Working. The after-edit lint hook gives findings only when the per-file checks exist. |

## License

Copyright 2026 Sadık.

Human Source is licensed under the [Apache License, Version 2.0](LICENSE).
