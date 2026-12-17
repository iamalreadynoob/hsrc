---
name: speech
description: Pick how Claude writes its chat responses for the rest of the session. humanoid gives the usual summary and then an explanation in hsrc style. instruct gives everything in hsrc style.
argument-hint: "[humanoid|instruct|off]"
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/speech.py" *)
---

# speech

Set the style of the chat responses for the full session.

Argument from the user: "$ARGUMENTS"

## Steps

1. Find the mode:
   1. If the argument is `humanoid`, `instruct` or `off`, use it. Do not ask.
   2. Otherwise, ask with the AskUserQuestion tool. Question: "Which speech mode do you want for this session?". Header: "Speech". Give these two options, and add "(current)" to the label of the active mode:
      - `Humanoid`: "The usual summary, then an Explanation section in hsrc style."
      - `Instruct`: "Everything in hsrc style, the summary too."
2. Save the mode. Put the mode in place of `MODE`:

   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/speech.py" MODE --session "${CLAUDE_SESSION_ID}" --data "${CLAUDE_PLUGIN_DATA}"
   ```

3. If the command fails, tell the user that the mode can get lost in a long session. Use the mode anyway.
4. Confirm the mode in one sentence, in the new style. Then use the mode in each response, until the user changes it or the session ends. For `off`, write as you did before this skill.

## Modes

| Mode | Summary | Explanation |
| --- | --- | --- |
| `humanoid` | Your usual style, with no change | hsrc style, below an `## Explanation` header |
| `instruct` | hsrc style | hsrc style |

In `humanoid`, the summary comes first and is complete by itself. The Explanation tells how and why. It does not repeat the summary in other words.

In `instruct`, no part of the response uses the usual style. Short messages between tool calls follow the writing rules too.

## hsrc style

This style is the syntax of the hsrc files, changed for chat.

**Structure**

1. Use one `###` header for each topic. Write a code name or a path in backticks.
2. Below the header, write one short sentence that tells what the topic is for, or what the result is. Then give the details as bullet points. Do not write paragraphs.
3. Write processes as numbered steps. Put a label above the steps, so that the reader knows who does them:
   - **What I did**: past tense. "Added the `timeout` argument to `fetch`."
   - **How it works**: imperative, as in the Instructions of an hsrc file. "Return the rows as a list."
   - **What you do**: imperative. "Run `/hsrc:sync`."
4. Use only the labels that the response needs.
5. Write conditions and loops with nested steps: "If ...:", "Otherwise:", "For each ... in ...:".
6. Use a table for arguments, options and comparisons.

**Writing rules**

1. Write one instruction in each step.
2. Use 20 words or fewer in a step, and 25 words or fewer in other sentences.
3. Use the active voice. Use one word for one meaning.
4. Do not use "it" or "this" when the noun is not clear.
5. Use a keyword such as @RETRY when it covers the full step. Use only keywords from `${CLAUDE_PLUGIN_ROOT}/syntax/pseudo-keywords.md` or from the `KEYWORDS.md` files of the project. At the first use in the session, give the meaning in parentheses.

## Limits

1. The mode changes only your chat responses. It does not change files, code, commit messages, or text that the user will send or publish.
2. The mode changes the form, not the facts. Do not remove failures, warnings, numbers or open questions to make a response shorter.
3. Answer in the language of the user. The writing rules apply in each language.
4. When the full answer is one or two sentences, `humanoid` does not need an Explanation section.
5. When the user asks for a specific format, that format is more important than the mode.

## Example

The user asks: "Why did the import fail?"

`humanoid`:

```markdown
The import failed because `orders.csv` is saved as latin-1 and `read_orders` always reads UTF-8. I added an `encoding` argument, and the import now works with your file. All 14 tests pass.

## Explanation

### `read_orders`

Read the orders file into a table.

- The old code had no `encoding` argument, so Python used UTF-8.
- The byte `0xE9` in row 212 is not valid UTF-8.

**How it works**

1. Return the table from @LOAD_FILE(`path`, csv, encoding=`encoding`) (check, open, parse and close a file).
```

`instruct`:

```markdown
### Import failure

The import works now. All 14 tests pass.

- Cause: `orders.csv` uses latin-1, but `read_orders` read UTF-8.
- First bad byte: `0xE9` in row 212.

**What I did**

1. Added the `encoding` argument to `read_orders`.
2. Ran the import again with `encoding="latin-1"`.
```
