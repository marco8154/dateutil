# `rrule` with a zone can repeat a UTC instant across a DST gap (claim R-10 (b))

**Status:** not submitted: known upstream as dateutil/dateutil#1425 with PR #1573 (duplicate search 2026-12-09 by the visionary, message 181).

With `FREQ=DAILY` (or `WEEKLY`), a `dtstart` in an IANA zone and `BYHOUR`/`BYMINUTE` that straddle a spring-forward gap, `rrule` produces two different wall times that map to the same UTC instant. The occurrences are therefore **not** strictly ascending as UTC instants and an instant occurs twice.

## Claim

R-10 (b): the occurrences of a rule whose `dtstart` carries a zone are strictly ascending as UTC instants, with no instant occurring twice. Verified-Errata 4271 and RFC 5545 3.3.5 interpret a nonexistent local time with the UTC offset before the gap (`fold=0`), so `02:15` and `03:15` on a spring-forward day can denote the same instant. `dateutil`'s behaviour follows that reading: nonexistent wall times are returned and counted. Its `rrule` docstring (`src/dateutil/rrule.py` l. 332-339) still quotes the 3.3.10 text from before the erratum ("Such recurrence instances MUST be ignored and MUST NOT be counted"), so behaviour and docstring disagree. Neither reading promises unique instants, which makes R-10 (b) an **expectation, not a documented contract**: a violation is a finding, not a breach of contract, and is reported as such.

## Reproducer

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from dateutil.rrule import DAILY, rrule

kw = dict(
    freq=DAILY,
    dtstart=datetime(2007, 3, 10, 2, 15, tzinfo=ZoneInfo("America/New_York")),
    byhour=[2, 3],
    byminute=[15, 30],
    count=8,
)
got = list(rrule(**kw))
instants = [d.astimezone(timezone.utc) for d in got]
print(instants)
# [2007-03-10 07:15:00+00:00, 2007-03-10 07:30:00+00:00,
#  2007-03-10 08:15:00+00:00, 2007-03-10 08:30:00+00:00,
#  2007-03-11 07:15:00+00:00, 2007-03-11 07:30:00+00:00,
#  2007-03-11 07:15:00+00:00, 2007-03-11 07:30:00+00:00]
```

`2007-03-11 02:15` and `02:30` do not exist (America/New_York springs forward at 02:00 to 03:00 EDT). With `fold=0` they keep the pre-gap offset (-05:00), i.e. 07:15Z and 07:30Z, which equals `03:15` and `03:30` EDT. The sequence of instants is `07:15Z, 07:30Z, 07:15Z, 07:30Z`: not ascending, `07:15Z` and `07:30Z` each appear twice.

## Expected versus actual

**Expected (R-10 (b) expectation):** the UTC instants are strictly ascending and each instant occurs at most once.

**Actual:** the instants repeat across the gap (`07:15Z`, `07:30Z`, then again `07:15Z`, `07:30Z`), so the sequence is not strictly ascending. The same happens with `tz.gettz("America/New_York")` and with `Europe/Berlin` on 2024-03-31 (`dtstart` 2024-03-30 02:00, `byhour=[2, 3]`, `byminute=[0, 30]`, `count=8`), where `02:00`/`02:30` CET and `03:00`/`03:30` CEST both map to `01:00Z`/`01:30Z`.

## Specification references

- RFC 5545 3.3.5, `docs/sources/rfc5545.txt` l. 1889-1899: a local time that occurs more than once refers to the first occurrence; a local time that does not occur (spring forward) is interpreted using the UTC offset before the gap. Example: `20070311T023000` America/New_York indicates 3:30 A.M. EDT, one hour after 1:30 A.M. EST.
- RFC 5545 3.3.10, `docs/sources/rfc5545.txt` l. 2382-2386 (replaced by Verified Errata 4271): originally required nonexistent local times to be ignored and not counted.
- Verified Errata 4271 (3.3.10), `docs/sources/rfc5545-errata.md`: nonexistent local times are handled as specified in Section 3.3.5 instead of being ignored. Major clients (Calendar.app, Google Calendar) behave the same way.

## Duplicate search (lead, cycles 279 and 290, web search without `gh`)

No issue or pull request in dateutil/dateutil about repeated instants across a DST gap was found. Related: #88, #102, #275 (the search result shows a maintainer comment that rules with a zone are hardly supported; check its wording before sending). Outside dateutil: allenporter/ical#770 (`rruleset` orders by wall time and ignores `fold` at fall-back; another project).

The visionary, 2026-12-09 (message 181), searched dateutil/dateutil issues and pull requests in all states ("until DST", "until gap", "Lord_Howe", "DST gap duplicate", "rrule DST duplicate", "rrule nonexistent time", "rrule DST transition", "rrule gap"). **Known upstream:** #1425 (open: `rrule` yields wall times inside a DST gap) and PR #1573 (open, "Fixes #1425": drops nonexistent local times before they consume COUNT or BYSETPOS; the only hit for "Lord_Howe"). Related, other cases: #1351 (SECONDLY at the end of DST), #1099 (HOURLY and `between` with tzlocal).

Lead check, cycle 372: every failing case of this report has a candidate with a nonexistent local time (`tz.datetime_exists` is false for it), so PR #1573 would drop it and the strict xfail would turn into XPASS. Note for the thread: #1425 and #1573 follow the original RFC 5545 text; Verified Erratum 4271 replaces it (nonexistent local times are interpreted as in 3.3.5, i.e. kept and counted). Under the erratum the fix is to order a day's occurrences by instant and drop repeated instants, which fixes these cases too and keeps other gap occurrences.

## Upstream reproduction

The reproducer above gives the same output on upstream `master` 261e2913961865300032cf30df1d59f4f0ff6f1a (2026-11-17) (lead, cycle 291).

## Docstring

The docstring quote of RFC 5545 3.3.10 (l. 332-339) predates Verified Errata 4271. Whether upstream wants the docstring updated to the erratum or the behaviour changed is their decision; this draft only states the disagreement.

## Test

`tests/property/test_rrule_tz_instant_order_prop.py::test_rrule_tz_gap_instants_ascending`
(strict xfail, reason `docs/reports/r10b-gap-instant-order.md`), parametrised over the three fixed cases above; `test_gap_cases_hit_a_gap` asserts each fixed case really contains a nonexistent wall time. The hypothesis test `test_rrule_tz_instants_ascending_without_gap` asserts strict ascent whenever no generated occurrence falls in a gap. The xfail stays strict so a fix shows up as XPASS.
