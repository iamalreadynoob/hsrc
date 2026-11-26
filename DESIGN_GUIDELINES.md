# hsrc: A Human-Readable Source Layer for Python Codebases

Nov 25, 2026 · @sado

## Review issues (to discuss)

Issues found in the first review of this document. Remove each item when the decision is in the text below.

1. [ ] **Tables are only partly derivable from code.** `ast` gives Name and Type. Data and Use are human intent. The script must regenerate one half of each table and keep the other half. See "Lifecycle and sync".
2. [ ] **A src-hash cannot detect "hsrc changed, code did not".** The hash line stores only the hash of the source. To detect a pending implement, store a second hash of the hsrc section at the last implement, or use git history.
3. [ ] **The conflict rule pulls in two directions.** "The Process text wins for intent" conflicts with "code changed → rewrite the Process text". Sync cannot tell an intended change from a bug. Proposal: sync flags the section, sets `status: draft`, and a person decides which side is wrong.
4. [ ] **Hash noise.** A hash of the raw source changes when the code is reformatted or a comment changes. Proposal: hash the normalized AST (for example `ast.dump` without positions, with docstrings removed).
5. [ ] **Keyword meaning at implement time is not defined.** For `DF_CLEAN`, does implement call `src/patterns/df_clean.py`, or copy the pattern inline? The choice decides what a keyword guarantees.
6. [ ] **Process granularity.** No rule stops Process from becoming line-by-line English code. Proposal: Process describes intent and decisions, not each statement. Add a short form for trivial methods (getters, simple properties).
7. [ ] **`status: reviewed` has no enforcement.** An agent can write it. Trust is probably enough for the pilot, but the text should say so.
8. [ ] **Broken diagram.** The workflow diagram in "Core idea" is an embed placeholder.

## Problem

AI coding agents make codebases grow faster than developers can follow them. We lose familiarity with our own code, and the intent behind each change stays in chat history.

- **Instructions are not standard.** I write pseudo-code-like instructions in each chat session, but each one has a different shape and vocabulary.
- **Documentation is scattered.** Docstrings, Markdown files and chat answers repeat the same meaning in different words, and they go stale at different speeds.
- **Reading code is expensive.** For a person and for an agent, the only full truth is the code, and reading it costs time and tokens.

The goal is one standard, human-readable layer for every method and process, written in a controlled language with a shared keyword space.

## Core idea

**hsrc** (h for human) is a human-readable mirror of **src**. Every Python file, class and method has a matching definition in a controlled language with a shared keyword space.

Two interpreters connect the layers: **request → hsrc** (draft) and **hsrc → src** (implement). A third flow, **sync**, keeps hsrc current when the code changes.

&#91;embedded content: hsrc workflow · 3 layers, 3 flows\]

The review between hsrc and src is the key step: you approve intent in plain language before code exists.

**Goals**

- **Familiarity:** a person can understand any module from hsrc alone.
- **Determinism:** fixed structure and fixed keywords give the same reading every time.
- **One source of meaning:** hsrc replaces scattered docstrings and Markdown notes.
- **Token efficiency:** agents navigate through hsrc and open `.py` files only to edit them.

## Folder layout and naming

hsrc mirrors src one to one: same folders, same file names, `.md` in place of `.py`.

```
project/
├── src/
│   ├── cleaning.py
│   ├── reports/
│   │   └── build_report.py
│   └── patterns/
│       └── df_clean.py        # reference function for DF_CLEAN
└── hsrc/
    ├── FORMAT.md              # the format spec
    ├── KEYWORDS.md            # the keyword space
    ├── SUMMARY.md
    ├── cleaning.md
    ├── reports/
    │   ├── SUMMARY.md
    │   └── build_report.md
    └── patterns/
        ├── SUMMARY.md
        └── df_clean.md
```

**Rules**

1. All Python code lives in `src/`.
2. All human-readable definitions live in `hsrc/`.
3. File names are identical: `some_code.py` ↔ `some_code.md`.
4. Every folder in `hsrc/` has a `SUMMARY.md` that describes the folder and lists its files with one line each.
5. `hsrc/FORMAT.md` defines the format. Every agent and the linter read it first.
6. `hsrc/KEYWORDS.md` defines every keyword. Each keyword points to a reference function in `src/patterns/`.

## hsrc file format

Each hsrc file uses fixed header levels, so a person and a parser find the same parts in the same places.

| Level | Holds | Example |
| --- | --- | --- |
| `#` | File name and a one-line purpose | `# cleaning.py` |
| `##` | A class, or `Module functions` | `## class SalesCleaner` |
| `###` | A method or function, with a hash and status line | `### load_and_clean` |
| `####` | `Methodology` (tables) and `Process` (text) | `#### Methodology` |

