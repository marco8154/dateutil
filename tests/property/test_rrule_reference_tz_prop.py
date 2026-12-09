"""Oracle test for claim R-10 (a): ``rrule`` with an IANA zone equals ``expand_tz``.

Compares wall times and UTC instants of ``rrule`` against the independent
reference ``expand_tz`` for rules whose ``dtstart`` carries an IANA zone,
across DST transitions. Rules whose occurrences collapse onto the same UTC
instant (claim R-10 (b)) are excluded here; they are covered by the instant
order test.

The strategy is an adaptation of ``wide_rrule_kwargs()`` from
``test_rrule_reference_wide_prop.py``: ``freq`` is one of YEARLY/MONTHLY/
WEEKLY/DAILY, ``byweekday`` is purely plain or purely ordinal, and the
by-hour/minute/second filters are anchored at ``dtstart``. ``dtstart`` is a
naive wall time drawn close to a transition of its zone, rounded to whole
minutes and required to exist (fold 0). ``until`` is an inclusive UTC instant
``dtstart`` + 0..400 days.
"""

from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest
from hypothesis import assume, example, given, event
from hypothesis import strategies as st

from dateutil import tz
from dateutil.rrule import DAILY, MONTHLY, WEEKLY, YEARLY, rrule, weekday

from rrule_reference import expand_tz, wall_time_exists
from strategies_tz import wall_times_near_transitions
from tests._common import TZ_SOURCES, tz_source_context, tz_source_skip_reason


def _skip_unavailable(source):
    reason = tz_source_skip_reason(source)
    if reason is not None:
        pytest.skip(reason)

UTC = timezone.utc

KEYS = ("America/New_York", "Europe/Berlin", "Australia/Lord_Howe",
        "America/Sao_Paulo", "America/St_Johns", "Asia/Kolkata")

FREQ_NAMES = {DAILY: "DAILY", MONTHLY: "MONTHLY", WEEKLY: "WEEKLY",
              YEARLY: "YEARLY"}


def _with_extras(draw, anchor, domain, max_extra):
    """``None`` or a sorted list holding *anchor* plus 0-*max_extra* others."""
    if not draw(st.booleans()):
        return None
    extra = draw(st.lists(domain.filter(lambda v: v != anchor), max_size=max_extra,
                          unique=True))
    return sorted((anchor, *extra), key=lambda v: (v if isinstance(v, tuple)
                                                   else (v, 0)))


def _ordinal_terms(max_n):
    return st.tuples(
        st.integers(0, 6),
        st.integers(1, max_n).flatmap(lambda n: st.sampled_from([n, -n])),
    )


def _ordinal_anchor(dtstart, yearly_scope):
    """The ``(weekday, n)`` term that selects ``dtstart`` in its month/year."""
    import calendar  # local import to keep the top imports tidy
    if yearly_scope:
        start = date(dtstart.year, 1, 1)
        length = 366 if calendar.isleap(dtstart.year) else 365
    else:
        start = date(dtstart.year, dtstart.month, 1)
        length = calendar.monthrange(dtstart.year, dtstart.month)[1]
    index = (dtstart.date() - start).days
    return dtstart.weekday(), index // 7 + 1


@st.composite
def tz_rrule_kwargs(draw):
    freq = draw(st.sampled_from(list(FREQ_NAMES)))
    key = draw(st.sampled_from(KEYS))
    zone_kind = draw(st.sampled_from(["zoneinfo", "gettz"]))
    wall = draw(wall_times_near_transitions(key)).replace(fold=0,
                                                          microsecond=0)
    if wall.second >= 30:
        wall = (wall + timedelta(minutes=1)).replace(second=0, microsecond=0)
    else:
        wall = wall.replace(second=0, microsecond=0)
    kw = {
        "freq": freq,
        "key": key,
        "zone_kind": zone_kind,
        "dtstart": wall,
        "d": draw(st.integers(0, 400)),
        "interval": draw(st.integers(1, 4)),
        "wkst": draw(st.none() | st.integers(0, 6)),
        "byhour": _with_extras(draw, wall.hour, st.integers(0, 23), 2),
        "byminute": _with_extras(draw, wall.minute,
                                 st.sampled_from([0, 15, 30, 45]), 1),
        "bysecond": draw(st.none() | st.just([0])),
    }
    if freq in (DAILY, WEEKLY):
        # Ordinal BYDAY is not valid for DAILY/WEEKLY (RFC 5545 3.3.10).
        kw["byweekday"] = _with_extras(draw, wall.weekday(), st.integers(0, 6),
                                       2)
    elif draw(st.booleans()):
        kw["byweekday"] = _with_extras(draw, wall.weekday(), st.integers(0, 6),
                                       2)
    else:
        kw["byweekday"] = _with_extras(draw,
                                       _ordinal_anchor(wall, freq == YEARLY),
                                       _ordinal_terms(53 if freq == YEARLY
                                                     else 5), 2)
    return kw


