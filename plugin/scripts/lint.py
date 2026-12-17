#!/usr/bin/env python3
"""hsrc linter.

Usage: python3 lint.py [project_root]

Prints one finding per line as `file:line:col CODE message` and exits with 1
when there is at least one error.

Status: the HS1xx tree checks (HS101–HS107) and the checks of NEVER_AGAIN.md (HS108,
HS109) are implemented. The other per-file checks (header levels, tables, keywords,
writing rules, markers) are not written yet; `check_file` returns no findings for the
other files until then. The rules are in ../syntax/.

In the flex state (hsrc/FLEX.md exists), hsrc/ covers only some parts. Then missing
files are correct, docs/ is not checked, and all findings are warnings.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, replace
from pathlib import Path

# hsrc files that are not mirrors of a Python file.
SPECIAL_FILES = {"SUMMARY.md", "KEYWORDS.md", "KNOWN_ISSUES.md", "NEVER_AGAIN.md",
                 "FLEX.md"}
# Files that only the hsrc/ root has.
ROOT_ONLY_FILES = ("KNOWN_ISSUES.md", "NEVER_AGAIN.md")
# Files that every hsrc folder has.
FOLDER_FILES = ("SUMMARY.md", "KEYWORDS.md")
# This file puts the project in the flex state. See ../syntax/flex-state.md.
FLEX = Path("hsrc") / "FLEX.md"


@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    col: int
    code: str
    message: str
    error: bool = True

    def render(self, root: Path) -> str:
        rel = self.path.relative_to(root) if self.path.is_absolute() else self.path
        return f"{rel}:{self.line}:{self.col} {self.code} {self.message}"


def is_flex(root: Path) -> bool:
    """Tell if hsrc/ covers only some parts of the project."""
    return (root / FLEX).is_file()


def code_root(root: Path) -> Path:
    """Return the folder that hsrc/ mirrors: src/, or the project root in flex."""
    return root if is_flex(root) else root / "src"


def mirror_of(root: Path, py_file: Path) -> Path:
    """Return the hsrc mirror path of a Python file."""
    rel = py_file.relative_to(code_root(root))
    return (root / "hsrc" / rel).with_suffix(".md")


def source_of(root: Path, md_file: Path) -> Path:
    """Return the path of the Python file that an hsrc mirror file belongs to."""
    rel = md_file.relative_to(root / "hsrc")
    return (code_root(root) / rel).with_suffix(".py")


HSRC_LOCK = "- LOCK:"
# In docs/ pages a LOCK line is a MyST comment, so the built pages do not show it.
DOCS_LOCK = "% LOCK:"


def lock_lines(md_file: Path, prefix: str = HSRC_LOCK) -> list[str]:
    """Return the LOCK texts directly after the # header of an hsrc or docs file."""
    locks: list[str] = []
    seen_h1 = False
    for line in md_file.read_text(encoding="utf-8").splitlines():
        if not seen_h1:
            seen_h1 = line.startswith("# ")
            continue
        if not line.strip():
            continue
        if not line.startswith(prefix):
            break
        locks.append(line[len(prefix):].strip())
    return locks


def check_tree(root: Path) -> list[Finding]:
    """HS1xx: the hsrc tree mirrors the src tree."""
    if is_flex(root):
        return check_flex_tree(root)
    src, hsrc = root / "src", root / "hsrc"
    findings: list[Finding] = []

    if src.is_dir():
        for py_file in sorted(src.rglob("*.py")):
            mirror = mirror_of(root, py_file)
            if not mirror.exists():
                findings.append(Finding(py_file, 1, 1, "HS101",
                                        f"no mirror file: {mirror.relative_to(root)}"))

    for md_file in sorted(hsrc.rglob("*.md")):
        if md_file.name in SPECIAL_FILES:
            if md_file.name in ROOT_ONLY_FILES and md_file.parent != hsrc:
                findings.append(Finding(md_file, 1, 1, "HS104",
                                        f"{md_file.name} belongs in the hsrc/ root only"))
            continue
        if not source_of(root, md_file).exists():
            findings.append(Finding(md_file, 1, 1, "HS102",
                                    "mirror file has no Python file in src/"))

    for folder in [hsrc, *sorted(p for p in hsrc.rglob("*") if p.is_dir())]:
        for name in FOLDER_FILES:
            if not (folder / name).exists():
                findings.append(Finding(folder / name, 1, 1, "HS103",
                                        f"folder has no {name}"))

    for name in ROOT_ONLY_FILES:
        if not (hsrc / name).exists():
            findings.append(Finding(hsrc / name, 1, 1, "HS103",
                                    f"hsrc/ root has no {name}"))

    import keywords_table  # late import: keywords_table imports this module
    if (hsrc / "KEYWORDS.md").exists() and not keywords_table.is_current(root):
        findings.append(Finding(hsrc / "KEYWORDS.md", 1, 1, "HS105",
                                "pseudo keyword tables are missing or out of date "
                                "(run scripts/keywords_table.py)"))

    findings.extend(check_docs(root))
    return findings


def check_flex_tree(root: Path) -> list[Finding]:
    """HS102, HS104 as warnings. In the flex state, a missing file is correct."""
    hsrc = root / "hsrc"
    findings: list[Finding] = []
    for md_file in sorted(hsrc.rglob("*.md")):
        if md_file.name in ROOT_ONLY_FILES:
            if md_file.parent != hsrc:
                findings.append(Finding(md_file, 1, 1, "HS104",
                                        f"{md_file.name} belongs in the hsrc/ root only",
                                        error=False))
        elif md_file.name not in SPECIAL_FILES and not source_of(root, md_file).exists():
            source = source_of(root, md_file).relative_to(root)
            findings.append(Finding(md_file, 1, 1, "HS102",
                                    f"{source} does not exist (moved, removed or "
                                    "not written yet)", error=False))
    return findings


def check_docs(root: Path) -> list[Finding]:
    """HS106–HS107: docs/ has its required files and an up-to-date API tree."""
    import docs_scaffold  # late import, as keywords_table
    findings: list[Finding] = []
    for rel, made_by_script in docs_scaffold.missing_required(root):
        fix = ("run scripts/docs_scaffold.py" if made_by_script
               else "write it from the hsrc SUMMARY.md files, /hsrc:sync")
        findings.append(Finding(root / rel, 1, 1, "HS106",
                                f"docs/ has no {rel.removeprefix('docs/')} ({fix})"))
    if not docs_scaffold.api_is_current(root):
        findings.append(Finding(root / "docs" / "reference" / "api" / "index.md", 1, 1,
                                "HS107", "API reference pages are missing or out of "
                                "date (run scripts/docs_scaffold.py)"))
    return findings


def check_file(root: Path, md_file: Path) -> list[Finding]:
    """Per-file checks. Only NEVER_AGAIN.md has checks now (HS108, HS109)."""
    if md_file == root / "hsrc" / "NEVER_AGAIN.md":
        import never_again  # late import, as keywords_table
        findings = never_again.check(root)
        if is_flex(root):
            findings = [replace(f, error=False) for f in findings]
        return findings
    return []


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else ".").resolve()
    if not (root / "hsrc").is_dir():
        print(f"{root} has no hsrc/ folder", file=sys.stderr)
        return 1
    findings = check_tree(root)
    for md_file in sorted((root / "hsrc").rglob("*.md")):
        findings.extend(check_file(root, md_file))
    for finding in findings:
        print(finding.render(root))
    return 1 if any(f.error for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
