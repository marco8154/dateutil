from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import pytest

from tools.credit_roles import (
    Commit,
    credit_table,
    parse_log,
    roles_for_path,
    tool_note,
)

FIXTURE = Path(__file__).resolve().parent / "data" / "credit_log_sample.txt"


def test_roles_for_path_every_rule():
    assert roles_for_path("tests/property/rrule_reference.py") == {
        "Methodology",
        "Software",
    }
    assert roles_for_path("tests/property/strategies_tz.py") == {
        "Methodology",
        "Software",
    }
    assert roles_for_path("tests/property/strategies_rrule.py") == {
        "Methodology",
        "Software",
    }
    assert roles_for_path("tests/test_credit_demo.py") == {"Software", "Validation"}
    assert roles_for_path("tests/property/sub/x.py") == {"Software", "Validation"}
    assert roles_for_path("docs/runs/2026-11.md") == {"Investigation"}
    assert roles_for_path("docs/reviews/demo.md") == {"Validation"}
    assert roles_for_path("docs/sources/demo.md") == {"Resources"}
    assert roles_for_path("docs/claims.md") == {"Project administration"}
    assert roles_for_path("docs/plan.md") == {"Project administration"}
    assert roles_for_path("docs/status.md") == {"Project administration"}
    assert roles_for_path("docs/project-brief.md") == {"Project administration"}
    assert roles_for_path("docs/decisions/0002-demo.md") == {
        "Project administration"
    }
    assert roles_for_path("docs/limitations.md") == {"Writing – review & editing"}
    assert roles_for_path("docs/out-of-scope.md") == {"Writing – review & editing"}
    assert roles_for_path("README.md") == {"Writing – review & editing"}
    assert roles_for_path("CITATION.cff") == {"Writing – review & editing"}
    assert roles_for_path("src/dateutil/rrule.py") == set()
    assert roles_for_path("pyproject.toml") == set()


def test_roles_first_rule_wins():
    assert roles_for_path("tests/property/strategies_tz.py") == {"Methodology", "Software"}


def test_parse_log_fixture():
    commits = parse_log(FIXTURE.read_text(encoding="utf-8"))
    assert len(commits) == 11
    authors = [commit.author for commit in commits]
    assert authors.count("alice") == 4
    assert authors.count("bob") == 3
    assert authors.count("carol") == 2
    assert authors.count("dave") == 2

    first = commits[0]
    assert first == Commit(
        author="alice",
        trailers=["Task: demo#1", "Assisted-by: Tool:model-x"],
        paths=["tests/property/rrule_reference.py"],
    )


def test_parse_log_trailer_only_before_first_path():
    text = "@@alice\nTask: demo#1\nREADME.md\nAssisted-by: Tool:model-x\n"
    commits = parse_log(text)
    assert len(commits) == 1
    assert commits[0].trailers == ["Task: demo#1"]
    assert commits[0].paths == ["README.md", "Assisted-by: Tool:model-x"]


def _commits():
    return parse_log(FIXTURE.read_text(encoding="utf-8"))


def test_credit_table_with_consent():
    out = credit_table(_commits(), {"alice": "Alice Example", "carol": "Carol Example"})
    lines = out.splitlines()
    assert len(lines) == 4
    assert lines[0] == "| Contributor | CRediT roles | Commits |"
    assert (
        lines[1]
        == "| Alice Example | Methodology, Software, Writing – original draft, "
        "Writing – review & editing | 4 |"
    )
    assert lines[2] == "| Carol Example | Investigation, Project administration | 2 |"
    assert (
        lines[3]
        == "| 2 further contributors (named with their consent only) | "
        "Project administration, Resources, Software, Validation, "
        "Writing – review & editing | 5 |"
    )


def test_credit_table_without_consent_hides_all_names():
    out = credit_table(_commits(), {})
    lines = out.splitlines()
    assert len(lines) == 2
    assert lines[0] == "| Contributor | CRediT roles | Commits |"
    assert lines[1].startswith("| 4 further contributors (named with their consent only) |")
    assert "| 11 |" in lines[1]
    for name in ("alice", "bob", "carol", "dave"):
        assert name not in out


def test_credit_table_rows_sorted_by_display_name():
    out = credit_table(_commits(), {"bob": "Bobby", "alice": "Alice Example"})
    lines = out.splitlines()[1:]
    assert lines[0].startswith("| Alice Example")
    assert lines[1].startswith("| Bobby")
    assert lines[2].startswith("| 2 further contributors")


def test_tool_note_no_duplicates():
    note = tool_note(_commits())
    assert note == "AI tools named in Assisted-by trailers: OtherTool:model-2, Tool:model-x."
    assert note.count("Tool:model-x") == 1
    assert note.count("OtherTool:model-2") == 1


def test_tool_note_empty():
    assert tool_note([]) == "AI tools named in Assisted-by trailers: ."
