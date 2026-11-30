"""Oracle test for claim R-9 (b): BYWEEKNO rules that may be empty until UNTIL.

``dateutil.rrule`` is compared with the reference ``expand`` for YEARLY rules
whose ``byweekno`` is drawn without regard to ``dtstart``'s week, so the
expectation until ``until`` is often empty and a disagreement on emptiness
(one side yields occurrences, the other none) is caught.

Week numbers are drawn from +/-1..51: +/-52 and +/-53 are the known finding
docs/reports/r9b-weekno-week-year-boundary.md. ``byweekday`` is always a
non-empty list of plain weekdays, because without BYDAY ``rrule`` yields all
seven days of the week while the reference uses DTSTART's weekday (reading
difference of claim R-9, not a finding). Rules without any occurrence within
``HORIZON`` of ``dtstart`` are discarded, because ``rrule`` would search for
one up to the year 9999.
"""
from datetime import datetime, timedelta

import hypothesis
import pytest
from hypothesis import assume, example, given
from hypothesis import strategies as st

from dateutil.rrule import YEARLY, rrule

from rrule_reference import expand

HORIZON = timedelta(days=30 * 366)

_WEEKNO = st.integers(1, 51) | st.integers(-51, -1)


def _optional_list(draw, domain, max_size):
    if not draw(st.booleans()):
        return None
    return sorted(draw(st.lists(domain, min_size=1, max_size=max_size,
                                unique=True)))


@st.composite
def weekno_free_kwargs(draw):
    dtstart = draw(st.datetimes(min_value=datetime(1890, 1, 1),
                                max_value=datetime(2210, 12, 31, 23, 59, 59))
                   .map(lambda dt: dt.replace(microsecond=0)))
    return {
        "freq": YEARLY,
        "dtstart": dtstart,
        "interval": draw(st.integers(1, 4)),
        "count": None,
        "until": dtstart + timedelta(days=draw(st.integers(0, 1461))),
        "wkst": draw(st.none() | st.integers(0, 6)),
        "bymonth": _optional_list(draw, st.integers(1, 12), 3),
        "bymonthday": _optional_list(draw, st.integers(1, 31), 2),
        # Never empty: see the module docstring.
        "byweekday": sorted(draw(st.lists(st.integers(0, 6), min_size=1,
                                          max_size=3, unique=True))),
        "byhour": draw(st.none() | st.just([dtstart.hour])),
        "byminute": draw(st.none() | st.just([dtstart.minute])),
        "bysecond": draw(st.none() | st.just([dtstart.second])),
        "bysetpos": None,
        "byyearday": None,
        # No anchor on dtstart's week; +/-52 and +/-53 are left out, see the
        # module docstring.
        "byweekno": sorted(draw(st.lists(_WEEKNO, min_size=1, max_size=3,
                                         unique=True))),
    }


def _rule(dtstart, until, wkst=None, **filters):
    kw = dict.fromkeys(("bymonth", "bymonthday", "byweekday", "byhour",
                        "byminute", "bysecond", "bysetpos", "byyearday",
                        "byweekno"))
    kw.update(freq=YEARLY, dtstart=dtstart, interval=1, count=None,
              until=until, wkst=wkst, **filters)
    return kw


def _expected(kw, until):
    return expand(
        "YEARLY",
        kw["dtstart"],
        interval=kw["interval"],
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


def _rrule_kw(kw):
    kw = dict(kw)
    if kw["wkst"] is None:
        del kw["wkst"]
    return kw


# Week 5 lies after the window (September to November 2024); the first
# occurrence is Monday 2025-01-27.
PIN_EMPTY_WINDOW = _rule(datetime(2024, 9, 1, 9), datetime(2024, 12, 1, 9),
                         byweekno=[5], byweekday=[0])

# With weeks from Sunday, week 1 of 2026 starts on Sunday 4 January, so 2025
# has no December day in week 1; the next December Monday in week 1 is
# 2029-12-31. With weeks from Monday, 2025-12-29 would match. The year is 2025
# rather than 2024 because in 2024 no weekday works: week 1 of 2025 holds
# Sun-Tue 29-31 December 2024, and Wed-Sat never fall into December in week 1.
PIN_EMPTY_MONTH_WKST_SUNDAY = _rule(
    datetime(2025, 1, 1, 9), datetime(2025, 12, 31, 9), wkst=6,
    bymonth=[12], byweekno=[1], byweekday=[0])

# Mondays of the first and the last week, including late December days of
# week 1 of the next week-year.
PIN_NON_EMPTY = _rule(datetime(2024, 1, 1, 9), datetime(2026, 12, 31, 9),
                      byweekno=[1, -1], byweekday=[0])


@pytest.mark.rrule
@example(kw=PIN_EMPTY_WINDOW)
@example(kw=PIN_EMPTY_MONTH_WKST_SUNDAY)
@example(kw=PIN_NON_EMPTY)
@given(kw=weekno_free_kwargs())
def test_rrule_matches_reference_weekno_empty_agreement(kw):
    try:
        expected = _expected(kw, kw["until"])
        if not expected and not _expected(kw, kw["dtstart"] + HORIZON):
            # Without any occurrence rrule searches up to the year 9999,
            # about 0.25 s per rule.
            hypothesis.event("empty-horizon")
            assume(False)
    except ValueError:
        hypothesis.event("invalid")
        assume(False)
    hypothesis.event("empty-window" if not expected else "non-empty")
    assert list(rrule(**_rrule_kw(kw))) == expected


@pytest.mark.rrule
@pytest.mark.parametrize("kw", [PIN_EMPTY_WINDOW, PIN_EMPTY_MONTH_WKST_SUNDAY])
def test_weekno_empty_pins_are_empty_only_in_window(kw):
    assert _expected(kw, kw["until"]) == []
    assert _expected(kw, kw["dtstart"] + HORIZON)
    assert _expected(dict(kw, byweekno=None), kw["until"])


@pytest.mark.rrule
def test_weekno_empty_pin_depends_on_wkst():
    kw = PIN_EMPTY_MONTH_WKST_SUNDAY
    assert _expected(dict(kw, wkst=None), kw["until"]) != []
