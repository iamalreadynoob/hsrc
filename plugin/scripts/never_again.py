#!/usr/bin/env python3
"""Read hsrc/NEVER_AGAIN.md: the entries, what they apply to, and their format.

Usage: python3 never_again.py [project_root] [--next-id]

Without an option, the script prints the format findings (HS108) and the stale
paths (HS109), and exits with 1 when there is an error.

--next-id   Print the ID for a new entry. The script also reads the git history
            of the file, because the ID of a removed entry is not used again.

hook.py uses this module to show the entries that apply to a file, a shell
command or a session. The format is in ../syntax/never-again-file.md.
"""

from __future__ import annotations

import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint  # noqa: E402

FILE = Path("hsrc") / "NEVER_AGAIN.md"
BULLETS = ["Applies to", "Danger", "Do", "Origin", "Check"]
ENTRY_HEADER = re.compile(r"^## (NA-\d{3,}) · (\S.*)$")
BULLET = re.compile(r"^- ([A-Z][A-Za-z ]*):\s*(.*)$")
DATE = r"\d{4}-\d{2}-\d{2}"
ORIGIN = re.compile(rf"^(Mistake|Known danger), {DATE}((, | and ){DATE})*\. \S")
CODE_SPAN = re.compile(r"`([^`]+)`")


@dataclass
class Entry:
    line: int
    header: str
    id: str = ""
    rule: str = ""
    bullets: list[tuple[int, str, str]] = field(default_factory=list)

    def get(self, name: str) -> str:
        return next((text for _, key, text in self.bullets if key == name), "")

    @property
    def locks(self) -> list[str]:
        return [text for _, key, text in self.bullets if key == "LOCK"]

    @property
    def patterns(self) -> list[str]:
        return [span.strip() for span in CODE_SPAN.findall(self.get("Applies to"))]

    @property
    def paths(self) -> list[str]:
        return [p for p in self.patterns if p != "all" and not p.startswith("$")]

    @property
    def commands(self) -> list[str]:
        return [p[1:].strip() for p in self.patterns if p.startswith("$")]

    def render(self) -> str:
        return (f"{self.id} · {self.rule}\n"
                f"  Danger: {self.get('Danger')}\n"
                f"  Do: {self.get('Do')}")


def parse(text: str) -> list[Entry]:
    """Return the entries. A line that does not start a bullet continues the last one."""
    entries: list[Entry] = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            match = ENTRY_HEADER.match(line)
            entry = Entry(number, line[3:].strip())
            if match:
                entry.id, entry.rule = match[1], match[2].strip()
            entries.append(entry)
        elif entries and (match := BULLET.match(line)):
            entries[-1].bullets.append((number, match[1], match[2].strip()))
        elif entries and entries[-1].bullets and line.strip():
            at, key, old = entries[-1].bullets[-1]
            entries[-1].bullets[-1] = (at, key, f"{old} {line.strip()}".strip())
    return entries


def load(root: Path) -> list[Entry]:
    path = root / FILE
    return parse(path.read_text(encoding="utf-8")) if path.is_file() else []


def find_root(start: Path) -> Path | None:
    """Return the nearest folder at or above start that has a NEVER_AGAIN.md."""
    for folder in (start, *start.parents):
        if (folder / FILE).is_file():
            return folder
    return None


def path_matches(pattern: str, rel: str) -> bool:
    """`*` stays in one folder. `**` also matches subfolders."""
    regex = ""
    for part in re.split(r"(\*\*/|\*\*|\*)", pattern):
        regex += {"**/": "(?:.*/)?", "**": ".*", "*": "[^/]*"}.get(part, re.escape(part))
    return re.fullmatch(regex, rel) is not None


def command_matches(pattern: str, command: str) -> bool:
    """The pattern matches full words at any place in the command.

    Thus `alembic upgrade*` also matches `cd db && poetry run alembic upgrade head`.
    A match that is not necessary costs one confirmation. A missed match can
    cost data.
    """
    command = " ".join(command.replace("\\\n", " ").split())
    words = " ".join(pattern.split())
    regex = ".*".join(re.escape(part) for part in words.split("*"))
    return re.search(rf"(?<![\w.-]){regex}(?![\w-])" if not words.endswith("*")
                     else rf"(?<![\w.-]){regex}", command) is not None


