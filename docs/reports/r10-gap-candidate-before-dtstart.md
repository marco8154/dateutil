# `rrule` with a zone loses an occurrence when a wall-clock candidate maps after UNTIL

**Status:** not submitted: known upstream as dateutil/dateutil#1425 with PR #1573 (duplicate search 2026-12-09 by the visionary, message 181).

With `FREQ=DAILY` (or `WEEKLY`), a `dtstart` in an IANA zone and `BYHOUR`/`BYMINUTE` that produce several wall-clock candidates on a day whose candidates straddle a DST gap, `rrule` can lose a valid occurrence. `rrule` iterates the wall-clock candidates in ascending local time and compares each one, as an instant, against `UNTIL` (`src/dateutil/rrule.py`, the check `until and res > until` in `_iter`). Because a DST transition changes the UTC offset between two wall-clock candidates, an **earlier** wall-clock candidate can map to a **later** instant than `UNTIL`. `rrule` then stops there and never reaches a later wall-clock candidate whose instant is still at or before `UNTIL`. The occurrence is lost.

The reference `expand_tz` expands the wall clock and filters by instant, so it keeps every occurrence whose instant is at or before `UNTIL` (UNTIL inclusive, RFC 5545 3.3.10 l. 2255-2258). The two disagree whenever such a "gap candidate" sits after `UNTIL` ahead of a valid occurrence. Same root as `docs/reports/r10b-gap-instant-order.md`: wall-clock order is not instant order around a DST transition.

## Claim

R-10 (a): for rules like R-7 (YEARLY/MONTHLY/WEEKLY/DAILY, plain or ordinal `byweekday`, no `bysetpos`/`byyearday`/`byweekno`) with `dtstart` in an IANA zone and `until` a UTC instant, `rrule` returns the same occurrences as `expand_tz` -- equal naive wall times in generation order and equal UTC instants, `until` inclusive.

## Reproducer

Needs only the standard library and `dateutil`; no project test code.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from dateutil import tz
from dateutil.rrule import DAILY, rrule

# Australia/Lord_Howe changes offset at 1981-03-01T00:00Z: wall times between
# 00:00 and 00:30 do not exist; the pre-gap offset is +10:00, the post-gap
# offset is +10:30.
until = datetime(1981, 3, 1, 0, 30,
                  tzinfo=ZoneInfo("Australia/Lord_Howe")).astimezone(timezone.utc)

for name, zone in [("ZoneInfo", ZoneInfo("Australia/Lord_Howe")),
                   ("tz.gettz", tz.gettz("Australia/Lord_Howe"))]:
    dtstart = datetime(1981, 3, 1, 0, 30, tzinfo=zone)
    a = list(rrule(DAILY, dtstart=dtstart, byhour=[0], byminute=[30],
                   until=until))
    b = list(rrule(DAILY, dtstart=dtstart, byhour=[0], byminute=[15, 30],
                   until=until))
    print(name, "UNTIL:", until)
    print(name, "A (byminute=[30]):", a)
    print(name, "B (byminute=[15, 30]):", b)
    print(name, "gap candidate 00:15:",
          datetime(1981, 3, 1, 0, 15, tzinfo=zone).astimezone(timezone.utc))