def _parts(kw):
    """Keyword arguments for ``expand``/``rrule`` from a generated kw dict."""
    wkst = 0 if kw["wkst"] is None else kw["wkst"]
    return {
        "interval": kw["interval"],
        "wkst": wkst,
        "byweekday": kw["byweekday"],
        "byhour": kw["byhour"],
        "byminute": kw["byminute"],
        "bysecond": kw["bysecond"],
    }


def _rrule_parts(kw):
    parts = _parts(kw)
    if parts["byweekday"] is not None:
        parts["byweekday"] = [weekday(*term) if isinstance(term, tuple)
                              else term for term in parts["byweekday"]]
    return parts


def _gap_candidate_after_until(exp, until, byhour, byminute, bysecond, dtstart):
    """True if, on a date of *exp*, a wall-clock candidate earlier than that
    date's last occurrence maps (fold=0) to an instant after UNTIL, so rrule
    stops at ``res > until`` in ``_iter`` before that occurrence
    (docs/reports/r10-gap-candidate-before-dtstart.md)."""
    hours = sorted(byhour) if byhour else [dtstart.hour]
    minutes = sorted(byminute) if byminute else [dtstart.minute]
    seconds = sorted(bysecond) if bysecond else [dtstart.second]
    zone = exp[0].tzinfo if exp else dtstart.tzinfo
    last = {}
    for d in exp:
        wall = d.replace(tzinfo=None)
        last[wall.date()] = max(last.get(wall.date(), wall), wall)
    for day, latest in last.items():
        for hour in hours:
            for minute in minutes:
                for second in seconds:
                    cand = datetime.combine(day, time(hour, minute, second))
                    if (cand < latest and
                            cand.replace(tzinfo=zone, fold=0).astimezone(UTC)
                            > until):
                        return True
    return False


# ---------------------------------------------------------------------------
# Pinned cases from the lead (docs/claims.md R-10). Each crosses a transition,
# is non-empty, collides on no instant and is not excluded by
# _gap_candidate_after_until, so all five are really compared.
# ---------------------------------------------------------------------------

PIN_DAILY_NY_GAP = {
    "freq": DAILY, "key": "America/New_York", "zone_kind": "zoneinfo",
    "dtstart": datetime(2007, 3, 10, 2, 30),
    "d": 0, "interval": 1, "wkst": 0,
    "byhour": None, "byminute": None, "bysecond": None,
    "byweekday": None,
    "until": datetime(2007, 3, 12, 7, 0, tzinfo=UTC),
}
# 2007-11-04 01:30 is ambiguous (fall back): fold 0 keeps EDT, the same instant
# as 2007-11-03 01:30 EDT but one day later, so no two instants coincide.
PIN_DAILY_NY_FOLD = {
    "freq": DAILY, "key": "America/New_York", "zone_kind": "zoneinfo",
    "dtstart": datetime(2007, 11, 3, 1, 30),
    "d": 0, "interval": 1, "wkst": 0,
    "byhour": None, "byminute": None, "bysecond": None,
    "byweekday": None,
    "until": datetime(2007, 11, 4, 5, 30, tzinfo=UTC),
}
# Australia/Lord_Howe springs forward 2023-10-01 from 02:00 to 02:30 (30 min).
PIN_DAILY_LH_GAP30 = {
    "freq": DAILY, "key": "Australia/Lord_Howe", "zone_kind": "zoneinfo",
    "dtstart": datetime(2023, 9, 30, 2, 15),
    "d": 0, "interval": 1, "wkst": 0,
    "byhour": None, "byminute": None, "bysecond": None,
    "byweekday": None,
    "until": datetime(2023, 10, 2, 0, 0, tzinfo=UTC),
}
# America/Sao_Paulo sprang forward at midnight 2018-11-04; 00:30 is in the gap.
PIN_DAILY_SP_MIDNIGHT = {
    "freq": DAILY, "key": "America/Sao_Paulo", "zone_kind": "zoneinfo",
    "dtstart": datetime(2018, 11, 3, 0, 30),
    "d": 0, "interval": 1, "wkst": 0,
    "byhour": None, "byminute": None, "bysecond": None,
    "byweekday": None,
    "until": datetime(2018, 11, 6, 0, 0, tzinfo=UTC),
}
# Europe/Berlin springs forward 2023-03-26; 2023-03-26 02:30 is in the gap.
PIN_MONTHLY_BERLIN_LAST_SUN = {
    "freq": MONTHLY, "key": "Europe/Berlin", "zone_kind": "zoneinfo",
    "dtstart": datetime(2023, 1, 29, 2, 30),
    "d": 0, "interval": 1, "wkst": 0,
    "byhour": None, "byminute": None, "bysecond": None,
    "byweekday": [(6, -1)],
    "until": datetime(2023, 4, 30, 12, 0, tzinfo=UTC),
}

