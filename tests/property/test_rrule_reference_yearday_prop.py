"""Oracle test for claim R-9 (a): ``dateutil.rrule`` with BYYEARDAY.

Rules end with ``until`` (``dtstart`` plus up to 1461 days = four years, so
a leap year is included). Rules whose expected result is empty are not
compared by the property test: ``rrule`` does not stop at ``until`` when no
period selects anything and searches up to the year 9999. Three fixed cases
in ``test_rrule_empty_yearday_cases`` cover them instead.

The COUNT variant ``test_rrule_matches_reference_yearday_count`` compares
only rules with at least ``count`` occurrences until ``dtstart + 1461 days``:
with ``count`` and fewer occurrences ``rrule`` searches up to the year 9999 too.
"""
import calendar
from datetime import date, datetime, timedelta

import hypothesis
import pytest
from hypothesis import HealthCheck, example, given, settings
from hypothesis import strategies as st

from dateutil.rrule import YEARLY, rrule, weekday

from rrule_reference import expand

NAMES = {YEARLY: "YEARLY"}
FILTER_KEYS = ("bymonth", "bymonthday", "byweekday", "byhour", "byminute", "bysecond")

_SPECIAL_YEARDAYS = [1, 59, 60, 100, 365, 366, -1, -306, -365, -366]


@st.composite
def _with_extras(draw, anchor, domain, max_extra):
    """``None`` or a sorted list holding *anchor* plus 0-*max_extra* other values."""
    if not draw(st.booleans()):
        return None
    extra = draw(st.lists(domain.filter(lambda v: v != anchor), max_size=max_extra,
                          unique=True))
    return sorted((anchor, *extra), key=lambda v: (v if isinstance(v, tuple) else (v, 0)))


@st.composite
def yearday_rrule_kwargs(draw):
    dtstart = draw(st.datetimes(min_value=datetime(1890, 1, 1),
                                max_value=datetime(2210, 12, 31, 23, 59, 59))
                   .map(lambda dt: dt.replace(microsecond=0)))
    wkst = draw(st.none() | st.integers(0, 6))
    length = 366 if calendar.isleap(dtstart.year) else 365
    doy = dtstart.timetuple().tm_yday
    # The anchor is dtstart's day of year, as a positive or negative value.
    anchor = draw(st.sampled_from([doy, doy - length - 1]))
    if draw(st.booleans()):
        domain = st.sampled_from(_SPECIAL_YEARDAYS)
    else:
        domain = st.integers(-366, -1) | st.integers(1, 366)
    extra = draw(st.lists(domain.filter(lambda v: v != anchor), max_size=2,
                          unique=True))
    byyearday = [anchor, *extra]
    kw = {
        "freq": YEARLY,
        "dtstart": dtstart,
        "interval": draw(st.integers(1, 4)),
        "count": None,
        "until": dtstart + timedelta(days=draw(st.integers(0, 1461))),
        "wkst": wkst,
        "bymonth": draw(_with_extras(dtstart.month, st.integers(1, 12), 2)),
        "bymonthday": draw(st.none() | st.just([dtstart.day])),
        "byweekday": draw(_with_extras(dtstart.weekday(), st.integers(0, 6), 2)),
        "byhour": draw(_with_extras(dtstart.hour, st.integers(0, 23), 2)),
        "byminute": draw(_with_extras(dtstart.minute, st.integers(0, 59), 2)),
        "bysecond": draw(_with_extras(dtstart.second, st.integers(0, 59), 2)),
        "bysetpos": None,
        "byyearday": byyearday,
    }
    return kw


def _rrule_kw(kw):
    kw = dict(kw)
    if kw["byweekday"] is not None:
        kw["byweekday"] = [weekday(*t) if isinstance(t, tuple) else t
                           for t in kw["byweekday"]]
    return kw


def _expected(kw):
    return expand(
        NAMES[kw["freq"]],
        kw["dtstart"],
        interval=kw["interval"],
        count=kw["count"],
        until=kw["until"],
        wkst=0 if kw["wkst"] is None else kw["wkst"],
        bymonth=kw["bymonth"],
        bymonthday=kw["bymonthday"],
        byweekday=kw["byweekday"],
        byhour=kw["byhour"],
        byminute=kw["byminute"],
        bysecond=kw["bysecond"],
        byyearday=kw["byyearday"],
    )


def _rule(dtstart, until, interval=1, wkst=None, byyearday=None, **filters):
    kw = dict.fromkeys(FILTER_KEYS)
    kw.update(freq=YEARLY, dtstart=dtstart, until=until, count=None,
              interval=interval, wkst=wkst, bysetpos=None, byyearday=byyearday,
              **filters)
    return kw