```

Output, verbatim:

```
ZoneInfo UNTIL: 1981-02-28 14:00:00+00:00
ZoneInfo A (byminute=[30]): [datetime.datetime(1981, 3, 1, 0, 30, tzinfo=zoneinfo.ZoneInfo(key='Australia/Lord_Howe'))]
ZoneInfo B (byminute=[15, 30]): []
ZoneInfo gap candidate 00:15: 1981-02-28 14:15:00+00:00
tz.gettz UNTIL: 1981-02-28 14:00:00+00:00
tz.gettz A (byminute=[30]): [datetime.datetime(1981, 3, 1, 0, 30, tzinfo=tzfile('/usr/share/zoneinfo/Australia/Lord_Howe'))]
tz.gettz B (byminute=[15, 30]): []
tz.gettz gap candidate 00:15: 1981-02-28 14:15:00+00:00
```

Rule A returns `dtstart` (its instant equals inclusive `UNTIL`); rule B, which
differs only in `byminute`, returns `[]` even though `dtstart` still matches
it: the earlier wall candidate `00:15` lies in the gap, keeps the pre-gap
offset and maps to `14:15Z`, after `UNTIL`. Run with Python 3.13.18
(main, Nov  5 2026, 07:59:38) [GCC 14.2.0], dateutil 4.0.0, tzdata 2026.6.

### Mid-window case

The same happens on a day inside the window, not only on `DTSTART`'s day.
Needs only the standard library and `dateutil`:

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from dateutil import tz
from dateutil.rrule import DAILY, rrule

# Australia/Lord_Howe springs forward 30 minutes at 2024-10-06T02:00 local
# time: the offset changes from +10:30 to +11:00; the gap day is one day
# after DTSTART, inside the UNTIL window.
until = datetime(2024, 10, 5, 15, 30, tzinfo=timezone.utc)

for name, zone in [("ZoneInfo", ZoneInfo("Australia/Lord_Howe")),
                   ("tz.gettz", tz.gettz("Australia/Lord_Howe"))]:
    dtstart = datetime(2024, 10, 5, 2, 0, tzinfo=zone)
    a = list(rrule(DAILY, dtstart=dtstart, byhour=[2], byminute=[30],
                   until=until))
    b = list(rrule(DAILY, dtstart=dtstart, byhour=[2], byminute=[15, 30],
                   until=until))
    print(name, "UNTIL:", until)
    print(name, "A (byminute=[30]):", a)
    print(name, "B (byminute=[15, 30]):", b)
    print(name, "gap candidate 02:15:",
          datetime(2024, 10, 6, 2, 15, tzinfo=zone).astimezone(timezone.utc))
```

Output, verbatim:

```
ZoneInfo UNTIL: 2024-10-05 15:30:00+00:00
ZoneInfo A (byminute=[30]): [datetime.datetime(2024, 10, 5, 2, 30, tzinfo=zoneinfo.ZoneInfo(key='Australia/Lord_Howe')), datetime.datetime(2024, 10, 6, 2, 30, tzinfo=zoneinfo.ZoneInfo(key='Australia/Lord_Howe'))]
ZoneInfo B (byminute=[15, 30]): [datetime.datetime(2024, 10, 5, 2, 15, tzinfo=zoneinfo.ZoneInfo(key='Australia/Lord_Howe')), datetime.datetime(2024, 10, 5, 2, 30, tzinfo=zoneinfo.ZoneInfo(key='Australia/Lord_Howe'))]
ZoneInfo gap candidate 02:15: 2024-10-05 15:45:00+00:00
tz.gettz UNTIL: 2024-10-05 15:30:00+00:00
tz.gettz A (byminute=[30]): [datetime.datetime(2024, 10, 5, 2, 30, tzinfo=tzfile('/usr/share/zoneinfo/Australia/Lord_Howe')), datetime.datetime(2024, 10, 6, 2, 30, tzinfo=tzfile('/usr/share/zoneinfo/Australia/Lord_Howe'))]
tz.gettz B (byminute=[15, 30]): [datetime.datetime(2024, 10, 5, 2, 15, tzinfo=tzfile('/usr/share/zoneinfo/Australia/Lord_Howe')), datetime.datetime(2024, 10, 5, 2, 30, tzinfo=tzfile('/usr/share/zoneinfo/Australia/Lord_Howe'))]
tz.gettz gap candidate 02:15: 2024-10-05 15:45:00+00:00
```

Rule A returns `2024-10-05 02:30` and `2024-10-06 02:30` (the latter's
instant `15:30Z` equals inclusive `UNTIL`); rule B ends with
`2024-10-05 02:30`: on `2024-10-06` the earlier wall candidate `02:15` lies
in the gap, keeps the pre-gap offset and maps to `15:45Z`, after `UNTIL`, so
`_iter` stops before reaching `02:30`.

## Expected versus actual

**Expected:** `rrule` returns `[1981-03-01 00:30+10:30]` (its instant `1981-02-28T14:00Z` equals inclusive `UNTIL`), matching `expand_tz`.

**Actual:** `rrule` returns `[]`. On `DTSTART`'s day the earlier wall candidate `00:15` maps to `1981-02-28T14:15Z`, after `UNTIL`, so `_iter` returns at `res > until` before it reaches `00:30`, whose instant equals `UNTIL`. With `UNTIL` one day later (`d=1`) both agree, because no candidate then maps after `UNTIL`. The same happens with `tz.gettz("Australia/Lord_Howe")` and with `ZoneInfo`.