PINS = {
    "daily_ny_gap": PIN_DAILY_NY_GAP,
    "daily_ny_fold": PIN_DAILY_NY_FOLD,
    "daily_lh_gap30": PIN_DAILY_LH_GAP30,
    "daily_sp_midnight": PIN_DAILY_SP_MIDNIGHT,
    "monthly_berlin_last_sun": PIN_MONTHLY_BERLIN_LAST_SUN,
}

# COUNT-bounded pins whose occurrences include a gap wall time, which counts
# towards COUNT (ruling point (2) of docs/claims.md R-10). The zone kind is
# parametrized by the test.
COUNT_PINS = {
    # 2007-03-11 02:30 is in the gap: 03-09T07:30Z, 03-10T07:30Z,
    # 03-11T07:30Z, 03-12T06:30Z.
    "count_ny_gap": {
        "freq": DAILY, "key": "America/New_York",
        "dtstart": datetime(2007, 3, 9, 2, 30),
        "d": 0, "interval": 1, "wkst": 0,
        "byhour": None, "byminute": None, "bysecond": None,
        "byweekday": None,
        "count": 4,
    },
    # Gap 2023-10-01 02:00-02:30; 2023-10-01 02:15 keeps +10:30:
    # 2023-09-29T15:45Z, 2023-09-30T15:45Z, 2023-10-01T15:15Z.
    "count_lh_gap30": {
        "freq": DAILY, "key": "Australia/Lord_Howe",
        "dtstart": datetime(2023, 9, 30, 2, 15),
        "d": 0, "interval": 1, "wkst": 0,
        "byhour": None, "byminute": None, "bysecond": None,
        "byweekday": None,
        "count": 3,
    },
}


def _expand(kw, until):
    return expand_tz(FREQ_NAMES[kw["freq"]], kw["dtstart"].replace(
        tzinfo=ZoneInfo.no_cache(kw["key"])), until=until, **_parts(kw))


@pytest.mark.rrule
@pytest.mark.parametrize("source", TZ_SOURCES)
@example(kw=PIN_DAILY_NY_GAP)
@example(kw=PIN_DAILY_NY_FOLD)
@example(kw=PIN_DAILY_LH_GAP30)
@example(kw=PIN_DAILY_SP_MIDNIGHT)
@example(kw=PIN_MONTHLY_BERLIN_LAST_SUN)
@given(kw=tz_rrule_kwargs())
def test_rrule_matches_reference_tz(source, kw):
    """R-10 (a): rrule matches expand_tz in wall time and UTC instant."""
    _skip_unavailable(source)
    with tz_source_context(source):
        key = kw["key"]
        zone_ref = ZoneInfo.no_cache(key)
        zone_rrule = zone_ref if kw["zone_kind"] == "zoneinfo" else tz.gettz(key)
        event("zoneinfo" if kw["zone_kind"] == "zoneinfo" else "gettz")
        dtstart = kw["dtstart"].replace(tzinfo=zone_ref)
        if not wall_time_exists(kw["dtstart"], zone_ref):
            assume(False)
        until = kw.get("until")
        if until is None:
            until = dtstart.astimezone(UTC) + timedelta(days=kw["d"])
        dtstart_rrule = kw["dtstart"].replace(tzinfo=zone_rrule)
        try:
            exp = _expand(kw, until)
        except ValueError:
            assume(False)
        if not exp:
            event("empty")
            assume(False)
        if _gap_candidate_after_until(exp, until, kw["byhour"], kw["byminute"],
                                      kw["bysecond"], dtstart):
            assume(False)
        instants = [d.astimezone(UTC) for d in exp]
        if len(instants) != len(set(instants)):
            event("collision")
            assume(False)
        walls = [d.replace(tzinfo=None) for d in exp]
        if any(not wall_time_exists(w, zone_ref) for w in walls):
            event("gap")
        if any(wall_time_exists(w, zone_ref) and
               w.replace(tzinfo=zone_ref, fold=0).astimezone(UTC) !=
               w.replace(tzinfo=zone_ref, fold=1).astimezone(UTC)
               for w in walls):
            event("fold")
        event("compared")
        got = list(rrule(kw["freq"], dtstart=dtstart_rrule, until=until,
                         **_rrule_parts(kw)))
        assert [d.replace(tzinfo=None) for d in got] == walls
        assert [d.astimezone(UTC) for d in got] == instants


