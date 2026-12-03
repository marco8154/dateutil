# Issue draft: zone-aware `rrule` orders a day's occurrences by wall time, not by instant (claim R-10 (a)/(b))

**Status:** draft, not approved. Combines `r10-gap-candidate-before-dtstart.md` and `r10b-gap-instant-order.md` into one upstream issue, pending the visionary's approval (message 181). Before posting: `gh` search in all states ("until DST", "until gap", "Lord_Howe", "DST gap duplicate"). A human posts it.

---

**Title:** `rrule` with a zone-aware `dtstart` repeats instants and can drop an occurrence before `until` at a DST gap

With a zone-aware `dtstart` and several `byhour`/`byminute` candidates per day, `rrule` emits each day's candidates in wall-clock order. Around a spring-forward gap, wall-clock order is not instant order: a nonexistent wall time keeps the pre-gap offset (RFC 5545 3.3.5, Errata 4271), so it can map to the same instant as a later wall time, or to an instant after a later one. Two consequences:

1. **Repeated instants:** the occurrences are not strictly ascending; an instant occurs twice.
2. **Lost occurrence:** `_iter` stops at the first candidate with `res > until`. If an earlier wall-clock candidate in the gap maps after `until`, a later candidate whose instant is still `<= until` (inclusive, RFC 5545 3.3.10) is never returned.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from dateutil.rrule import DAILY, rrule

# 1. Repeated instants across a spring-forward gap
ny = ZoneInfo("America/New_York")
got = rrule(DAILY, dtstart=datetime(2007, 3, 10, 2, 15, tzinfo=ny),
            byhour=[2, 3], byminute=[15, 30], count=8)
print([d.astimezone(timezone.utc).strftime("%m-%d %H:%MZ") for d in got])

# 2. Lost occurrence before UNTIL (Lord_Howe has a 30-minute gap)
lh = ZoneInfo("Australia/Lord_Howe")
until = datetime(2024, 10, 5, 15, 30, tzinfo=timezone.utc)
for byminute in ([30], [15, 30]):
    got = rrule(DAILY, dtstart=datetime(2024, 10, 5, 2, 0, tzinfo=lh),
                byhour=[2], byminute=byminute, until=until)
    print(byminute, [d.isoformat() for d in got])
```

Output:

```
['03-10 07:15Z', '03-10 07:30Z', '03-10 08:15Z', '03-10 08:30Z', '03-11 07:15Z', '03-11 07:30Z', '03-11 07:15Z', '03-11 07:30Z']
[30] ['2024-10-05T02:30:00+10:30', '2024-10-06T02:30:00+11:00']
[15, 30] ['2024-10-05T02:15:00+10:30', '2024-10-05T02:30:00+10:30']
```

**Expected:** (1) strictly ascending instants without repeats; (2) with `byminute=[15, 30]` also `2024-10-06T02:30+11:00` (= 15:30Z = `until`), since it matches the rule just as with `byminute=[30]`. On 2024-10-06, `02:15` lies in the gap and maps to 15:45Z, after `until`, so iteration stops before `02:30`.

Same behaviour with `tz.gettz(...)` instead of `ZoneInfo`, and with `Europe/Berlin` for case 1. dateutil `master` 261e291 (2026-11-17), Python 3.13.

<details>
<summary>Background</summary>

- The `rrule` docstring (`src/dateutil/rrule.py` l. 332-339) quotes RFC 5545 3.3.10 before Verified Errata 4271 ("MUST be ignored and MUST NOT be counted"); the behaviour follows the erratum (gap times are returned and counted). Whether the docstring or the behaviour should change is your call.
- Neither reading of the RFC promises unique instants, so case 1 is an expectation rather than a documented contract. Case 2 contradicts the inclusive `UNTIL` of 3.3.10.
- A possible fix for both: order each day's candidates by instant and drop repeated instants before the `until`/`count` checks.
- Related, different causes: #620 (naive `until`, fixed in 2.7.1), #88, #102, #275, #641, #652. Outside dateutil: allenporter/ical#770.

</details>