**Methodology tables**

- **Arguments:** name, type, data (what kind of data it holds), use.
- **Returns:** name, type, data, use.
- **Contract:** logs, side effects (file, network, database), raises, pure (yes/no). This replaces the earlier "specs" table and is still open for change.

**Process** explains what the code does: numbered steps in free text, using the writing rules and keywords below.

**Example:** `hsrc/cleaning.md`

```markdown
# cleaning.py
Clean raw sales data before analysis.

## class SalesCleaner

### load_and_clean
<!-- src-hash: 9f2c1a | status: reviewed -->

#### Methodology
**Arguments**
| Name | Type | Data | Use |
|---|---|---|---|
| path | Path | Raw sales CSV | Source file to read |

**Returns**
| Name | Type | Data | Use |
|---|---|---|---|
| df | pd.DataFrame | Clean sales rows | Input for REPORT_BUILD |

**Contract**
| Logs | Side effects | Raises | Pure |
|---|---|---|---|
| yes | reads file | FileNotFoundError | no |

#### Process
1. DF_CLEAN the file at `path`.
2. Remove the rows where `amount` is less than 0.
3. Return the clean table.
```

## Writing rules and keywords

Free text gives flexibility; fixed rules and keywords give the determinism. The writing ruleset combines clean-writing practice with ASD-STE principles.

**Writing rules (draft)**

1. One instruction per step.
2. Procedural sentences: 20 words or fewer. Descriptive sentences: 25 words or fewer.
3. Use the active voice and the imperative in Process steps.
4. Use only words from the approved word list. Use one word for one meaning.
5. Do not use "it" or "this" when the noun is not clear.
6. Write names from the code (arguments, columns) in `code` format.

**Keywords**

A keyword is an uppercase name for a pattern that repeats, such as `DF_CLEAN`. Each keyword has an entry in `KEYWORDS.md` and a reference function in `src/patterns/`. The keyword is a name for code that exists, so its meaning cannot drift.

```markdown
## DF_CLEAN(dedupe=True, drop_na=True)
Reference: src/patterns/df_clean.py

1. Read the file with pandas.
2. Normalize the column names to snake_case.
3. If `dedupe`, remove duplicate rows.
4. If `drop_na`, remove rows with empty values.
5. Return the final table.
```

Keep the keyword space small and versioned. Keywords follow the domain-driven design idea of a ubiquitous language: the same words in conversation, in hsrc and in code.

## EXPAND markers and status

An EXPAND marker in hsrc asks the coding agent to fill that section. It sits alone on its line, so normal prose never triggers it.

| Marker | What the agent does |
| --- | --- |
| `EXPAND?[free text]` | Asks you questions first, then fills the section |
| `EXPAND![free text]` | Fills the section without asking |

Every method section carries a status in its hash line:

- `status: draft` — written or filled by an agent, not yet reviewed. The linter shows a warning.
- `status: reviewed` — you approved it. Only reviewed sections go to **implement**.

An unresolved EXPAND marker is a linter error in CI.

## Lifecycle and sync

Specs must change every time the code changes. To make this cheap, each hsrc file has two kinds of parts.

| Part | Source of truth | Who updates it |
| --- | --- | --- |
| Arguments, Returns tables | The code (signature, type hints) | A script, using Python's `ast` |
| Contract table | The code, where it can be read | Script first, agent for the rest |
| Process text | Your intent | You or an agent, then your review |
| SUMMARY.md files | The hsrc files below them | Sync, bottom-up |

**Drift detection.** Each method section stores a hash of the method's source. When the hash no longer matches, the section is stale. The check runs as a Claude Code hook after edits and in pre-commit.

**Both directions**

- Code changed, hsrc did not → regenerate the tables and rewrite the Process text for review.
- hsrc changed, code did not → a pending implement. Sync reports it and does not revert it.

**Conflict rule.** The code wins for tables. The Process text wins for intent: if they disagree, the code is the bug.

**Type hints are required** in `src/`, so the tables can be extracted without guessing.

## Linter

A ruff-like library handles every check that can be done mechanically. The **lint** agent handles only what needs judgement.

| Code | Family | Checks |
| --- | --- | --- |
| HS1xx | Structure | Matching `.md` for every `.py`, SUMMARY.md per folder, header levels, required subsections, table columns |
| HS2xx | Cross-check with src | Every class and method has a section and the reverse; tables match signatures and type hints; stale hashes |
| HS3xx | Keywords | Undefined keyword, keyword without a reference function, wrong parameters, unused keyword |
| HS4xx | Writing | Sentence length, one instruction per step, passive voice, unapproved words, unclear pronouns |
| HS5xx | Markers | Unresolved EXPAND (error), `status: draft` (warning) |