@pytest.mark.rrule
@pytest.mark.parametrize("source", TZ_SOURCES)
@given(kw=tz_rrule_kwargs(), data=st.data())
def test_rrule_matches_reference_tz_count(source, kw, data):
    """R-10 (a) with COUNT: rrule matches expand_tz cut off at *count*."""
    _skip_unavailable(source)
    with tz_source_context(source):
        key = kw["key"]
        zone_ref = ZoneInfo.no_cache(key)
        zone_rrule = zone_ref if kw["zone_kind"] == "zoneinfo" else tz.gettz(key)
        event("zoneinfo" if kw["zone_kind"] == "zoneinfo" else "gettz")
        dtstart = kw["dtstart"].replace(tzinfo=zone_ref)
        if not wall_time_exists(kw["dtstart"], zone_ref):
            assume(False)
        count = data.draw(st.integers(1, 20), label="count")
        dtstart_rrule = kw["dtstart"].replace(tzinfo=zone_rrule)
        try:
            exp = expand_tz(FREQ_NAMES[kw["freq"]], dtstart, count=count,
                            **_parts(kw))
        except ValueError:
            assume(False)
        if not exp:
            event("empty")
            assume(False)
        instants = [d.astimezone(UTC) for d in exp]
        if len(instants) != len(set(instants)):
            event("collision")
            assume(False)
        walls = [d.replace(tzinfo=None) for d in exp]
        if any(not wall_time_exists(w, zone_ref) for w in walls):
            event("gap")
        if any(wall_time_exists(w, zone_ref) and
               w.replace(tzinfo=zone_ref, fold=0).astimezone(UTC) !=
               w.replace(tzinfo=zone_ref, fold=1).astimezone(UTC)
               for w in walls):
            event("fold")
        event("compared")
        got = list(rrule(kw["freq"], dtstart=dtstart_rrule, count=count,
                         **_rrule_parts(kw)))
        assert [d.replace(tzinfo=None) for d in got] == walls
        assert [d.astimezone(UTC) for d in got] == instants


def _expand_count(kw):
    return expand_tz(FREQ_NAMES[kw["freq"]], kw["dtstart"].replace(
        tzinfo=ZoneInfo.no_cache(kw["key"])), count=kw["count"], **_parts(kw))


@pytest.mark.rrule
@pytest.mark.parametrize("zone_factory", [ZoneInfo.no_cache, tz.gettz],
                         ids=["zoneinfo", "gettz"])
@pytest.mark.parametrize("name", COUNT_PINS)
@pytest.mark.parametrize("source", TZ_SOURCES)
def test_rrule_matches_reference_tz_count_pins(source, name, zone_factory):
    """R-10 (a) with COUNT: a gap wall time counts in rrule as in expand_tz."""
    _skip_unavailable(source)
    with tz_source_context(source):
        kw = COUNT_PINS[name]
        exp = _expand_count(kw)
        walls = [d.replace(tzinfo=None) for d in exp]
        instants = [d.astimezone(UTC) for d in exp]
        dtstart_rrule = kw["dtstart"].replace(tzinfo=zone_factory(kw["key"]))
        got = list(rrule(kw["freq"], dtstart=dtstart_rrule, count=kw["count"],
                         **_rrule_parts(kw)))
        assert [d.replace(tzinfo=None) for d in got] == walls
        assert [d.astimezone(UTC) for d in got] == instants


