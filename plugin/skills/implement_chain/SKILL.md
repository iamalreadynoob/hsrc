---
name: implement_chain
description: Change a user request into hsrc, then into Python code, in one run (design, then implement automatically). Use when the user wants a change made end to end.
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *)
---

# implement_chain

Change a user request into hsrc, then into code, in one run.

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" skills/design/SKILL.md`. The path starts at the plugin folder. Read one file in each command.
- If `hsrc/FLEX.md` exists: `../../syntax/flex-state.md`. Its rules are more important than the rules in this skill.
- `../design/SKILL.md` and `../implement/SKILL.md`. These paths are relative to the folder of this skill.

## Purpose

- Do `design`: hsrc and the docs pages change.
- When `design` is complete, start `implement` automatically: the code, the docstrings and the changelog change.

## Rules

1. Follow the rules of `design` in the first step, and the rules of `implement` in the second step.

## Steps

Not written yet.
