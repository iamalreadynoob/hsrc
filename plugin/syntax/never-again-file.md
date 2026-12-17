# NEVER_AGAIN.md syntax

`hsrc/NEVER_AGAIN.md` lists the past mistakes and the known dangers of the project. Each entry gives one rule that is dangerous not to follow. The skill `never-again` adds and changes the entries. The hooks show them before the same work.

## Template

```markdown
# Never again

## NA-001 · Do not retry a payment request without an idempotency key

- Applies to: `src/payments/**`, `src/jobs/billing.py`
- Danger: The customer pays two times. A refund does not remove the bank fee.
- Do: Send the same `idempotency_key` with each retry of one payment.
- Origin: Mistake, 2026-11-14. @RETRY wrapped `charge`, and 212 customers paid two times.
- Check: `tests/test_payments.py::test_retry_uses_same_key`

## NA-002 · Do not run a migration before a backup

- LOCK: Do not change `Do`. The operations team approved these steps.
- LOCK: Do not remove `$ alembic upgrade*` from `Applies to`.
- Applies to: `$ alembic upgrade*`, `migrations/**`
- Danger: The old `orders` columns are lost, and no copy exists.
- Do: Run `scripts/backup.sh`, and make sure that it succeeds. Then run the migration.
- Origin: Known danger, 2026-12-17. The migrations have no downgrade step.
- Check: None. A person must confirm the backup.
```

## Rules

**File**

1. There is one `NEVER_AGAIN.md`, in the `hsrc/` root only. It is not a mirror file, and `SUMMARY.md` does not list it.
2. Header levels: `#` for `Never again`, `##` for one entry.
3. A file with no entries holds only the `# Never again` header.
4. Add an entry only when the result of a mistake is dangerous. A long file hides the important entries. Thus there are no severity levels.

**Entries**

5. The `##` header gives the ID and the rule: `NA-001 · Rule`. The rule starts with "Do not" or "Always". A reader who reads only the headers sees all the rules.
6. An ID is permanent. Use the next free number for a new entry. Do not use the ID of a removed entry again. Code comments and hsrc steps can refer to the ID.
7. One entry for one rule. When the same mistake occurs again, add the new date to `Origin`.
8. An entry stays in the file after the code is fixed.

**Bullets**

9. Each entry has these bullets, in this order:
   - `LOCK`: optional. See [LOCK lines in an entry](#lock-lines-in-an-entry).
   - `Applies to`: where the rule applies. See [Applies to](#applies-to).
   - `Danger`: what occurs when a person or an agent does not follow the rule.
   - `Do`: the safe procedure. This bullet is required, because a rule with no safe procedure causes unsafe workarounds.
   - `Origin`: `Mistake` when the problem occurred, or `Known danger` when it did not occur yet. Then the date as `YYYY-MM-DD`, and the cause. For more than one date: `Mistake, 2026-11-14 and 2027-01-03. Cause`.
   - `Check`: the test that finds the problem. When there is no test, write `None.` and the reason.
10. Write each bullet as `- Name: text`. The script reads the names, so do not change them.

## LOCK lines in an entry

In this file, a LOCK line belongs to one entry. It does not go after the `#` header.

1. LOCK lines are optional for each entry. Put them directly after the `##` header, before `Applies to`.
2. A LOCK line protects only its own entry. Its text tells which bullet must not change, and why.
3. To protect the full entry, write `- LOCK: Do not change this entry.`, and then the reason.
4. An entry can have more than one LOCK line. Put them one after the other.
5. All other rules in [LOCK lines](README.md#lock-lines) apply. Only a person writes, changes or removes a LOCK line.

## Applies to

Write one or more patterns in backticks, with a comma between them.

| Pattern | Applies to | Example |
| --- | --- | --- |
| A path from the project root | An edit of a file that matches. `*` and `**` are permitted. | `src/payments/**` |
| `$` and a command | A shell command that contains the words of the pattern. `*` is permitted. | `$ alembic upgrade*` |
| `all` | All work in the project. Use it only when no other pattern is possible. | `all` |

When a pattern matches:

- For a path, Claude sees the entry when it reads the file, and again when it edits the file.
- For a command, the user must confirm the command before it runs. The prompt shows the entry.
- For `all`, Claude sees the entry at the start of the session.

A command pattern matches at any place in the command: `$ alembic upgrade*` also matches `cd db && poetry run alembic upgrade head`. A match that is not necessary costs one confirmation.

The hooks have limits. They do not see these cases, so use a test in `Check` when one is possible:

- A shell command that edits a file, such as `sed -i`, does not match a path pattern.
- A command with options between the words does not match: `git -C app push` does not match `$ git push*`. Write `$ git*push*` for this.
- A script that runs the command does not match. Add the script as a second pattern.

## Linter findings

| Code | Meaning | Stops a commit |
| --- | --- | --- |
| `HS108` | The format of an entry is wrong, so a hook can miss it. | Yes |
| `HS109` | No file matches a path in `Applies to`, or the test file in `Check` does not exist. | No |

## Who changes the file

| Change | Entry or part with no LOCK line | Locked part |
| --- | --- | --- |
| Add an entry | An agent writes a draft. The user approves it. | - |
| Change an entry | An agent proposes the change. The user approves it. | Only a person. An agent reports that the part is stale. |
| Remove an entry | Only a person | Only a person |
