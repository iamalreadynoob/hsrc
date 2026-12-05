# hsrc plugin

Claude Code plugin for hsrc, a human-readable source layer for Python codebases. The design is in [../skills.md](../skills.md) and [syntax/README.md](syntax/README.md).

## Contents

```
plugin/
├── .claude-plugin/plugin.json   # plugin manifest
├── CHANGELOG.md                 # version history
├── hooks/hooks.json             # hook configuration
├── scripts/
│   ├── hook.py                  # hook entry point (lock, edited, commit)
│   ├── keywords_table.py        # writes the pseudo keyword tables in hsrc/KEYWORDS.md
│   └── lint.py                  # linter, also usable from the command line
├── skills/                      # one folder per skill: /hsrc:<name>
│   ├── init/  sync/  design/  implement/  implement_chain/
│   └── generalize/  lint/  verifywarn/  verifyedit/
└── syntax/                      # the hsrc syntax, read by all skills
```

## Hooks

| Event | Files | What happens |
| --- | --- | --- |
| Before an edit | `hsrc/**/*.md` with LOCK lines | Claude sees the LOCK lines before the edit. |
| After an edit | `hsrc/**/*.md` | The linter checks the file. Claude sees the findings. |
| After an edit | `src/**/*.py` | Claude sees that the mirror file can be stale, or is missing. |
| Before `git commit` | Full tree | The linter checks the tree. An error stops the commit. |

All hooks do nothing in a project with no `hsrc/` folder.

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

Run the linter by hand:

```sh
python3 /path/to/hsrc/plugin/scripts/lint.py /path/to/project
```

## Status

| Part | Status |
| --- | --- |
| Skills | Purpose only. The Steps sections are not written. All skills are user-invoked only (`disable-model-invocation: true`). |
| Linter | Tree checks only (HS101–HS105). The per-file checks are not written. |
| Keyword tables | Working. `keywords_table.py` writes and checks the pseudo keyword tables. |
| Hooks | Working. The after-edit lint hook gives findings only when the per-file checks exist. |
