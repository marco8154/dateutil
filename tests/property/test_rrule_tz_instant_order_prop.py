"""Property tests for claim R-10 (b) of ``dateutil.rrule`` with a zone.

R-10 (b): the occurrences of a rule with a zone are strictly ascending as UTC
instants, with no instant occurring twice.

This is an **expectation, not a documented contract**: RFC 5545 3.3.5
(l. 1889-1899) interprets a nonexistent local time with the UTC offset before
the gap, and Erratum 4271 (3.3.10) routes such instances to 3.3.5 instead of
ignoring them. Two different wall times can therefore map to the same UTC
instant across a DST gap, which dateutil follows (fold=0). The hypothesis test
below checks that this cannot happen outside a gap; the fixed gap cases are
pinned as strict xfail with a report draft.
"""
from datetime import datetime, timedelta, timezone

import pytest
from hypothesis import assume, event, given
from hypothesis import strategies as st
from zoneinfo import ZoneInfo

from dateutil import tz
from dateutil.rrule import DAILY, WEEKLY, rrule

from strategies_tz import wall_times_near_transitions

KEYS = ("America/New_York", "Europe/Berlin", "Australia/Lord_Howe", "America/Sao_Paulo")

_ZONES = st.sampled_from(KEYS).flatmap(
    lambda k: st.sampled_from([ZoneInfo(k), tz.gettz(k)])
)


def _round_quarter_hour(dt):
    minute = round(dt.minute / 15) * 15
    if minute == 60:
        dt += timedelta(hours=1)
        minute = 0
    return dt.replace(minute=minute, second=0, microsecond=0)


@st.composite
def gap_rrule_kwargs(draw):
    key = draw(st.sampled_from(KEYS))
    zone = draw(st.sampled_from([ZoneInfo(key), tz.gettz(key)]))
    freq = draw(st.sampled_from([DAILY, WEEKLY]))
    wall = draw(wall_times_near_transitions(key))
    dtstart = _round_quarter_hour(wall.replace(fold=0))
    if not tz.datetime_exists(dtstart, zone):
        assume(False)
    base_hour = dtstart.hour
    hour_pool = [(base_hour + offset) % 24 for offset in (1, 2, -1, -2)]
    byhour = [base_hour]
    for _ in range(draw(st.integers(min_value=1, max_value=2))):
        hour = draw(st.sampled_from(hour_pool))
        if hour not in byhour:
            byhour.append(hour)
    base_minute = dtstart.minute
    byminute = [base_minute]
    for _ in range(draw(st.integers(min_value=0, max_value=2))):
        minute = draw(st.sampled_from([0, 15, 30, 45]))
        if minute not in byminute:
            byminute.append(minute)
    return {
        "freq": freq,
        "dtstart": dtstart.replace(tzinfo=zone),
        "interval": 1,
        "wkst": None,
        "bymonth": None,
        "bymonthday": None,
        "byweekday": None,
        "byhour": byhour,
        "byminute": byminute,
        "bysecond": None,
        "count": draw(st.integers(min_value=1, max_value=30)),
    }


_GAP_CASES = (
    {
        "freq": DAILY,
        "dtstart": datetime(2007, 3, 10, 2, 15, tzinfo=ZoneInfo("America/New_York")),
        "interval": 1,
        "wkst": None,
        "bymonth": None,
        "bymonthday": None,
        "byweekday": None,
        "byhour": [2, 3],
        "byminute": [15, 30],
        "bysecond": None,
        "count": 8,
    },
    {
        "freq": DAILY,
        "dtstart": datetime(2007, 3, 10, 2, 15, tzinfo=tz.gettz("America/New_York")),
        "interval": 1,
        "wkst": None,
        "bymonth": None,
        "bymonthday": None,
        "byweekday": None,
        "byhour": [2, 3],
        "byminute": [15, 30],
        "bysecond": None,
        "count": 8,
    },
    {
        "freq": DAILY,
        "dtstart": datetime(2024, 3, 30, 2, 0, tzinfo=ZoneInfo("Europe/Berlin")),
        "interval": 1,
        "wkst": None,
        "bymonth": None,
        "bymonthday": None,
        "byweekday": None,
        "byhour": [2, 3],
        "byminute": [0, 30],
        "bysecond": None,
        "count": 8,
    },
)


@pytest.mark.rrule
@given(kw=gap_rrule_kwargs())
def test_rrule_tz_instants_ascending_without_gap(kw):
    got = list(rrule(**kw))
    if any(not tz.datetime_exists(d) for d in got):
        event("gap")
        assume(False)
    event("no gap")
    instants = [d.astimezone(timezone.utc) for d in got]
    assert all(
        instants[i] < instants[i + 1] for i in range(len(instants) - 1)
    ), instants


@pytest.mark.rrule
@pytest.mark.parametrize("kw", _GAP_CASES)
@pytest.mark.xfail(
    strict=True,
    reason=("docs/reports/r10b-gap-instant-order.md; upstream "
            "dateutil/dateutil#1425, PR #1573"),
)
def test_rrule_tz_gap_instants_ascending(kw):
    got = list(rrule(**kw))
    instants = [d.astimezone(timezone.utc) for d in got]
    assert all(
        instants[i] < instants[i + 1] for i in range(len(instants) - 1)
    ), instants


@pytest.mark.rrule
@pytest.mark.parametrize("kw", _GAP_CASES)
def test_gap_cases_hit_a_gap(kw):
    got = list(rrule(**kw))
    assert got
    assert any(not tz.datetime_exists(d) for d in got), got
