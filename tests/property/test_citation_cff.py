"""Line-rule checks for ``CITATION.cff`` (standard library only, no PyYAML).

The fork is citable and Zenodo reads release metadata from ``CITATION.cff``.
These checks pin the file to the agreed shape: Citation File Format 1.2.0, the
agreed top-level keys, no DOI / version / date-released (the lead adds those
after the release) and no person names or AI tools as authors until individual
contributors opt in.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CFF = ROOT / "CITATION.cff"

TOP_LEVEL_KEYS = [
    "message",
    "title",
    "authors",
    "type",
    "license",
    "repository-code",
    "references",
]

FORBIDDEN_TOP_LEVEL = ["doi", "version", "date-released"]


def read_lines():
    return CFF.read_text(encoding="utf-8").splitlines()


def top_level_key(line):
    """Key name for a column-0 ``key:`` line, else ``None``."""
    if not line or line[0] in " \t#-":
        return None
    if ":" not in line:
        return None
    return line.split(":", 1)[0]


def test_first_nonempty_line_is_cff_version():
    for line in read_lines():
        if line.strip():
            assert line == "cff-version: 1.2.0", f"first line was {line!r}"
            return
    raise AssertionError("CITATION.cff has no non-empty line")


def test_required_top_level_keys_present():
    keys = {top_level_key(line) for line in read_lines()}
    missing = [key for key in TOP_LEVEL_KEYS if key not in keys]
    assert not missing, f"missing top-level keys: {missing}"


def test_no_forbidden_top_level_keys():
    keys = {top_level_key(line) for line in read_lines()}
    found = [key for key in FORBIDDEN_TOP_LEVEL if key in keys]
    assert not found, f"forbidden top-level keys present: {found}"


def test_no_person_name_fields():
    offenders = [
        line
        for line in read_lines()
        if "given-names" in line or "family-names" in line
    ]
    assert not offenders, f"person name fields present: {offenders}"


def test_no_tab_characters():
    offenders = [i + 1 for i, line in enumerate(read_lines()) if "\t" in line]
    assert not offenders, f"tab characters on lines: {offenders}"
