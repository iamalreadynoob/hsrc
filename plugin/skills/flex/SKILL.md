---
name: flex
description: Start hsrc in the flex state, where hsrc/ covers only the parts that the user names or that a task needs, with no full mirror. Also adds more parts later. Use for open source projects of other people, or when a full hsrc structure is not possible or not wanted.
argument-hint: "[file, class, function or topic]"
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" *), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/flex.py" *), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# flex

Use hsrc in a project without the full structure. This skill is the opposite of `init`: it makes nothing that nobody asked for.

Parts from the user: "$ARGUMENTS"

## Read first

- To read a file of the plugin, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/read.py" syntax/flex-state.md`. The path starts at the plugin folder. Read one file in each command.
- `../../syntax/flex-state.md`. These paths are relative to the folder of this skill.
- Only when you write a mirror file: `../../syntax/README.md`, `../../syntax/source-file.md`, `../../syntax/instructions.md` and `../../syntax/pseudo-keywords.md`.

## Rules

1. Cover only the parts that the user names. Do not add the neighbor functions, the parent class or the helper functions because they are near.
2. Do not push the user to cover more. Do not list parts that are not covered, and do not propose `init`.
3. Change nothing outside `hsrc/`. `flex.py` changes `.git/info/exclude`, which is a local file.
4. Do not change locked parts.

## Steps

1. If `hsrc/FLEX.md` does not exist, run:

   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/flex.py" PROJECT_ROOT
   ```

   Put the path of the project in place of `PROJECT_ROOT`. If the user wants to commit `hsrc/`, add `--keep-in-git`. If the script tells that a full `hsrc/` exists, tell the user and stop.
2. If the user named no parts, tell in one or two sentences that the flex state is ready, and that `/hsrc:flex <part>` covers a part. Then stop.
3. Find the named parts in the code:
   - A file: cover the full file. If the file is large, and the user did not tell which part they need, ask which part.
   - A class, a method or a function: cover only that member.
   - A topic, such as "how login works": find the few members that do the main work. Show the list to the user, and ask before you write.
4. For each part, write its sections in the mirror file. Use the path rule in `flex-state.md`. If the mirror file exists, add only the new sections, in source order.
5. Write the Instructions from the code that you read, not from memory.
6. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" PROJECT_ROOT`. Fix the findings in the files that you wrote.
7. Tell the user which parts hsrc covers now, with the paths of the files. Tell about behavior in the code that looks wrong, when you found some. Then stop.