Observed reach: we have not found a standalone loss for gaps of exactly 1 h with minute grids whose spacing divides the gap; there, the losses we have observed occur only together with duplicate instants (see `docs/reports/r10b-gap-instant-order.md`). Without duplicate instants we have observed a loss only where the gap is not a multiple of the grid, as here (Lord_Howe, 30-minute gap against a 15-minute candidate grid).

## Minimal reproducer

`tests/property/test_rrule_reference_tz_prop.py::test_until_gap_candidate_before_dtstart`, pinned over `ZoneInfo.no_cache` and `tz.gettz`, asserts the UTC instants of `rrule` and `expand_tz` agree for two cases: `dtstart_day_1981` (the case above, gap on `DTSTART`'s day) and `mid_window_2024` (the block "Mid-window case", gap on 2024-10-06 inside the window). It is a strict `xfail` (`docs/reports/r10-gap-candidate-before-dtstart.md`): all four parameterisations (two cases times two zone factories) fail (`x`), none passes (`X`).

Outputs:

- `d=0` (`UNTIL = 1981-02-28T14:00Z`): `expand_tz` keeps `00:30+10:30` (instant `== UNTIL`), `rrule` yields nothing.
- `d=1` (`UNTIL = 1981-03-01T14:00Z`): both return `00:30+10:30`, `00:15+10:30`, `00:30+10:30` on 1981-03-01/02.
- `UNTIL = 2024-10-05T15:30Z`: `expand_tz` keeps `2024-10-06 02:30+11:00` (instant `== UNTIL`), `rrule` ends with `2024-10-05 02:30`.

## Specification references

- RFC 5545 3.3.10, `docs/sources/rfc5545.txt` l. 2255-2258: `UNTIL` is inclusive.
- RFC 5545 3.3.10, l. 2388-2393 and Verified Errata 4271: missing wall times keep the offset before the gap (`fold=0`).
- `src/dateutil/rrule.py`, `_iter`: `until and res > until` stops the whole iteration at the first candidate after `UNTIL`.

## Duplicate search

Lead, cycles 284, 288 and 290 (web search without `gh`): no issue or pull request in dateutil/dateutil about a zone-aware `rrule` losing an occurrence before `UNTIL` at a DST gap, or about `Australia/Lord_Howe`. Related but different: #620 (naive `UNTIL` against an aware `DTSTART`, fixed in 2.7.1), #652, #102/#641 (pytz).

The visionary, 2026-12-09 (message 181), searched dateutil/dateutil issues and pull requests in all states ("until DST", "until gap", "Lord_Howe", "DST gap duplicate", "rrule DST duplicate", "rrule nonexistent time", "rrule DST transition", "rrule gap"). **Known upstream:** #1425 (open: `rrule` yields wall times inside a DST gap) and PR #1573 (open, "Fixes #1425": drops nonexistent local times before they consume COUNT or BYSETPOS; the only hit for "Lord_Howe"). Related, other cases: #1351 (SECONDLY at the end of DST), #1099 (HOURLY and `between` with tzlocal).

Lead check, cycle 372: every failing case of this report has a candidate with a nonexistent local time (`tz.datetime_exists` is false for it), so PR #1573 would drop it and the strict xfail would turn into XPASS. Note for the thread: #1425 and #1573 follow the original RFC 5545 text; Verified Erratum 4271 replaces it (nonexistent local times are interpreted as in 3.3.5, i.e. kept and counted). Under the erratum the fix is to order a day's occurrences by instant and drop repeated instants, which fixes these cases too and keeps other gap occurrences.

## Upstream reproduction

Both reproducers above give the same output on upstream `master` 261e2913961865300032cf30df1d59f4f0ff6f1a (2026-11-17), with `ZoneInfo` and `tz.gettz` (lead, cycle 291).

## Test

`tests/property/test_rrule_reference_tz_prop.py::test_until_gap_candidate_before_dtstart` (strict xfail, reason `docs/reports/r10-gap-candidate-before-dtstart.md`), parametrised over the two cases `dtstart_day_1981` and `mid_window_2024` and, for each, the zone factories `ZoneInfo.no_cache` and `tz.gettz`. The generator excludes this class via `_gap_candidate_after_until` so the hypothesis test does not hit it; the pinned test keeps the finding visible.
