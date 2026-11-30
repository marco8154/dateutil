"""Oracle test for claim R-9 (b): ``dateutil.rrule`` with BYWEEKNO.

Rules end with ``until`` (``dtstart`` plus up to 1461 days = four years, so a
leap year is included). The generator always anchors ``byweekno`` on the week
of ``dtstart``, so ``dtstart`` is itself an occurrence and no drawn rule has an
empty expectation. The ``assume`` branches in the main test are only a guard;
empty expectations arise solely in the fixed cases of
``test_rrule_empty_weekno_cases`` (an empty rule makes ``rrule`` search up to
the year 9999).

The COUNT variant ``test_rrule_matches_reference_weekno_count`` compares only
rules with at least ``count`` occurrences until ``dtstart + 1461 days``: with
``count`` and fewer occurrences ``rrule`` searches up to the year 9999 too.

``byweekday`` is always a non-empty list of plain weekdays: without BYDAY
``rrule`` yields all seven days of the week while the reference uses DTSTART's
weekday (reading difference of claim R-9, not a finding). ``bymonthday`` is
drawn along (``None``, or DTSTART's day plus up to two more); ``byyearday`` and
``bysetpos`` are never set.

The generator draws week numbers in +/-1..51 only. Whether +/-52 or +/-53 match
a day at the start or end of a calendar year depends on how many weeks the
neighbouring week-year has, and there ``rrule`` deviates from the week
numbering of RFC 5545 (docs/reports/r9b-weekno-week-year-boundary.md); those
rules are pinned in ``test_rrule_weekno_week_year_boundary``.
"""
from datetime import datetime, timedelta

import hypothesis
import pytest
from hypothesis import HealthCheck, example, given, settings
from hypothesis import strategies as st

from dateutil.rrule import YEARLY, rrule

from rrule_reference import expand, week_numbers

FILTER_KEYS = ("bymonth", "bymonthday", "byweekday", "byhour", "byminute",
               "bysecond")

# +/-52 and +/-53 are left to the finding test, see the module docstring.
_SPECIAL_WEEKNO = [1, 2, -1, -2]

_UNSET = object()


@st.composite
def _with_extras(draw, anchor, domain, max_extra):
    """``None`` or a sorted list holding *anchor* plus 0-*max_extra* other values."""
    if not draw(st.booleans()):
        return None
    extra = draw(st.lists(domain.filter(lambda v: v != anchor), max_size=max_extra,
                          unique=True))
    return sorted((anchor, *extra))


@st.composite
def weekno_rrule_kwargs(draw):
    dtstart = draw(st.datetimes(min_value=datetime(1890, 1, 1),
                                max_value=datetime(2210, 12, 31, 23, 59, 59))
                   .map(lambda dt: dt.replace(microsecond=0)))
    wkst = draw(st.none() | st.integers(0, 6))
    positive, negative = week_numbers(dtstart.date(), 0 if wkst is None else wkst)
    # The anchor is dtstart's own week, as a positive or a negative number; one
    # of the two is always in +/-1..51.
    anchor = draw(st.sampled_from([v for v in (positive, negative) if abs(v) <= 51]))
    if draw(st.booleans()):
        domain = st.sampled_from(_SPECIAL_WEEKNO)
    else:
        domain = st.integers(1, 51) | st.integers(-51, -1)
    extra = draw(st.lists(domain.filter(lambda v: v != anchor), max_size=2,
                          unique=True))
    weekdays = draw(st.lists(st.integers(0, 6).filter(
        lambda wd: wd != dtstart.weekday()), max_size=2, unique=True))
    kw = {
        "freq": YEARLY,
        "dtstart": dtstart,
        "interval": draw(st.integers(1, 4)),
        "count": None,
        "until": dtstart + timedelta(days=draw(st.integers(0, 1461))),
        "wkst": wkst,
        "bymonth": draw(_with_extras(dtstart.month, st.integers(1, 12), 2)),
        "bymonthday": draw(_with_extras(dtstart.day, st.integers(1, 31), 2)),
        # Never empty: see the module docstring.
        "byweekday": sorted((dtstart.weekday(), *weekdays)),
        "byhour": draw(_with_extras(dtstart.hour, st.integers(0, 23), 2)),
        "byminute": draw(_with_extras(dtstart.minute, st.integers(0, 59), 2)),
        "bysecond": draw(_with_extras(dtstart.second, st.integers(0, 59), 2)),
        "bysetpos": None,
        "byyearday": None,
        "byweekno": [anchor, *extra],
    }
    return kw


