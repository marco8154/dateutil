"""Oracle comparison of ``dateutil.rrule`` with the ``expand`` reference for
YEARLY rules with BYYEARDAY, including rules whose result is empty within the
``until`` window.

Rules end with ``until`` (``dtstart`` plus up to 1461 days). ``rrule`` does
not stop at ``until`` when no period selects anything: it searches up to the
year 9999 (about 0.25 s per rule). Expectations that are empty in the window
are still compared, because ``rrule`` stops at the first occurrence after
``until`` — so if both implementations agree that nothing occurs in the
window, they can agree on emptiness. Only rules that have no occurrence even
out to the horizon ``dtstart + 30*366 days`` are discarded
(``empty-horizon`` event), because no bounded comparison is possible for them.
"""
from datetime import datetime, timedelta

import hypothesis
import pytest
from hypothesis import example, given, settings
from hypothesis import strategies as st
from hypothesis import HealthCheck

from dateutil.rrule import YEARLY, rrule

from rrule_reference import expand

HORIZON = timedelta(days=30 * 366)


def _rrule_kw(kw):
    kw = dict(kw)
    if kw["wkst"] is None:
        kw.pop("wkst")
    return kw


@st.composite
def yearday_free_kwargs(draw):
    """YEARLY rule kwargs without an anchor: ``byyearday`` is 1-3 values from
    ±1..±366, none tied to ``dtstart``'s day of year."""
    dtstart = draw(st.datetimes(min_value=datetime(1890, 1, 1),
                                max_value=datetime(2210, 12, 31, 23, 59, 59))
                   .map(lambda dt: dt.replace(microsecond=0)))
    wkst = draw(st.none() | st.integers(0, 6))
    interval = draw(st.integers(1, 4))
    until = dtstart + timedelta(days=draw(st.integers(0, 1461)))
    byyearday = sorted(draw(
        st.lists(st.integers(-366, -1) | st.integers(1, 366),
                 min_size=1, max_size=3, unique=True)))
    bymonth = draw(st.none() | st.lists(st.integers(1, 12),
                                        min_size=1, max_size=3, unique=True))
    bymonthday = draw(st.none() | st.lists(st.integers(-31, -1) | st.integers(1, 31),
                                           min_size=1, max_size=2, unique=True))
    byweekday = draw(st.none() | st.lists(st.integers(0, 6),
                                          min_size=1, max_size=3, unique=True))
    byhour = draw(st.none() | st.just([dtstart.hour]))
    byminute = draw(st.none() | st.just([dtstart.minute]))
    bysecond = draw(st.none() | st.just([dtstart.second]))
    return {
        "freq": YEARLY,
        "dtstart": dtstart,
        "interval": interval,
        "count": None,
        "until": until,
        "wkst": wkst,
        "bymonth": bymonth,
        "bymonthday": bymonthday,
        "byweekday": byweekday,
        "byhour": byhour,
        "byminute": byminute,
        "bysecond": bysecond,
        "bysetpos": None,
        "byyearday": byyearday,
        "byweekno": None,
    }


def _expand(kw, until):
    return expand(
        "YEARLY", kw["dtstart"],
        interval=kw["interval"], count=None, until=until,
        wkst=0 if kw["wkst"] is None else kw["wkst"],
        bymonth=kw["bymonth"], bymonthday=kw["bymonthday"],
        byweekday=kw["byweekday"], byhour=kw["byhour"],
        byminute=kw["byminute"], bysecond=kw["bysecond"],
        byyearday=kw["byyearday"],
    )


PIN_EMPTY_WINDOW_LATER = {
    "freq": YEARLY, "dtstart": datetime(2021, 1, 1, 9),
    "interval": 1, "count": None,
    "until": datetime(2023, 12, 31, 9),
    "wkst": None, "bymonth": None, "bymonthday": None, "byweekday": None,
    "byhour": [9], "byminute": [0], "bysecond": [0],
    "bysetpos": None, "byyearday": [366], "byweekno": None,
}

PIN_EMPTY_BYMONTH_INTERSECTION = {
    "freq": YEARLY, "dtstart": datetime(2023, 1, 1, 9),
    "interval": 1, "count": None,
    "until": datetime(2023, 12, 31, 9),
    "wkst": None, "bymonth": [2], "bymonthday": None, "byweekday": None,
    "byhour": [9], "byminute": [0], "bysecond": [0],
    "bysetpos": None, "byyearday": [60], "byweekno": None,
}

PIN_NON_EMPTY = {
    "freq": YEARLY, "dtstart": datetime(2024, 1, 1, 9),
    "interval": 1, "count": None,
    "until": datetime(2026, 12, 31, 9),
    "wkst": None, "bymonth": None, "bymonthday": None, "byweekday": None,
    "byhour": [9], "byminute": [0], "bysecond": [0],
    "bysetpos": None, "byyearday": [-1, 1], "byweekno": None,
}


@pytest.mark.rrule
@settings(suppress_health_check=[HealthCheck.too_slow,
                                 HealthCheck.filter_too_much])
@example(kw=PIN_EMPTY_WINDOW_LATER)
@example(kw=PIN_EMPTY_BYMONTH_INTERSECTION)
@example(kw=PIN_NON_EMPTY)
@given(kw=yearday_free_kwargs())
def test_rrule_matches_reference_yearday_empty_agreement(kw):
    try:
        expected = _expand(kw, kw["until"])
    except ValueError:
        hypothesis.event("invalid")
        hypothesis.assume(False)
    if not expected:
        # No occurrence in the window: compare only if one occurs within the
        # horizon. Without any occurrence rrule searches up to the year 9999
        # (~0.25 s per rule), so no bounded comparison is possible.
        try:
            horizon = _expand(kw, kw["dtstart"] + HORIZON)
        except ValueError:
            hypothesis.event("invalid")
            hypothesis.assume(False)
        if not horizon:
            hypothesis.event("empty-horizon")
            hypothesis.assume(False)
        hypothesis.event("empty-window")
    else:
        hypothesis.event("non-empty")
    assert list(rrule(**_rrule_kw(kw))) == expected


@pytest.mark.rrule
@pytest.mark.parametrize("kw", [PIN_EMPTY_WINDOW_LATER,
                                PIN_EMPTY_BYMONTH_INTERSECTION])
def test_yearday_empty_pins_are_empty_only_in_window(kw):
    assert _expand(kw, kw["until"]) == []
    assert _expand(kw, kw["dtstart"] + HORIZON)
    assert _expand(dict(kw, byyearday=None), kw["until"])


@pytest.mark.rrule
def test_yearday_non_empty_pin_depends_on_byyearday():
    kw = PIN_NON_EMPTY
    expected = _expand(kw, kw["until"])
    assert len(expected) >= 2
    assert expected != _expand(dict(kw, byyearday=None), kw["until"])