**Behavior**

- Output: `file:line:col CODE message`.
- `--fix` for mechanical fixes only: tables, header levels, SUMMARY.md stubs, hashes. Prose is never auto-fixed.
- Config in `pyproject.toml` under `[tool.hsrc]`, with select and ignore lists.
- Runs in pre-commit, in CI and as a Claude Code hook.

**Build notes**

- `markdown-it-py` reads headers and tables; Python's `ast` reads the code. These cover HS1, HS2, HS3 and HS5.
- For HS4, use Vale (an existing prose linter with custom rules and word lists) instead of writing a new one.
- Build the approved word list from our own vocabulary, guided by STE principles. Do not copy the official ASD-STE100 dictionary, which has its own distribution terms.

## Agents

Eight core agents cover the workflow, plus one for later. They all read `FORMAT.md` and `KEYWORDS.md`, and the linter checks their output.

| Agent | Input → output | Script or agent | Notes |
| --- | --- | --- | --- |
| init\_hsrc | src → hsrc | Both | Two modes: scaffold a new project, or take over existing code |
| sync | src changes → updated hsrc | Mostly script | Script: hashes, tables, SUMMARY.md list. Agent: rewrites flagged prose only |
| lint | hsrc → findings, prose fixes | Linter + agent | Linter for rules, agent for judgement and rewording |
| keywords | Repeated patterns → new keyword | Agent | Proposes the KEYWORDS.md entry and the reference function |
| draft | Request or EXPAND → hsrc | Agent | Stops at `status: draft` for your review |
| implement | Reviewed hsrc → src | Agent | Works only on `status: reviewed` sections |
| verify | hsrc + src → pass/fail | Agent | Separate from implement; writes and runs tests from Process and Contract |
| implement\_chain | Request → hsrc → src | Agent | draft → your review → implement → verify |
| ask (later) | Question → answer | Agent | Answers from SUMMARY.md and hsrc; opens `.py` only when needed |

**Build order**

1. `FORMAT.md` (the format spec)
2. Linter: HS1, HS2, HS5 first
3. sync
4. init\_hsrc
5. draft, implement, verify
6. implement\_chain
7. keywords, lint agent, ask

## Related work and positioning

Spec-driven development is a crowded field. hsrc is different in its goal: it keeps **humans** familiar with a growing codebase, not only agents on track.

| Work | What it does | How hsrc differs |
| --- | --- | --- |
| [GitHub Spec Kit, AWS Kiro, Tessl](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | Spec-first workflows for coding agents (constitution → specify → plan → tasks) | Strict 1:1 mirror of the code, controlled language, deterministic linter |
| [CodeSpeak](https://codespeak.dev/docs) | Plain-English `.cs.md` specs compiled to code; [moving to intent capture from prompts](https://codespeak.dev/blog/spindle-20260713) | Works inside Claude Code; tables derived from code; human-written intent |
| [SudoLang](https://github.com/paralleldrive/sudolang) | Pseudocode language for instructing LLMs | Documents a codebase instead of instructing a model |
| Literate programming (Knuth) | Program written as prose with code inside | Prose and code are separate, synced files |
| Controlled natural languages (ASD-STE100, Attempto Controlled English) | Restricted grammar and vocabulary for clarity | Applied to code documentation, with keywords bound to functions |
| Domain-driven design | Ubiquitous language shared by the team | The keyword space is that language, made checkable |

Birgitta Böckeler's three levels place hsrc: spec-first and spec-anchored today, spec-as-source as the long-term aim ([InfoWorld overview](https://infoworld.com/article/4171332/four-cutting-edge-tools-for-spec-driven-development.html)).

## Roadmap, risks and open questions

The plan is pilot first, then thesis, then open source. Each step feeds the next.

1. **Pilot at the firm** on one Python project. Present it as a small experiment.
2. **Master's thesis** on the pilot. Research question: does a controlled-language mirror of the code improve comprehension and agent efficiency?
3. **Open source** the format spec and the linter after they survive the pilot.

**Pilot measures**

- Time to understand an unfamiliar module, with and without hsrc
- How often hsrc sections go stale
- Tokens used by agent tasks, with and without hsrc
- Team time spent maintaining hsrc

**Risks**

- Writing and maintaining hsrc costs time. The pilot must show that it pays for itself.
- Agents may read code well enough that the token argument weakens. The comprehension argument does not depend on this.

**Open questions**

- [ ] Final columns of the Contract table
- [ ] Header rules for private methods, properties, decorators and async methods
- [ ] Keep short docstrings generated from hsrc, or drop docstrings
- [ ] Check IP ownership in the employment contract before open-sourcing
- [ ] Talk to a thesis advisor about scope and publishing order
