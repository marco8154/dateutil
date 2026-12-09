"""Cross-reference checks between claims, limitations and report drafts.

Pure text checks (no Hypothesis): every claim in ``docs/claims.md`` has a row
in ``docs/limitations.md`` and vice versa, every evidence path named in the
"Je Claim" table exists, and every ``docs/reports/*.md`` file referenced from
a test exists.
"""

import glob
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CLAIM_ROW = re.compile(r"^\| ([A-Z]-\d+(?:\.\d+)?)\b", re.MULTILINE)
REPORT_REF = re.compile(r"docs/reports/[\w\-.]+\.md")
BACKTICKED = re.compile(r"`([^`]+)`")


def claim_ids(text):
    """Base IDs of all table rows starting with ``| X-n``."""
    return set(CLAIM_ROW.findall(text))


def evidence_paths(text):
    """Paths/globs in backticks in the last column of the "Je Claim" table."""
    section = text.split("## Je Claim", 1)[1] if "## Je Claim" in text else ""
    section = re.split(r"^## ", section, maxsplit=1, flags=re.MULTILINE)[0]
    paths = []
    for line in section.splitlines():
        if not CLAIM_ROW.match(line):
            continue
        last_cell = line.rstrip().rstrip("|").rsplit("|", 1)[-1]
        for item in BACKTICKED.findall(last_cell):
            if "/" in item:
                paths.append(item.split("::", 1)[0])
    return paths


def report_refs(text):
    return set(REPORT_REF.findall(text))


def test_every_claim_has_a_limitations_row():
    claims = claim_ids((ROOT / "docs/claims.md").read_text(encoding="utf-8"))
    limits = claim_ids((ROOT / "docs/limitations.md").read_text(encoding="utf-8"))
    assert claims == limits, (
        f"in claims.md only: {sorted(claims - limits)}; "
        f"in limitations.md only: {sorted(limits - claims)}"
    )


def test_limitations_evidence_paths_exist():
    text = (ROOT / "docs/limitations.md").read_text(encoding="utf-8")
    paths = evidence_paths(text)
    assert paths, "no evidence paths found in docs/limitations.md"
    missing = [p for p in paths if not glob.glob(str(ROOT / p))]
    assert not missing, f"evidence paths without a match: {missing}"


def test_report_references_in_tests_exist():
    own = Path(__file__).resolve()
    missing = []
    for path in sorted((ROOT / "tests").rglob("*.py")):
        if path.resolve() == own:
            continue
        for ref in sorted(report_refs(path.read_text(encoding="utf-8"))):
            if not (ROOT / ref).is_file():
                missing.append(f"{path.relative_to(ROOT)}: {ref}")
    assert not missing, f"missing report files: {missing}"


CLAIMS_SAMPLE = "| P-1 | a |\n| R-10 | b |\n| D-2.1 | c |\n"
LIMITS_SAMPLE = (
    "## Je Claim\n\n| ID | S |\n|---|---|\n"
    "| P-1 | x |\n| R-10 (a) | y |\n| R-10 (b) | z |\n| D-2.1 | w |\n"
    "| P-5 (Doku) | v |\n"
)


def test_claim_ids_base_id_comparison():
    assert claim_ids(CLAIMS_SAMPLE) == {"P-1", "R-10", "D-2.1"}
    assert claim_ids(LIMITS_SAMPLE) == {"P-1", "R-10", "D-2.1", "P-5"}


def test_claim_ids_detects_missing_row():
    without_r10 = "\n".join(
        line for line in LIMITS_SAMPLE.splitlines() if not line.startswith("| R-10")
    )
    assert claim_ids(CLAIMS_SAMPLE) - claim_ids(without_r10) == {"R-10"}


def test_evidence_paths_detects_missing_path():
    text = (
        "## Je Claim\n\n| ID | Beleg |\n|---|---|\n"
        "| P-1 | foo `no a path` | `tests/property/test_docs_consistency.py::x`,"
        " `docs/does-not-exist-*.md` |\n\n## Next\n\n| P-2 | `ignored/x` |\n"
    )
    paths = evidence_paths(text)
    assert paths == [
        "tests/property/test_docs_consistency.py",
        "docs/does-not-exist-*.md",
    ]
    assert [p for p in paths if not glob.glob(str(ROOT / p))] == [
        "docs/does-not-exist-*.md"
    ]


def test_report_refs_detects_missing_file():
    refs = report_refs('"""See docs/reports/no-such-report.md and docs/reports/x.md."""')
    assert refs == {"docs/reports/no-such-report.md", "docs/reports/x.md"}
    assert not (ROOT / "docs/reports/no-such-report.md").is_file()


def test_readme_lists_every_claim():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("## What was shown", 1)[1]
    section = re.split(r"^## ", section, maxsplit=1, flags=re.MULTILINE)[0]
    shown = set(CLAIM_ROW.findall(section))
    limits = claim_ids((ROOT / "docs/limitations.md").read_text(encoding="utf-8"))
    assert shown == limits, (
        f"in README.md only: {sorted(shown - limits)}; "
        f"in limitations.md only: {sorted(limits - shown)}"
    )


def test_readme_avoids_overclaiming():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for word in ("proves", "proven", "verified", "guarantee", "bug-free"):
        assert not re.search(rf"\b{re.escape(word)}\b", readme, re.IGNORECASE), (
            f"overclaiming word found in README.md: {word}"
        )
