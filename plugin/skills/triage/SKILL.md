---
name: triage
description: Write a triage message for an issue from the work done in this session, as Markdown in the chat that the user can paste. Tells if the problem is real, how to reproduce it, the cause, the impact and the next step. Use when the user asks for a triage message, or for a comment with the findings about an issue. Does not post anything.
argument-hint: "[issue number, link or text]"
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *)
---

# triage

Change the findings of this session into a triage message for an issue. A maintainer who was not here can decide what to do next.

Issue from the user: "$ARGUMENTS"

## Read first

- `syntax/messages.md`. To read it, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/messages.md`.

## Rules

1. The source is the work of this session. Do not start a new investigation to fill the sections. You can read a file or the git state again to make sure that a fact is correct.
2. If the session has no work about the issue, say so. Ask the user if you must look into the issue first. Do not write an empty triage.
3. Do not write a message for a different problem than the issue. If the session found a second problem, tell the user below the message.
4. Do not change files.

## Steps

1. Find the issue: the argument, or the issue that the session is about. If the session is about more than one issue, ask which one. If the user gave a number or a link and the text is not in the conversation, read it with `gh issue view` when `gh` is available. Otherwise, ask the user to paste the text.
2. Collect the facts from the session: what was run, the results, the code that was read, and what was not possible.
3. Choose one status:

   | Status | Use when |
   | --- | --- |
   | Confirmed | The problem occurred in this session |
   | Cause found, not reproduced | The code shows the problem, but nobody ran it |
   | Not reproduced | The steps ran, and the problem did not occur |
   | Needs information | A fact from the reporter is necessary to continue |
   | Works as intended | The code or the docs show that the behavior is intended |
   | Duplicate | A different issue has the same cause. Give its number. |

4. Write the message from the template.
5. Compare each statement with the facts from step 2. Remove or correct each statement that has no source.

## Template

Required: the title, **Status**, the first sentence, and **Next step**.

```markdown
## Triage: short name of the problem

**Status:** Confirmed

One sentence: what is the problem, and who has it?

### Behavior

| | Result |
| --- | --- |
| Expected | ... |
| Actual | ... |

### How to reproduce

1. One action.
2. One action.

Environment: project version or commit, language version, operating system.

### Cause

One sentence: why does the problem occur?

- `path/file.py:120` at `abc1234`: what this code does wrong.
- Evidence: the test, the command or the code that shows the cause.

### Impact

- Who and what the problem affects.
- Since which version, when known.
- Workaround, when there is one.

### Next step

One sentence: what do you propose?

- The change, and where it goes. Or the questions for the reporter.

### Not checked

- Each thing that can change the result and that nobody checked.
```

Show the smallest code example that reproduces the problem in **How to reproduce**, when there is one. For "Needs information", put the questions in **Next step** as a numbered list, so that the reporter can answer by number.