@pytest.mark.rrule
@pytest.mark.parametrize("name", COUNT_PINS)
def test_count_pins_hit_a_gap(name):
    """Every COUNT pin has *count* distinct instants, one on a gap wall time."""
    kw = COUNT_PINS[name]
    zone = ZoneInfo.no_cache(kw["key"])
    exp = _expand_count(kw)
    assert len(exp) == kw["count"]
    assert any(not wall_time_exists(d.replace(tzinfo=None), zone) for d in exp)
    instants = [d.astimezone(UTC) for d in exp]
    assert len(instants) == len(set(instants))


@pytest.mark.rrule
@pytest.mark.parametrize("name", PINS)
def test_pins_cross_a_transition(name):
    """Every pinned rule really crosses a transition (gap or fold)."""
    kw = PINS[name]
    zone = ZoneInfo.no_cache(kw["key"])
    dtstart = kw["dtstart"].replace(tzinfo=zone)
    exp = expand_tz(FREQ_NAMES[kw["freq"]], dtstart, until=kw["until"],
                    **_parts(kw))
    assert len(exp) >= 2
    walls = [d.replace(tzinfo=None) for d in exp]
    assert any(
        not wall_time_exists(w, zone)
        or (wall_time_exists(w, zone) and
            w.replace(tzinfo=zone, fold=0).astimezone(UTC) !=
            w.replace(tzinfo=zone, fold=1).astimezone(UTC))
        for w in walls)


# Rules where an earlier wall candidate maps (fold=0) after UNTIL ahead of a
# valid occurrence: (wall dtstart, byhour, byminute, days from dtstart to UNTIL).
GAP_CANDIDATE_CASES = [
    # Lord_Howe springs forward on 1981-03-01 (offset changes at 00:00 UTC).
    # 00:15 on DTSTART's day maps after UNTIL; 00:30 (== UNTIL) is lost.
    pytest.param(datetime(1981, 3, 1, 0, 30), [0], [15, 30], 0,
                 id="dtstart_day_1981"),
    # Lord_Howe gap 2024-10-06 02:00-02:30: 02:15 that day maps to 15:45Z,
    # after UNTIL 15:30Z; 02:30 (== UNTIL) is lost.
    pytest.param(datetime(2024, 10, 5, 2, 0), [2], [15, 30], 1,
                 id="mid_window_2024"),
]


def _gap_case(wall, days):
    zone = ZoneInfo.no_cache("Australia/Lord_Howe")
    return zone, wall.replace(tzinfo=zone).astimezone(UTC) + timedelta(days=days)


@pytest.mark.rrule
@pytest.mark.xfail(
    strict=True,
    reason=("docs/reports/r10-gap-candidate-before-dtstart.md; upstream "
            "dateutil/dateutil#1425, PR #1573"),
)
@pytest.mark.parametrize("wall, byhour, byminute, days", GAP_CANDIDATE_CASES)
@pytest.mark.parametrize("zone_factory", [ZoneInfo.no_cache, tz.gettz])
def test_until_gap_candidate_before_dtstart(zone_factory, wall, byhour,
                                            byminute, days):
    # rrule stops at ``res > until`` in ``_iter`` on the earlier wall
    # candidate; expand_tz keeps the later one (instant == UNTIL, inclusive).
    zone, until = _gap_case(wall, days)
    exp = expand_tz("DAILY", wall.replace(tzinfo=zone), until=until,
                    byhour=byhour, byminute=byminute)
    got = list(rrule(DAILY, dtstart=wall.replace(
        tzinfo=zone_factory("Australia/Lord_Howe")), until=until,
        byhour=byhour, byminute=byminute))
    assert [d.astimezone(UTC) for d in got] == [d.astimezone(UTC) for d in exp]


@pytest.mark.rrule
def test_gap_candidate_exclusion_scope():
    """The exclusion hits both finding cases and none of the PINS."""
    for case in GAP_CANDIDATE_CASES:
        wall, byhour, byminute, days = case.values
        zone, until = _gap_case(wall, days)
        dtstart = wall.replace(tzinfo=zone)
        exp = expand_tz("DAILY", dtstart, until=until, byhour=byhour,
                        byminute=byminute)
        assert _gap_candidate_after_until(exp, until, byhour, byminute, None,
                                          dtstart), case.id
    for name, kw in PINS.items():
        exp = _expand(kw, kw["until"])
        dtstart = kw["dtstart"].replace(tzinfo=ZoneInfo.no_cache(kw["key"]))
        assert not _gap_candidate_after_until(
            exp, kw["until"], kw["byhour"], kw["byminute"], kw["bysecond"],
            dtstart), name
