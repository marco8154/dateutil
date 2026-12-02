"""Check the zone-aware reference ``expand_tz`` against the RFC 5545 examples.

Same examples and rule parser as ``test_rrule_reference_rfc.py``, but with the
zone of the examples (``America/New_York``) on ``dtstart`` and ``UNTIL`` as an
instant (RFC 5545 3.3.10, l. 2255-2265), so the DST switch at the end of
October is part of what the reference must get right before it serves as an
oracle (claim R-10 a).
"""

from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

import pytest

from rrule_reference import expand_tz
from test_rrule_reference_rfc import _load, parse_rule, _in_scope

ENTRIES = _load()
CASES = [pytest.param(e, id=e["id"]) for e in ENTRIES]
RUNNING = [e for e in ENTRIES if _in_scope(e) and e["expected"]]
SKIPPED = [e for e in ENTRIES if not _in_scope(e) or not e["expected"]]


def _tz_kwargs(entry):
    """Keyword arguments for ``expand_tz`` with the example's zone.

    ``parse_rule`` returns ``UNTIL`` as a naive wall time; ``expand_tz`` takes
    the instant instead. A rule with neither ``COUNT`` nor ``UNTIL`` is cut off
    at the last occurrence the RFC lists.
    """
    zone = ZoneInfo(entry["tzid"])
    kwargs = parse_rule(entry["rrule"], entry["tzid"])
    parts = {item.split("=", 1)[0]: item.split("=", 1)[1]
             for item in entry["rrule"].split(";")}
    if "until" in kwargs:
        if parts["UNTIL"].endswith("Z"):
            kwargs["until"] = datetime.strptime(
                parts["UNTIL"], "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
        else:
            kwargs["until"] = kwargs["until"].replace(tzinfo=zone)
    elif "count" not in kwargs:
        kwargs["until"] = datetime.fromisoformat(
            entry["expected"][-1]).replace(tzinfo=zone)
    return zone, kwargs


@pytest.mark.parametrize("entry", CASES)
def test_reference_tz_matches_rfc_example(entry):
    if not _in_scope(entry) or not entry["expected"]:
        pytest.skip("outside the reference scope")

    expected = [datetime.fromisoformat(v) for v in entry["expected"]]
    zone, kwargs = _tz_kwargs(entry)
    dtstart = datetime.fromisoformat(entry["dtstart"]).replace(tzinfo=zone)
    result = expand_tz(dtstart=dtstart, **kwargs)

    # Aware wall times of one zone are equal regardless of their offset, so
    # the instants are compared in UTC too.
    compared = result if entry["complete"] else result[:len(expected)]
    assert [d.replace(tzinfo=None) for d in compared] == expected
    assert [d.astimezone(timezone.utc) for d in compared] == [
        e.replace(tzinfo=zone).astimezone(timezone.utc) for e in expected
    ]


def test_reference_tz_until_utc_l6882():
    entry = next(e for e in ENTRIES if e["id"] == "L6882")
    zone, kwargs = _tz_kwargs(entry)
    dtstart = datetime.fromisoformat(entry["dtstart"]).replace(tzinfo=zone)
    result = expand_tz(dtstart=dtstart, **kwargs)

    # UNTIL=19971224T000000Z is 1997-12-23 19:00 local, so the last wall
    # occurrence is 1997-12-23 09:00 and its instant 1997-12-23T14:00Z.
    last = result[-1]
    assert last.replace(tzinfo=None) == datetime(1997, 12, 23, 9, 0)
    assert last.astimezone(timezone.utc) == datetime(1997, 12, 23, 14, 0,
                                                    tzinfo=timezone.utc)

    # The rule thus runs over the DST end on 1997-10-26.
    before = [d for d in result if d.date() < date(1997, 10, 26)]
    after = [d for d in result if d.date() > date(1997, 10, 26)]
    assert before and after
    assert before[-1].utcoffset() != after[0].utcoffset()


def test_reference_tz_case_counts():
    """Of the 42 examples, 38 run here and 4 are skipped: the HOURLY and
    MINUTELY rules, which ``expand`` does not cover."""
    print(f"expand_tz against the RFC examples: {len(RUNNING)} run, "
          f"{len(SKIPPED)} skipped")
    assert len(RUNNING) + len(SKIPPED) == len(ENTRIES) == 42
    assert [e["id"] for e in SKIPPED] == ["L7290", "L7297", "L7304", "L7313"]
