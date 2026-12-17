---
name: pr
description: Write a pull request message (title and description) from the changes on the branch and the work done in this session, as Markdown in the chat that the user can paste. Uses its own template, or fills the template of the project when the user gives one as a path, a link or pasted text. Use when the user asks for a PR message, a PR description or to fill a PR template. Does not open the pull request.
argument-hint: "[path, link or text of a template]"
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *)
---

# pr

Write the title and the description of a pull request. A reviewer who was not here understands why the change exists, what it does and how to check it.

Argument from the user: "$ARGUMENTS"

## Read first

- `syntax/messages.md`. To read it, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/messages.md`.

## Rules

1. The diff is the source for what changed. The session is the source for why. When the two do not agree, the diff is correct, and you tell the user below the message.
2. Describe only the changes that go into the pull request. Do not describe attempts that the session removed.
3. Do not commit, push or open the pull request. Do not change files.

## Steps

1. Choose the template:
   1. If the user gave a template now or earlier in the session, use that template. The argument can be a path, a link, the text, or other information such as an issue number.
   2. Otherwise, use the [default template](#default-template). If the project has its own template, such as `.github/PULL_REQUEST_TEMPLATE.md`, tell the user in one sentence below the message that `/hsrc:pr <path>` fills it.
2. Find the changes: the commits and the diff from the point where the branch left the base branch. Include changes that are not committed, and tell the user below the message that they are not in a commit yet. If there are no changes, tell the user and stop.
3. Find the reason in the session, in the commit messages and in the issue.
4. Find what was tested in the session after the last code change, with the command and the result.
5. Write the title: 70 characters or fewer, in the form that the project uses in its last commits. If the log shows no clear form, start with a verb: "Fix ...", "Add ...".
6. Fill the template.
7. Compare each statement with the diff and the test results. Remove or correct each statement that has no source.
8. Return the title in its own code block, and then the description.

## Default template

Required: the first sentence, **Why**, **What changed** and **How to check**.

```markdown
One sentence: what does the change do for a user of the project?

### Why

One sentence: what is the problem without the change?

- Fixes #123

### What changed

- `path/file.py`: what is different now.

### How it works

1. One step, when the change is not clear from the diff.

### How to check

1. One action, and the result to expect.

Tests: the command that ran, and its result. Or "Not run", and the reason.

### Notes for the reviewer

- Behavior that changes for users of the project.
- Decisions with a second good option, and why this option.
- Work that is not in this pull request.
```

Write `Fixes #123` only when the user or the session gives the number, and the change fixes the full issue. For a part of an issue, write `Refs #123`.

## Template of the project

The template of the project is more important than the structure rules in `messages.md`. The other rules there still apply.

1. Keep all headers, their order and their exact text. Keep fixed text such as notices and links.
2. Replace the placeholders and the instruction comments (`<!-- ... -->`) with the answer. When a comment tells to keep it, keep it.
3. When a section does not apply, write "Not applicable", and the reason in a few words. Do not remove the section, unless the template permits it.
4. When the template does not ask for something that the reviewer must know, put it in the section that fits best. Do not add a new header.
5. For checkboxes:
   - Tick a box only when the session or the diff shows that the statement is true.
   - Do not tick a statement that only the user can make: "I have read ...", "I agree ...", "I signed the CLA", "I reviewed ...". List these boxes below the message, so that the user can decide.
   - Where the user must choose one of some options, tick the option that the facts show.