# RFC 5545 l. 7148: BYYEARDAY=1,100,200 every three years from 1997-01-01.
PIN_RFC_7148 = _rule(
    datetime(1997, 1, 1, 9), datetime(2006, 1, 1, 9), interval=3,
    byyearday=[1, 100, 200])

# The last day of each year: BYYEARDAY=-1.
PIN_YEARDAY_LAST_DAY = _rule(
    datetime(2024, 1, 1, 9), datetime(2026, 12, 31, 9), byyearday=[-1])

# 29 February exists only in leap years: BYYEARDAY=366.
PIN_YEARDAY_LEAP_DAY = _rule(
    datetime(2023, 1, 1, 9), datetime(2028, 12, 31, 9), byyearday=[366])

# BYMONTH restricts to April; BYYEARDAY=1,100 picks April 10.
PIN_APRIL_YEARDAY = _rule(
    datetime(2024, 1, 1, 9), datetime(2025, 12, 31, 9),
    bymonth=[4], byyearday=[1, 100])

# Plain weekdays further restricted to yeardays 1 and 100.
PIN_WEEKDAY_YEARDAY = _rule(
    datetime(2024, 1, 1, 9), datetime(2029, 12, 31, 9),
    byyearday=[1, 100], byweekday=[0, 1, 2])

PINS = {
    "rfc_7148": PIN_RFC_7148,
    "yearday_last_day": PIN_YEARDAY_LAST_DAY,
    "yearday_leap_day": PIN_YEARDAY_LEAP_DAY,
    "april_yearday": PIN_APRIL_YEARDAY,
    "weekday_yearday": PIN_WEEKDAY_YEARDAY,
}


@pytest.mark.rrule
@example(kw=PIN_RFC_7148)
@example(kw=PIN_YEARDAY_LAST_DAY)
@example(kw=PIN_YEARDAY_LEAP_DAY)
@example(kw=PIN_APRIL_YEARDAY)
@example(kw=PIN_WEEKDAY_YEARDAY)
@given(kw=yearday_rrule_kwargs())
def test_rrule_matches_reference_yearday(kw):
    try:
        expected = _expected(kw)
    except ValueError:
        hypothesis.event("invalid")
        hypothesis.assume(False)
    if not expected:
        hypothesis.event("empty")
        hypothesis.assume(False)
    hypothesis.event("non-empty")
    assert list(rrule(**_rrule_kw(kw))) == expected


@pytest.mark.rrule
# Most rules have fewer occurrences until ``until`` than the drawn ``count``,
# so the assume() below discards most draws by design.
@settings(suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much])
@example(kw=PIN_RFC_7148, count=3)
@given(kw=yearday_rrule_kwargs(), count=st.integers(1, 20))
def test_rrule_matches_reference_yearday_count(kw, count):
    try:
        expected = expand(
            NAMES[kw["freq"]], kw["dtstart"],
            interval=kw["interval"], count=None,
            until=kw["dtstart"] + timedelta(days=1461),
            wkst=0 if kw["wkst"] is None else kw["wkst"],
            bymonth=kw["bymonth"], bymonthday=kw["bymonthday"],
            byweekday=kw["byweekday"], byhour=kw["byhour"],
            byminute=kw["byminute"], bysecond=kw["bysecond"],
            byyearday=kw["byyearday"],
        )
    except ValueError:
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
def test_yearday_pins_have_two_occurrences(name):
    assert len(_expected(PINS[name])) >= 2


@pytest.mark.rrule
@pytest.mark.parametrize("name", PINS)
def test_yearday_pin_depends_on_byyearday(name):
    kw = PINS[name]
    assert _expected(kw) != _expected(dict(kw, byyearday=None))


@pytest.mark.rrule
@pytest.mark.parametrize("kw", [
    pytest.param(_rule(datetime(2025, 1, 1, 9), datetime(2026, 12, 31, 9),
                       bymonth=[1], byyearday=[60]), id="january-yearday-60"),
    pytest.param(_rule(datetime(2021, 1, 1, 9), datetime(2022, 12, 31, 9),
                       byyearday=[366]), id="yearday-366"),
    pytest.param(_rule(datetime(2021, 1, 1, 9), datetime(2022, 12, 31, 9),
                       byyearday=[-366]), id="yearday--366"),
])
def test_rrule_empty_yearday_cases(kw):
    assert _expected(kw) == []
    assert list(rrule(**_rrule_kw(kw))) == []
