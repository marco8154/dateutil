# SPDX-License-Identifier: Apache-2.0 AND BSD-3-Clause
"""Derive CRediT roles from a git log (standard library only)."""

from __future__ import annotations

import argparse
import fnmatch
import re
import sys
from pathlib import Path
from typing import NamedTuple

TRAILER = re.compile(r"^[A-Za-z-]+: ")


class Commit(NamedTuple):
    author: str
    trailers: list[str]
    paths: list[str]


_ROLE_RULES: tuple[tuple[str, frozenset[str]], ...] = (
    ("tests/property/rrule_reference.py", frozenset({"Methodology", "Software"})),
    ("tests/property/strategies_*.py", frozenset({"Methodology", "Software"})),
    ("tests/**", frozenset({"Software", "Validation"})),
    ("docs/runs/**", frozenset({"Investigation"})),
    ("docs/reviews/**", frozenset({"Validation"})),
    ("docs/reports/**", frozenset({"Writing – original draft"})),
    ("docs/sources/**", frozenset({"Resources"})),
    ("docs/claims.md", frozenset({"Project administration"})),
    ("docs/plan.md", frozenset({"Project administration"})),
    ("docs/status.md", frozenset({"Project administration"})),
    ("docs/project-brief.md", frozenset({"Project administration"})),
    ("docs/decisions/**", frozenset({"Project administration"})),
    ("docs/limitations.md", frozenset({"Writing – review & editing"})),
    ("docs/out-of-scope.md", frozenset({"Writing – review & editing"})),
    ("README.md", frozenset({"Writing – review & editing"})),
    ("CITATION.cff", frozenset({"Writing – review & editing"})),
)


def parse_log(text: str) -> list[Commit]:
    commits: list[Commit] = []
    current: Commit | None = None
    in_paths = False
    for line in text.splitlines():
        if line.startswith("@@"):
            current = Commit(author=line[2:], trailers=[], paths=[])
            commits.append(current)
            in_paths = False
        elif line == "":
            continue
        elif current is None:
            continue
        elif not in_paths and TRAILER.match(line):
            current.trailers.append(line)
        else:
            in_paths = True
            current.paths.append(line)
    return commits


def roles_for_path(path: str) -> set[str]:
    for pattern, roles in _ROLE_RULES:
        if fnmatch.fnmatch(path, pattern):
            return set(roles)
    return set()


def _by_author(commits):
    result: dict[str, list[Commit]] = {}
    for commit in commits:
        result.setdefault(commit.author, []).append(commit)
    return result


def _roles(by_author, author):
    roles: set[str] = set()
    for commit in by_author.get(author, ()):
        for path in commit.paths:
            roles |= roles_for_path(path)
    return roles


def credit_table(commits, consent: dict[str, str]) -> str:
    by_author = _by_author(commits)

    rows = [
        (
            display,
            sorted(_roles(by_author, gitname)),
            len(by_author.get(gitname, ())),
        )
        for gitname, display in consent.items()
    ]
    rows.sort(key=lambda row: row[0])

    lines = ["| Contributor | CRediT roles | Commits |"]
    for display, roles, count in rows:
        lines.append(f"| {display} | {', '.join(roles)} | {count} |")

    further = [author for author in by_author if author not in consent]
    if further:
        roles: set[str] = set()
        total = 0
        for author in further:
            total += len(by_author[author])
            roles |= _roles(by_author, author)
        lines.append(
            f"| {len(further)} further contributors (named with their consent only) "
            f"| {', '.join(sorted(roles))} | {total} |"
        )

    return "\n".join(lines)


def tool_note(commits) -> str:
    tools: set[str] = set()
    for commit in commits:
        for trailer in commit.trailers:
            if trailer.startswith("Assisted-by: "):
                tools.add(trailer[len("Assisted-by: "):])
    return "AI tools named in Assisted-by trailers: " + ", ".join(sorted(tools)) + "."


def _read_consent(path: str) -> dict[str, str]:
    consent: dict[str, str] = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        gitname, display = line.split("=", 1)
        consent[gitname.strip()] = display.strip()
    return consent


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="CRediT roles from a git log")
    parser.add_argument(
        "--consent", required=True, help="Einverständnisdatei: gitname = Anzeigename"
    )
    args = parser.parse_args(argv)
    commits = parse_log(sys.stdin.read())
    print(credit_table(commits, _read_consent(args.consent)))
    print(tool_note(commits))


if __name__ == "__main__":
    main()
