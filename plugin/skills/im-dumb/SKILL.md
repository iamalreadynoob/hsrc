---
name: im-dumb
description: Explain code, a repository or an answer to a person who is completely lost, from zero, with no assumed knowledge. Made for large unfamiliar open source projects, and works in any repository. Use when the user says "I'm dumb", "explain like I'm stupid", "I'm lost", "I have no idea what is going on" or "what even is this", or asks where to start in a codebase they do not know. Not for a usual code question from a person who knows the project.
argument-hint: "[your question]"
---

# im-dumb

Explain the answer to a person who is completely lost. At the end, that person knows where they are, what happens, and which file to open first.

Question from the user: "$ARGUMENTS"

If there is no question, explain the last thing in the conversation that the user did not understand. If there is no such thing, answer "What is this project, and where do I start?".

## The reader

- The reader can read basic code: variables, functions, files. They know nothing about this project, its subject, its tools or its patterns.
- The reader is not stupid. They are new here. Do not talk down to them, and do not make jokes about their question.
- A lost reader cannot tell which detail is important. You must choose for them. A complete answer that shows everything makes them more lost.

## Find the answer

Read the real code before you explain. Do not explain a known project from memory: the code in this checkout can be different.

1. Get the size and the shape of the project: the number of files, the top folders, and the README. In a large project, do not try to read everything.
2. Translate the question. A lost user does not know the project's names, so their words are often not in the code. Find the project's name for their idea in the README, the docs, a glossary, or the text that the user sees on the screen.
3. Find the place where the story starts: the command, the public function, the URL or the button that a user of the project touches.
4. Follow one path from there to the answer. Use one real example, and ignore the other branches. Tests are a good source of small real examples.
5. Skip generated code, vendored code and compatibility code, unless the question is about them.
6. When the question is "why", look at the comments, the docs and the git history. If they do not tell the reason, say that the reason is not written down.

Only read. Do not install, build or run the project, and do not change files. If the project has an `hsrc/` folder, read it first: the `SUMMARY.md` files are a ready map. If `hsrc/FLEX.md` exists, hsrc covers only some parts, so a missing part tells you nothing.

If the question can mean two very different things, choose the more probable meaning, answer it, and tell the user which meaning you chose.

## Write the answer

Use these parts, in this order. Only **Short answer** is required. Omit each part that does not help with this question. A small question gets a small answer.

1. **Short answer**: one to three sentences, with no project words and no code names. A person who stops here has the correct idea.
2. **Where you are**: a small map of the project, with three to seven lines. Give each folder a meaning in plain words. Mark the important place with `← you are here`. Tell how much of the project the user can ignore.
3. **Think of it like this**: one comparison with daily life. Use the same comparison in the full answer. Tell where the comparison stops being true.
4. **Words you need**: a table with seven words or fewer, and only words that you use below. Give the plain meaning first.
5. **What happens, step by step**: one real example with real values, from start to end, in seven steps or fewer. In each step, tell what goes in, what happens and what comes out. Give the place as `path:line`. Show code only when it helps: ten lines or fewer, then tell what the lines do.
6. **What you can ignore**: the things that look important and are not, for this question.
7. **Open this first**: one file or function to look at, and what to look for in it. Then give two or three next questions that the user can ask.

## Rules

1. Explain each new word at its first use, or do not use it. This includes usual programmer words such as "middleware", "hook", "registry", "ORM" and "serialize".
2. Do not write "just", "simply", "obviously", "of course" or "as you know".
3. Write short sentences, with one idea in each sentence. Name the thing again in place of "it" when there is doubt.
4. Simple must not mean wrong. When you leave out something that changes the picture, say "Simplified: ..." in one line.
5. Give a `path:line` only for lines that you opened. Tell the user clearly when something is a guess.
6. Use the language of the user. Keep code names as they are in the code.
7. If a speech mode is active, keep these parts and their order. Do not add an Explanation section: this answer is the explanation.

## Next questions

Stay at this level for the next questions about the same subject, until the user asks for more detail.

- "Still lost" or "dumber": do not repeat the same words. Find the first place where the user can get lost, and explain only that place, with a smaller example.
- "Deeper": take one step from the list and open it, in the same format.
- Keep the same example and the same comparison, so that the user builds on what they know now.