def for_path(root: Path, rel: Path) -> list[Entry]:
    return [e for e in load(root)
            if any(path_matches(p, rel.as_posix()) for p in e.paths)]


def for_command(root: Path, command: str) -> list[Entry]:
    return [e for e in load(root)
            if any(command_matches(p, command) for p in e.commands)]


def for_session(root: Path) -> list[Entry]:
    return [e for e in load(root) if "all" in e.patterns]


def check(root: Path) -> list[lint.Finding]:
    """HS108: wrong format, so a hook can miss the entry. HS109: stale path."""
    path = root / FILE
    text = path.read_text(encoding="utf-8")
    findings: list[lint.Finding] = []

    def bad(line: int, message: str) -> None:
        findings.append(lint.Finding(path, line, 1, "HS108", message))

    def stale(line: int, message: str) -> None:
        findings.append(lint.Finding(path, line, 1, "HS109", message, error=False))

    lines = text.splitlines()
    if not lines or lines[0].strip() != "# Never again":
        bad(1, "the first line must be `# Never again`")
    if lint.lock_lines(path):
        bad(1, "a LOCK line belongs in an entry, not after the # header")

    seen: set[str] = set()
    for entry in parse(text):
        name = entry.id or entry.header
        if not entry.id:
            bad(entry.line, "the entry header must be `## NA-001 · Rule`")
        elif entry.id in seen:
            bad(entry.line, f"{entry.id} is used two times")
        elif not entry.rule.startswith(("Do not ", "Always ")):
            bad(entry.line, f"{name}: the rule must start with `Do not` or `Always`")
        seen.add(entry.id)

        keys = [key for _, key, _ in entry.bullets]
        if keys != ["LOCK"] * keys.count("LOCK") + BULLETS:
            bad(entry.line, f"{name}: the bullets must be LOCK (optional), "
                            f"{', '.join(BULLETS)}, in this order")
        for number, key, value in entry.bullets:
            if not value:
                bad(number, f"{name}: `{key}` is empty")
            elif key == "Applies to":
                if CODE_SPAN.sub("", value).strip(" ,") or not entry.patterns:
                    bad(number, f"{name}: `Applies to` holds only patterns in "
                                "backticks, with a comma between them")
                if "" in entry.commands:
                    bad(number, f"{name}: a `$` pattern has no command")
                for pattern in entry.paths:
                    if pattern.startswith(("/", "./", "../", "~")) or pattern.endswith("/"):
                        bad(number, f"{name}: `{pattern}` must be a path from the project "
                                    "root. For a folder, write `folder/**`")
                    elif next(root.glob(pattern), None) is None:
                        stale(number, f"{name}: no file matches `{pattern}`")
            elif key == "Origin" and not ORIGIN.match(value):
                bad(number, f"{name}: `Origin` must be `Mistake, YYYY-MM-DD. Cause` "
                            "or `Known danger, YYYY-MM-DD. Cause`")
            elif key == "Check":
                tests = CODE_SPAN.findall(value)
                if not tests and not re.match(r"None\. \S", value):
                    bad(number, f"{name}: `Check` must give a test in backticks, "
                                "or `None.` and the reason")
                elif value.startswith("`") and not (root / tests[0].split("::")[0]).exists():
                    stale(number, f"{name}: the test file of `{tests[0]}` does not exist")
    return findings


def next_id(root: Path) -> str:
    path = root / FILE
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    try:
        text += subprocess.run(
            ["git", "-C", str(root), "log", "-p", "--all", "--format=", "--", str(FILE)],
            capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    except FileNotFoundError:
        pass  # no git: only the file is known
    used = [int(n) for n in re.findall(r"^[+-]?## NA-(\d{3,}) ", text, re.MULTILINE)]
    return f"NA-{max(used, default=0) + 1:03d}"


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    root = Path(args[0] if args else ".").resolve()
    if "--next-id" in argv:
        print(next_id(root))
        return 0
    if not (root / FILE).is_file():
        print(f"{root} has no {FILE}", file=sys.stderr)
        return 1
    findings = check(root)
    for finding in findings:
        print(finding.render(root))
    return 1 if any(f.error for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