def _rrule_kw(kw):
    kw = dict(kw)
    if kw["wkst"] is None:
        del kw["wkst"]
    return kw


def _expected(kw, until=_UNSET):
    if until is _UNSET:
        until = kw["until"]
    return expand(
        "YEARLY",
        kw["dtstart"],
        interval=kw["interval"],
        count=kw["count"],
        until=until,
        wkst=0 if kw["wkst"] is None else kw["wkst"],
        bymonth=kw["bymonth"],
        bymonthday=kw["bymonthday"],
        byweekday=kw["byweekday"],
        byhour=kw["byhour"],
        byminute=kw["byminute"],
        bysecond=kw["bysecond"],
        byweekno=kw["byweekno"],
    )


def _rule(dtstart, until, interval=1, wkst=None, byweekno=None, **filters):
    kw = dict.fromkeys(FILTER_KEYS)
    kw.update(freq=YEARLY, dtstart=dtstart, until=until, count=None,
              interval=interval, wkst=wkst, bysetpos=None, byyearday=None,
              byweekno=byweekno, **filters)
    return kw


# RFC 5545 l. 7179: Monday of week number 20, forever.
PIN_RFC_7179 = _rule(
    datetime(1997, 5, 12, 9), datetime(1999, 12, 31, 9),
    byweekno=[20], byweekday=[0])

# Mondays of week 1, including late December days of the next week-year.
PIN_WEEKNO_FIRST_WEEK = _rule(
    datetime(2024, 1, 1, 9), datetime(2027, 12, 31, 9),
    byweekno=[1], byweekday=[0])

# January 1 is in week 1 only on Monday through Thursday, so BYMONTHDAY=1
# leaves just the firsts of those weekdays: 2020, 2024, 2025 and 2026.
PIN_WEEKNO_MONTHDAY = _rule(
    datetime(2020, 1, 1, 9), datetime(2026, 12, 31, 9),
    byweekno=[1], bymonthday=[1], byweekday=[0, 1, 2, 3, 4, 5, 6])

# Fridays of the last week of the week-year.
PIN_WEEKNO_LAST_WEEK = _rule(
    datetime(2020, 1, 1, 9), datetime(2022, 12, 31, 9),
    byweekno=[-1], byweekday=[4])

# Thursdays of week 53, which exists only in week-years with 53 weeks
# (2020, 2026).
PIN_WEEKNO_53 = _rule(
    datetime(2019, 1, 1, 9), datetime(2026, 12, 31, 9),
    byweekno=[53], byweekday=[3])

# Weeks from Sunday: week 1 of the week-year containing 4 January.
PIN_WEEKNO_WKST_SUNDAY = _rule(
    datetime(2023, 1, 1, 9), datetime(2024, 12, 31, 9), wkst=6,
    byweekno=[1], byweekday=[6])

# -52 is week 1 of a week-year with 52 weeks; compared in the finding test only.
PIN_WEEKNO_MINUS_52 = _rule(
    datetime(2024, 1, 1, 9), datetime(2027, 12, 31, 9),
    byweekno=[-52], byweekday=[0])

# 1909 has 52 ISO weeks, so Saturday 1910-01-01 is in week 52 of 1909.
PIN_WEEKNO_52_OF_PREVIOUS_YEAR = _rule(
    datetime(1910, 1, 1, 9), datetime(1913, 12, 31, 9),
    byweekno=[52], byweekday=[5])

# 1897 has 52 ISO weeks, so Saturday 1898-01-01 is in its week 52 and must not
# match BYWEEKNO=53.
PIN_WEEKNO_53_MARKS_52_WEEK_YEAR = _rule(
    datetime(1892, 1, 1, 9), datetime(1898, 1, 1, 9),
    byweekno=[53], byweekday=[5])

PINS = {
    "rfc_7179": PIN_RFC_7179,
    "first_week_monday": PIN_WEEKNO_FIRST_WEEK,
    "first_week_monthday_1": PIN_WEEKNO_MONTHDAY,
    "last_week_friday": PIN_WEEKNO_LAST_WEEK,
    "week_53_thursday": PIN_WEEKNO_53,
    "wkst_sunday_week_1": PIN_WEEKNO_WKST_SUNDAY,
    "minus_52_monday": PIN_WEEKNO_MINUS_52,
    "week_52_of_previous_year": PIN_WEEKNO_52_OF_PREVIOUS_YEAR,
    "week_53_of_52_week_year": PIN_WEEKNO_53_MARKS_52_WEEK_YEAR,
}


