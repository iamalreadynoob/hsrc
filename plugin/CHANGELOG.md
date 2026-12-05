# Changelog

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
