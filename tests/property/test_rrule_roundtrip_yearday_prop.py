"""Property test for claim R-4 with BYYEARDAY, BYWEEKNO and BYSETPOS:
``rrulestr(str(r))`` yields the same occurrences as ``r``
(``docs/claims.md``).

``strategies_rrule.rrule_kwargs`` draws none of these rule parts (claim R-5,
review M3 F4), so this file draws its own YEARLY rules. Rules end with
``until`` (up to four years, so a leap year is included); the COUNT variant
only uses rules whose ``until`` variant is non-empty, because ``rrule`` with
COUNT on an empty rule searches up to year 9999.
"""
from datetime import datetime, timedelta

import pytest
from hypothesis import assume, event, example, given, strategies as st

from dateutil.rrule import YEARLY, rrule, rrulestr


def _nonzero(limit):
    return st.integers(min_value=1, max_value=limit) | st.integers(
        min_value=-limit, max_value=-1
    )


@st.composite
def yearday_weekno_kwargs(draw):
    dtstart = draw(
        st.datetimes(datetime(1900, 1, 1), datetime(2090, 1, 1))
    ).replace(microsecond=0)
    kw = {
        "freq": YEARLY,
        "dtstart": dtstart,
        "interval": draw(st.integers(min_value=1, max_value=3)),
        "wkst": draw(st.none() | st.integers(min_value=0, max_value=6)),
        "byyearday": None,
        "byweekno": None,
    }
    if draw(st.booleans()):
        kw["byyearday"] = draw(
            st.lists(_nonzero(366), min_size=1, max_size=3, unique=True)
        )
    else:
        kw["byweekno"] = draw(
            st.lists(_nonzero(53), min_size=1, max_size=3, unique=True)
        )
    kw["byweekday"] = draw(
        st.none()
        | st.lists(
            st.integers(min_value=0, max_value=6),
            min_size=1, max_size=3, unique=True,
        )
    )
    kw["bysetpos"] = draw(
        st.none() | st.lists(_nonzero(3), min_size=1, max_size=2, unique=True)
    )
    days = draw(st.integers(min_value=0, max_value=1461))
    kw["until"] = dtstart + timedelta(days=days)
    return kw


def _assert_roundtrip(kw):
    r = rrule(**kw)
    r2 = rrulestr(str(r))
    assert list(r2) == list(r)


@pytest.mark.rrule
@pytest.mark.rrulestr
@example(
    kw={
        "freq": YEARLY,
        "dtstart": datetime(2020, 3, 3, 9, 30, 0),
        "interval": 1,
        "wkst": None,
        "byyearday": [-1, 60],
        "byweekno": None,
        "byweekday": None,
        "bysetpos": None,
        "until": datetime(2023, 3, 3),
    }
)
@example(
    kw={
        "freq": YEARLY,
        "dtstart": datetime(2019, 6, 1, 8, 0, 0),
        "interval": 1,
        "wkst": 6,
        "byyearday": None,
        "byweekno": [53],
        "byweekday": None,
        "bysetpos": None,
        "until": datetime(2023, 6, 1),
    }
)
@example(
    kw={
        "freq": YEARLY,
        "dtstart": datetime(2021, 1, 1, 12, 0, 0),
        "interval": 2,
        "wkst": None,
        "byyearday": None,
        "byweekno": [1, -1],
        "byweekday": [0, 4],
        "bysetpos": [-1],
        "until": datetime(2024, 12, 31),
    }
)
@given(kw=yearday_weekno_kwargs())
def test_str_roundtrip_yearday_weekno(kw):
    event("non-empty" if list(rrule(**kw)) else "empty")
    _assert_roundtrip(kw)


@pytest.mark.rrule
@pytest.mark.rrulestr
@given(data=st.data())
def test_str_roundtrip_yearday_weekno_count(data):
    kw = data.draw(yearday_weekno_kwargs())
    occurrences = list(rrule(**kw))
    assume(occurrences)
    n = data.draw(st.integers(min_value=1, max_value=len(occurrences)))
    kw_count = {key: value for key, value in kw.items() if key != "until"}
    kw_count["count"] = n
    _assert_roundtrip(kw_count)
