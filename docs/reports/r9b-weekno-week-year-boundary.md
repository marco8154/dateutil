# `rrule` with BYWEEKNO ±52 or ±53 near a week-year boundary

**Status:** draft, not submitted; known upstream: cases B and C are fixed by
open PR #1537, case A is named there as not fixed (`# TODO: Check -numweeks
for next year.`, `rrule.py:1197`).

With `FREQ=YEARLY`, the week of a day at the start or the end of a calendar
year belongs to the neighbouring week-year. For `BYWEEKNO` values of ±52 or
±53 `rrule` numbers those days by the calendar year instead of by their own
week-year, so it drops days in week 1 of the next week-year and marks (or
misses) days in the last week of the previous week-year.

**Reproducer**

```python
from datetime import datetime
from dateutil.rrule import YEARLY, MO, SA, rrule

# A: 2025 has 52 ISO weeks, so Monday 2024-12-30 is week 1 = week -52 of 2025.
print(list(rrule(YEARLY, dtstart=datetime(2024, 1, 1, 9),
                 until=datetime(2027, 12, 31, 9), byweekno=[-52],
                 byweekday=[MO])))
# 2024-01-01, 2026-01-05, 2027-01-04

# B: 1909 has 52 ISO weeks, so Saturday 1910-01-01 is week 52 of 1909.
print(list(rrule(YEARLY, dtstart=datetime(1910, 1, 1, 9),
                 until=datetime(1913, 12, 31, 9), byweekno=[52],
                 byweekday=[SA])))
# 1910-12-31, 1911-12-30, 1912-12-28, 1913-12-27

# C: 1897 has 52 ISO weeks, so Saturday 1898-01-01 is its week 52, not week 53.
print(list(rrule(YEARLY, dtstart=datetime(1892, 1, 1, 9),
                 until=datetime(1898, 1, 1, 9), byweekno=[53],
                 byweekday=[SA])))
# 1892-01-02, 1897-01-02, 1898-01-01
```

**Expected:** RFC 5545 3.3.10 says BYWEEKNO holds "ordinals specifying weeks
of the year. Valid values are 1 to 53 or -53 to -1", and that this
"corresponds to weeks according to week numbering as defined in
[ISO.8601.2004]", where week number one of the calendar year is the first week
with at least four days in that calendar year (l. 2331-2338). The RFC does not
say which week-year numbers a day at the ends of a calendar year. Reading
BYWEEKNO by each day's own ISO week-year (as `date.isocalendar` does), with the
FREQ period still the calendar year, the days at the ends of a calendar year
are candidates of that year with the number of the week-year their week
belongs to: 2024-12-30 is week 1, counted from the end of the 52-week 2025 also
week -52; 1910-01-01 is week 52 of 1909; 1898-01-01 is week 52 of 1897, a year
with 52 weeks, in which week 53 matches nothing (note l. 2342-2344). A expects
2024-01-01, 2024-12-30, 2026-01-05, 2027-01-04, B also 1910-01-01 and C not
1898-01-01. The independent reference `tests/property/rrule_reference.py`
(`week_numbers`) returns exactly this.

**Actual:** `_iterinfo.rebuild` (`rrule.py:1162-1230`) builds the week
mask from the calendar year. Negative values are resolved with `numweeks`, the
number of weeks of the calendar year itself (`rrule.py:1179-1183`), and the
days at the end of the year that belong to week 1 of the next week-year are
only marked when the list literally contains `1` (`rrule.py:1195-1208`);
`BYWEEKNO=-52` therefore loses them (case A). For the days at the start of the
year, which belong to the last week of the previous week-year, the number of
weeks of that year is computed as `52 + (self.yearlen - no1wkst) % 7 // 4`
(`rrule.py:1225`), using the current year's length and assuming 52 whole weeks
in the previous one; the result is 53 instead of 52 for the years of cases B
and C, so `BYWEEKNO=52` misses the day and `BYWEEKNO=53` marks a day that is
in week 52.

**Versions:** reproduced on upstream `master` at `261e291`, Python 3.13.

Test:
`tests/property/test_rrule_reference_weekno_prop.py::test_rrule_weekno_week_year_boundary`
(strict xfail). The oracle test generates week numbers in ±1..51 only, so it
does not reach this class.

## Duplicate search

Lead, 2026-12-01 (cycle 261), web search plus `git fetch` of the PR head; no
`gh` in the sandbox, so a search of all issues and PRs with `gh` is still
recommended before anything is posted.

- dateutil/dateutil PR #1537, "Fix rrule byweekno for days in the previous
  year's last ISO week" (open, head `889ebd1`): changes only the
  previous-year block (`rrule.py:1225`). Applied to this fork's
  `src/dateutil/rrule.py`: B and C give the expected result, A does not.
  According to its description, the PR leaves negative BYWEEKNO for week 1 of
  the next year open (the TODO at `rrule.py:1197`).
- dateutil/dateutil#1196 (BYWEEKNO=1 with `wkst=SU` and BYSETPOS): a different
  question (both dates are week 1 of their week-year), not a duplicate.
- No dedicated issue for case A found.

Consequence: no new issue (upstream `AGENTS.md`: do not open a second item for
a problem an open PR addresses). Case A could at most be a short comment on
#1537 with the reproducer above; that decision and posting stay with a human.