@pytest.mark.rrule
@example(kw=PIN_RFC_7179)
@example(kw=PIN_WEEKNO_FIRST_WEEK)
@example(kw=PIN_WEEKNO_MONTHDAY)
@example(kw=PIN_WEEKNO_LAST_WEEK)
@example(kw=PIN_WEEKNO_53)
@example(kw=PIN_WEEKNO_WKST_SUNDAY)
@given(kw=weekno_rrule_kwargs())
def test_rrule_matches_reference_weekno(kw):
    try:
        expected = _expected(kw)
    except ValueError:
        hypothesis.event("invalid")
        hypothesis.assume(False)
    if not expected:
        # An empty rule makes rrule search up to the year 9999.
        hypothesis.event("empty")
        hypothesis.assume(False)
    hypothesis.event("non-empty")
    assert list(rrule(**_rrule_kw(kw))) == expected


@pytest.mark.rrule
# Most rules have fewer occurrences until ``until`` than the drawn ``count``,
# so the assume() below discards most draws by design.
@settings(suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much])
@example(kw=PIN_RFC_7179, count=3)
@given(kw=weekno_rrule_kwargs(), count=st.integers(1, 20))
def test_rrule_matches_reference_weekno_count(kw, count):
    try:
        expected = _expected(kw, until=kw["dtstart"] + timedelta(days=1461))
    except ValueError:
        hypothesis.event("invalid")
        hypothesis.assume(False)
    if len(expected) < count:
        # With COUNT and fewer occurrences rrule searches up to the year 9999.
        hypothesis.event("too few")
        hypothesis.assume(False)
    hypothesis.event("compared")
    kw_count = dict(kw, count=count, until=None)
    assert _expected(kw_count) == expected[:count]
    assert list(rrule(**_rrule_kw(kw_count))) == expected[:count]


@pytest.mark.rrule
@pytest.mark.parametrize("name", PINS)
def test_weekno_pins_have_two_occurrences(name):
    assert len(_expected(PINS[name])) >= 2


@pytest.mark.rrule
@pytest.mark.parametrize("name", PINS)
def test_weekno_pin_depends_on_byweekno(name):
    kw = PINS[name]
    assert _expected(kw) != _expected(dict(kw, byweekno=None))


@pytest.mark.rrule
def test_weekno_pin_depends_on_wkst():
    kw = PINS["wkst_sunday_week_1"]
    assert _expected(kw) != _expected(dict(kw, wkst=None))


@pytest.mark.rrule
@pytest.mark.xfail(
    strict=True,
    reason="docs/reports/r9b-weekno-week-year-boundary.md",
)
@pytest.mark.parametrize("kw", [
    # 2025 has 52 ISO weeks, so Monday 2024-12-30 is in week 1 and also in
    # week -52 of 2025; rrule drops it.
    pytest.param(PIN_WEEKNO_MINUS_52, id="minus-52-next-week-year-week-1"),
    # 1909 has 52 ISO weeks, so Saturday 1910-01-01 is in week 52 of 1909;
    # rrule drops it.
    pytest.param(PIN_WEEKNO_52_OF_PREVIOUS_YEAR, id="week-52-of-previous-year"),
    # 1897 has 52 ISO weeks, so Saturday 1898-01-01 is in its week 52; rrule
    # counts 1897 as a 53-week year and yields the day.
    pytest.param(PIN_WEEKNO_53_MARKS_52_WEEK_YEAR, id="week-53-marks-52-week-year"),
])
def test_rrule_weekno_week_year_boundary(kw):
    assert list(rrule(**_rrule_kw(kw))) == _expected(kw)


@pytest.mark.rrule
@pytest.mark.parametrize("kw", [
    pytest.param(_rule(datetime(2021, 1, 1, 9), datetime(2025, 12, 28, 9),
                       byweekno=[53], byweekday=[0]), id="week-53-monday"),
    pytest.param(_rule(datetime(2024, 1, 1, 9), datetime(2025, 12, 31, 9),
                       bymonth=[6], byweekno=[1], byweekday=[0]),
                 id="june-week-1"),
    pytest.param(_rule(datetime(2020, 1, 1, 9), datetime(2023, 12, 31, 9),
                       bymonth=[7], byweekno=[1], byweekday=[0]),
                 id="july-week-1"),
    pytest.param(_rule(datetime(2024, 1, 1, 9), datetime(2025, 12, 31, 9), wkst=6,
                       bymonth=[6], byweekno=[1], byweekday=[6]),
                 id="june-week-1-wkst-sunday"),
])
def test_rrule_empty_weekno_cases(kw):
    assert _expected(kw) == []
    assert list(rrule(**_rrule_kw(kw))) == []
