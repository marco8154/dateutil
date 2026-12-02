"""Self-tests for the RFC 5545 brute-force reference (no Hypothesis).

Every expected occurrence list is derived by hand from RFC 5545 section 3.3.10
or a calendar; the reference module is checked against the RFC, not against
the library under test.
"""

from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest

from rrule_reference import expand, expand_tz, wall_time_exists, week_numbers


def test_daily_simple_count():
    assert expand("DAILY", datetime(2025, 1, 1, 8), count=3) == [
        datetime(2025, 1, 1, 8),
        datetime(2025, 1, 2, 8),
        datetime(2025, 1, 3, 8),
    ]


def test_daily_interval_two():
    assert expand("DAILY", datetime(2025, 1, 1, 8), interval=2, count=4) == [
        datetime(2025, 1, 1, 8),
        datetime(2025, 1, 3, 8),
        datetime(2025, 1, 5, 8),
        datetime(2025, 1, 7, 8),
    ]


def test_daily_byhour_expands_times():
    # BYHOUR=9,17 yields both times on each selected day (RFC l. 2444).
    assert expand("DAILY", datetime(2025, 1, 1, 9), byhour=[9, 17], count=3) == [
        datetime(2025, 1, 1, 9),
        datetime(2025, 1, 1, 17),
        datetime(2025, 1, 2, 9),
    ]


def test_weekly_wkst_monday_example():
    # RFC 5545 3.8.5.3, l. 7324-7327: August 5, 10, 19, 24 (1997).
    assert expand(
        "WEEKLY", datetime(1997, 8, 5, 9), interval=2, count=4,
        byweekday=[1, 6], wkst=0,
    ) == [
        datetime(1997, 8, 5, 9),
        datetime(1997, 8, 10, 9),
        datetime(1997, 8, 19, 9),
        datetime(1997, 8, 24, 9),
    ]


def test_weekly_wkst_sunday_example():
    # RFC 5545 3.8.5.3, l. 7331-7334: same rule, WKST=SU gives 5, 17, 19, 31.
    assert expand(
        "WEEKLY", datetime(1997, 8, 5, 9), interval=2, count=4,
        byweekday=[1, 6], wkst=6,
    ) == [
        datetime(1997, 8, 5, 9),
        datetime(1997, 8, 17, 9),
        datetime(1997, 8, 19, 9),
        datetime(1997, 8, 31, 9),
    ]


def test_monthly_last_day_of_month():
    assert expand("MONTHLY", datetime(2025, 1, 1, 8), bymonthday=[-1], count=4) == [
        datetime(2025, 1, 31, 8),
        datetime(2025, 2, 28, 8),
        datetime(2025, 3, 31, 8),
        datetime(2025, 4, 30, 8),
    ]


def test_monthly_31st_skips_short_months():
    # The 31st does not exist in 30-day months, so those months drop out.
    # RFC 5545 3.3.10, l. 2382 (invalid dates ignored).
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 8), bymonthday=[31],
        until=datetime(2025, 6, 30, 23, 59),
    ) == [
        datetime(2025, 1, 31, 8),
        datetime(2025, 3, 31, 8),
        datetime(2025, 5, 31, 8),
    ]


def test_monthly_first_friday():
    # BYDAY=1FR: Jan 1 2025 is a Wednesday so the first Friday is the 3rd.
    assert expand("MONTHLY", datetime(2025, 1, 1, 8), byweekday=[(4, 1)], count=3) == [
        datetime(2025, 1, 3, 8),
        datetime(2025, 2, 7, 8),
        datetime(2025, 3, 7, 8),
    ]


def test_monthly_last_sunday():
    # BYDAY=-1SU: last Sunday of January, February, March 2025.
    assert expand("MONTHLY", datetime(2025, 1, 1, 8), byweekday=[(6, -1)], count=3) == [
        datetime(2025, 1, 26, 8),
        datetime(2025, 2, 23, 8),
        datetime(2025, 3, 30, 8),
    ]


def test_monthly_fifth_friday_absent_in_short_months():
    # A 5th Friday only in October 2025 and January 2026 within the window.
    assert expand(
        "MONTHLY", datetime(2025, 9, 1, 10), byweekday=[(4, 5)], count=2
    ) == [
        datetime(2025, 10, 31, 10),
        datetime(2026, 1, 30, 10),
    ]


def test_monthly_friday_13th_is_second_friday():
    # BYDAY=2FR with BYMONTHDAY=13: every Friday the 13th is the 2nd Friday,
    # so the only match in 2025 is June 13 (RFC l. 2453, erratum 3747).
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), byweekday=[(4, 2)], bymonthday=[13],
        until=datetime(2025, 12, 31, 23, 59),
    ) == [datetime(2025, 6, 13, 9)]


def test_monthly_first_friday_with_monthday_13_never_matches():
    # The 13th can never be the first Friday, so BYDAY=1FR yields nothing.
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), byweekday=[(4, 1)], bymonthday=[13],
        until=datetime(2025, 12, 31, 23, 59),
    ) == []


def test_yearly_simple_count():
    assert expand("YEARLY", datetime(2025, 3, 15, 8), count=3) == [
        datetime(2025, 3, 15, 8),
        datetime(2026, 3, 15, 8),
        datetime(2027, 3, 15, 8),
    ]


def test_yearly_last_day_of_december():
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 8), bymonth=[12], bymonthday=[-1], count=2
    ) == [
        datetime(2025, 12, 31, 8),
        datetime(2026, 12, 31, 8),
    ]


def test_yearly_february_29_only_in_leap_years():
    # No February 29 in 2025-2027, so those years produce no occurrence.
    # RFC 5545 3.3.10, l. 2382 (invalid dates ignored).
    assert expand("YEARLY", datetime(2024, 2, 29, 8), count=2) == [
        datetime(2024, 2, 29, 8),
        datetime(2028, 2, 29, 8),
    ]


def test_yearly_twentieth_monday_of_year():
    # YEARLY BYDAY=20MO without BYMONTH: ordinal within the year (RFC l. 2305).
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 8), byweekday=[(0, 20)], count=2
    ) == [
        datetime(2025, 5, 19, 8),
        datetime(2026, 5, 18, 8),
    ]


def test_yearly_53rd_monday_only_in_long_years():
    # Only 2024 and 2029 have 53 Mondays among 2024-2031 (RFC l. 2305).
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 8), byweekday=[(0, 53)], count=2
    ) == [
        datetime(2024, 12, 30, 8),
        datetime(2029, 12, 31, 8),
    ]


def test_unknown_freq_raises():
    with pytest.raises(ValueError):
        expand("HOURLY", datetime(2025, 1, 1), count=1)


def test_no_bound_raises():
    with pytest.raises(ValueError):
        expand("DAILY", datetime(2025, 1, 1))


def test_both_bounds_raise():
    with pytest.raises(ValueError):
        expand("DAILY", datetime(2025, 1, 1), count=2, until=datetime(2025, 2, 1))


def test_unmatched_dtstart_is_not_emitted():
    # Jan 2025: Wed 1, Mon 6, Mon 13. DTSTART (a Wednesday) does not match
    # BYDAY=MO, so it is skipped (module docstring of rrule_reference).
    assert expand(
        "WEEKLY", datetime(2025, 1, 1, 8), byweekday=[0], count=2
    ) == [
        datetime(2025, 1, 6, 8),
        datetime(2025, 1, 13, 8),
    ]


def test_yearly_bymonthday_without_bymonth_expands_all_months():
    # BYMONTHDAY=15 at YEARLY expands over every month (RFC l. 2440).
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 8), bymonthday=[15], count=3
    ) == [
        datetime(2025, 1, 15, 8),
        datetime(2025, 2, 15, 8),
        datetime(2025, 3, 15, 8),
    ]


def test_yearly_byweekday_without_bymonth_is_every_such_weekday():
    # Jan 1 2025 is a Wednesday (calendar), so Wednesdays are Jan 1, 8, 15.
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 8), byweekday=[2], count=3
    ) == [
        datetime(2025, 1, 1, 8),
        datetime(2025, 1, 8, 8),
        datetime(2025, 1, 15, 8),
    ]


def test_yearly_last_sunday_of_march_uses_month_scope():
    # Sundays: Mar 2025 ... 30; Mar 2026 1, 8, 15, 22, 29; Mar 2027 7, ... 28.
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 8), bymonth=[3], byweekday=[(6, -1)],
        count=3,
    ) == [
        datetime(2025, 3, 30, 8),
        datetime(2026, 3, 29, 8),
        datetime(2027, 3, 28, 8),
    ]


def test_yearly_twentieth_monday_skips_year_before_dtstart():
    # 20th Monday: May 19 2025 (before DTSTART 2025-06-01, so dropped),
    # May 18 2026; 2027 starts on a Friday, first Monday Jan 4, 20th is May 17.
    assert expand(
        "YEARLY", datetime(2025, 6, 1, 8), byweekday=[(0, 20)], count=2
    ) == [
        datetime(2026, 5, 18, 8),
        datetime(2027, 5, 17, 8),
    ]


def test_yearly_last_monday_of_year_uses_year_scope():
    # Dec 2025 ends on Wed 31, so the last Monday is the 29th; Dec 2026 ends
    # on Thu 31, so it is the 28th.
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 8), byweekday=[(0, -1)], count=2
    ) == [
        datetime(2025, 12, 29, 8),
        datetime(2026, 12, 28, 8),
    ]


def test_monthly_interval_three():
    assert expand("MONTHLY", datetime(2025, 1, 15, 8), interval=3, count=3) == [
        datetime(2025, 1, 15, 8),
        datetime(2025, 4, 15, 8),
        datetime(2025, 7, 15, 8),
    ]


def test_yearly_interval_two():
    assert expand("YEARLY", datetime(2025, 3, 15, 8), interval=2, count=3) == [
        datetime(2025, 3, 15, 8),
        datetime(2027, 3, 15, 8),
        datetime(2029, 3, 15, 8),
    ]


def test_weekly_interval_two_without_byweekday_uses_dtstart_weekday():
    # Jan 1 2025 is a Wednesday; every second week is Jan 1, 15, 29.
    assert expand("WEEKLY", datetime(2025, 1, 1, 8), interval=2, count=3) == [
        datetime(2025, 1, 1, 8),
        datetime(2025, 1, 15, 8),
        datetime(2025, 1, 29, 8),
    ]


def test_bymonth_limits_monthly():
    assert expand(
        "MONTHLY", datetime(2025, 1, 10, 8), bymonth=[1, 4], count=3
    ) == [
        datetime(2025, 1, 10, 8),
        datetime(2025, 4, 10, 8),
        datetime(2026, 1, 10, 8),
    ]


def test_bymonth_limits_weekly():
    # Wednesdays in Feb 2025 (calendar): 5, 12, 19; Jan 29 is outside BYMONTH.
    assert expand(
        "WEEKLY", datetime(2025, 1, 29, 8), bymonth=[2], count=3
    ) == [
        datetime(2025, 2, 5, 8),
        datetime(2025, 2, 12, 8),
        datetime(2025, 2, 19, 8),
    ]


def test_bymonth_limits_daily():
    assert expand(
        "DAILY", datetime(2025, 1, 30, 8), bymonth=[2], count=3
    ) == [
        datetime(2025, 2, 1, 8),
        datetime(2025, 2, 2, 8),
        datetime(2025, 2, 3, 8),
    ]


def test_daily_bymonthday_limits():
    assert expand(
        "DAILY", datetime(2025, 1, 1, 8), bymonthday=[1, 15], count=4
    ) == [
        datetime(2025, 1, 1, 8),
        datetime(2025, 1, 15, 8),
        datetime(2025, 2, 1, 8),
        datetime(2025, 2, 15, 8),
    ]


def test_daily_byweekday_limits():
    # Jan 2025: Fri 3, Mon 6, Fri 10, Mon 13.
    assert expand(
        "DAILY", datetime(2025, 1, 1, 8), byweekday=[0, 4], count=4
    ) == [
        datetime(2025, 1, 3, 8),
        datetime(2025, 1, 6, 8),
        datetime(2025, 1, 10, 8),
        datetime(2025, 1, 13, 8),
    ]


def test_byminute_and_bysecond_expand():
    # 2 minutes x 2 seconds = 4 times per day (RFC l. 2445-2446).
    assert expand(
        "DAILY", datetime(2025, 1, 1, 8, 15), byminute=[45, 15],
        bysecond=[30, 0], count=5,
    ) == [
        datetime(2025, 1, 1, 8, 15, 0),
        datetime(2025, 1, 1, 8, 15, 30),
        datetime(2025, 1, 1, 8, 45, 0),
        datetime(2025, 1, 1, 8, 45, 30),
        datetime(2025, 1, 2, 8, 15, 0),
    ]


def test_until_before_last_time_of_final_day():
    # Jan 3 12:00 keeps 08:00 but drops 20:00 on the final day.
    assert expand(
        "DAILY", datetime(2025, 1, 1, 8), byhour=[8, 20],
        until=datetime(2025, 1, 3, 12),
    ) == [
        datetime(2025, 1, 1, 8),
        datetime(2025, 1, 1, 20),
        datetime(2025, 1, 2, 8),
        datetime(2025, 1, 2, 20),
        datetime(2025, 1, 3, 8),
    ]


@pytest.mark.parametrize("freq", ["DAILY", "WEEKLY"])
def test_ordinal_byweekday_raises_for_daily_and_weekly(freq):
    with pytest.raises(ValueError, match="ordinal"):
        expand(freq, datetime(2025, 1, 1), byweekday=[(0, 1)], count=1)


@pytest.mark.parametrize("n", [0, 54, -54])
def test_ordinal_out_of_range_raises(n):
    with pytest.raises(ValueError, match="ordinal"):
        expand("MONTHLY", datetime(2025, 1, 1), byweekday=[(0, n)], count=1)


@pytest.mark.parametrize("term", [7, -1, (7, 1), (-1, 1)])
def test_weekday_out_of_range_raises(term):
    with pytest.raises(ValueError, match="weekday"):
        expand("MONTHLY", datetime(2025, 1, 1), byweekday=[term], count=1)


WORKDAYS = [0, 1, 2, 3, 4]


def test_bysetpos_third_weekday_of_month():
    # RFC 5545 3.8.5.3, l. 7259: Sep 4, Oct 7, Nov 6 1997.
    assert expand(
        "MONTHLY", datetime(1997, 9, 4, 9), count=3, byweekday=[1, 2, 3],
        bysetpos=[3],
    ) == [
        datetime(1997, 9, 4, 9),
        datetime(1997, 10, 7, 9),
        datetime(1997, 11, 6, 9),
    ]


def test_bysetpos_second_to_last_workday_of_month():
    # RFC 5545 3.8.5.3, l. 7267.
    assert expand(
        "MONTHLY", datetime(1997, 9, 29, 9), byweekday=WORKDAYS, bysetpos=[-2],
        until=datetime(1998, 3, 30, 9),
    ) == [
        datetime(1997, 9, 29, 9),
        datetime(1997, 10, 30, 9),
        datetime(1997, 11, 27, 9),
        datetime(1997, 12, 30, 9),
        datetime(1998, 1, 29, 9),
        datetime(1998, 2, 26, 9),
        datetime(1998, 3, 30, 9),
    ]


def test_bysetpos_last_workday_of_month():
    # RFC 5545 3.3.10, l. 2375.
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), byweekday=WORKDAYS, bysetpos=[-1],
        count=3,
    ) == [
        datetime(2025, 1, 31, 9),
        datetime(2025, 2, 28, 9),
        datetime(2025, 3, 31, 9),
    ]


def test_bysetpos_counts_candidates_before_dtstart():
    # Jan 1 2025 is position 1 but precedes DTSTART, so January yields nothing.
    assert expand(
        "MONTHLY", datetime(2025, 1, 15, 9), byweekday=WORKDAYS, bysetpos=[1],
        count=2,
    ) == [
        datetime(2025, 2, 3, 9),
        datetime(2025, 3, 3, 9),
    ]


def test_bysetpos_weekly_wkst():
    # Mon Jan 6 2025. wkst=MO: week Mon 6..Sun 12, first of Tue 7 / Sun 12 is
    # the 7th. wkst=SU: week Sun 5..Sat 11, position 1 is Sun 5 (before
    # DTSTART); next weeks give Sun 12 and Sun 19.
    kw = dict(dtstart=datetime(2025, 1, 6, 9), byweekday=[6, 1], bysetpos=[1],
              count=2)
    assert expand("WEEKLY", wkst=0, **kw) == [
        datetime(2025, 1, 7, 9),
        datetime(2025, 1, 14, 9),
    ]
    assert expand("WEEKLY", wkst=6, **kw) == [
        datetime(2025, 1, 12, 9),
        datetime(2025, 1, 19, 9),
    ]


def test_bysetpos_daily_last_hour():
    assert expand(
        "DAILY", datetime(2025, 1, 1, 9), byhour=[9, 12, 17], bysetpos=[-1],
        count=2,
    ) == [
        datetime(2025, 1, 1, 17),
        datetime(2025, 1, 2, 17),
    ]


def test_bysetpos_yearly_second_candidate():
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 9), bymonth=[1, 7], bymonthday=[1],
        bysetpos=[2], count=2,
    ) == [
        datetime(2025, 7, 1, 9),
        datetime(2026, 7, 1, 9),
    ]


def test_bysetpos_outside_set_selects_nothing():
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), bymonthday=[1, 15], bysetpos=[3],
        until=datetime(2025, 6, 30, 9),
    ) == []


def test_bysetpos_same_element_twice_appears_once():
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), bymonthday=[1, 15],
        bysetpos=[1, -2], count=2,
    ) == [
        datetime(2025, 1, 1, 9),
        datetime(2025, 2, 1, 9),
    ]


def test_bysetpos_several_positions_sorted():
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), bymonthday=[1, 15, 28],
        bysetpos=[-1, 1], count=4,
    ) == [
        datetime(2025, 1, 1, 9),
        datetime(2025, 1, 28, 9),
        datetime(2025, 2, 1, 9),
        datetime(2025, 2, 28, 9),
    ]


def test_bysetpos_count_cuts_inside_period():
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), bymonthday=[1, 15, 28],
        bysetpos=[-1, 1], count=3,
    ) == [
        datetime(2025, 1, 1, 9),
        datetime(2025, 1, 28, 9),
        datetime(2025, 2, 1, 9),
    ]


def test_bysetpos_until_inside_period():
    # March's last workday (Mar 31) is selected from the full March set, but
    # lies after UNTIL.
    assert expand(
        "MONTHLY", datetime(2025, 1, 1, 9), byweekday=WORKDAYS, bysetpos=[-1],
        until=datetime(2025, 3, 15, 9),
    ) == [
        datetime(2025, 1, 31, 9),
        datetime(2025, 2, 28, 9),
    ]


@pytest.mark.parametrize("pos", [0, 367, -367])
def test_bysetpos_out_of_range_raises(pos):
    with pytest.raises(ValueError, match="BYSETPOS"):
        expand("MONTHLY", datetime(2025, 1, 1), bymonthday=[1], bysetpos=[pos],
               count=1)


def test_bysetpos_without_other_byxxx_raises():
    with pytest.raises(ValueError, match="BYSETPOS"):
        expand("MONTHLY", datetime(2025, 1, 1), bysetpos=[1], count=1)


def test_yearly_byyearday_rfc_line_7148():
    # RFC l. 7148: interval=3, BYYEARDAY=1,100,200 from 1997-01-01.
    assert expand(
        "YEARLY", datetime(1997, 1, 1, 9), interval=3, count=10,
        byyearday=[1, 100, 200],
    ) == [
        datetime(1997, 1, 1, 9),
        datetime(1997, 4, 10, 9),
        datetime(1997, 7, 19, 9),
        datetime(2000, 1, 1, 9),
        datetime(2000, 4, 9, 9),
        datetime(2000, 7, 18, 9),
        datetime(2003, 1, 1, 9),
        datetime(2003, 4, 10, 9),
        datetime(2003, 7, 19, 9),
        datetime(2006, 1, 1, 9),
    ]


def test_yearly_byyearday_negative_last_day_of_year():
    # -1 = 31 Dec (l. 2325-2327).
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=3, byyearday=[-1],
    ) == [
        datetime(2024, 12, 31, 9),
        datetime(2025, 12, 31, 9),
        datetime(2026, 12, 31, 9),
    ]


def test_yearly_byyearday_negative_306_is_first_march():
    # -306: day 60 in a non-leap year, day 61 in a leap year -> 1 Mar.
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=3, byyearday=[-306],
    ) == [
        datetime(2023, 3, 1, 9),
        datetime(2024, 3, 1, 9),
        datetime(2025, 3, 1, 9),
    ]


def test_yearly_byyearday_366_only_leap_years():
    # 366 exists only in leap years -> Dec 31 of 2024 and 2028.
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=2, byyearday=[366],
    ) == [
        datetime(2024, 12, 31, 9),
        datetime(2028, 12, 31, 9),
    ]


def test_yearly_byyearday_negative_366_only_leap_years():
    # -366 = 1 Jan of a leap year.
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=2, byyearday=[-366],
    ) == [
        datetime(2024, 1, 1, 9),
        datetime(2028, 1, 1, 9),
    ]


def test_yearly_byyearday_60_march_one_or_feb_twenty_nine():
    # Day 60: 1 Mar in a non-leap year, 29 Feb in a leap year.
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=2, byyearday=[60],
    ) == [
        datetime(2023, 3, 1, 9),
        datetime(2024, 2, 29, 9),
    ]


def test_yearly_byyearday_intersection_with_bymonth():
    # BYMONTH=4 restricts to April; day 100 falls in April.
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=2,
        bymonth=[4], byyearday=[1, 100],
    ) == [
        datetime(2024, 4, 9, 9),
        datetime(2025, 4, 10, 9),
    ]


def test_yearly_byyearday_byweekday_is_limit():
    # BYDAY plain weekdays further restrict the BYYEARDAY days (Note 2, l. 2456).
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=4,
        byyearday=[1, 100], byweekday=[0, 1, 2],
    ) == [
        datetime(2024, 1, 1, 9),
        datetime(2024, 4, 9, 9),
        datetime(2025, 1, 1, 9),
        datetime(2029, 1, 1, 9),
    ]


def test_yearly_byyearday_intersection_with_bymonthday():
    # BYMONTHDAY=1 and BYYEARDAY=32,60: day 1 of a month that is day 32/60 of
    # the year (l. 2324-2329).
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=3,
        byyearday=[32, 60], bymonthday=[1],
    ) == [
        datetime(2023, 2, 1, 9),
        datetime(2023, 3, 1, 9),
        datetime(2024, 2, 1, 9),
    ]


def test_yearly_byyearday_with_byhour_expands_times():
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 9), count=3,
        byyearday=[1], byhour=[9, 18],
    ) == [
        datetime(2025, 1, 1, 9),
        datetime(2025, 1, 1, 18),
        datetime(2026, 1, 1, 9),
    ]


def test_yearly_byyearday_with_bysetpos():
    # BYSETPOS with only BYYEARDAY is valid (l. 2372-2373).
    assert expand(
        "YEARLY", datetime(2025, 1, 1, 9), count=2,
        byyearday=[1, 100, 200], bysetpos=[-1],
    ) == [
        datetime(2025, 7, 19, 9),
        datetime(2026, 7, 19, 9),
    ]


def test_yearly_byyearday_until_without_match():
    # 366 has no match in 2021/2022 (not leap), so UNTIL yields nothing.
    assert expand(
        "YEARLY", datetime(2021, 1, 1, 9),
        until=datetime(2022, 12, 31, 9), byyearday=[366],
    ) == []


@pytest.mark.parametrize("value", [0, 367, -367])
def test_yearly_byyearday_out_of_range_raises(value):
    with pytest.raises(ValueError, match="BYYEARDAY"):
        expand("YEARLY", datetime(2023, 1, 1, 9), count=1,
               byyearday=[value])


@pytest.mark.parametrize("freq", ["MONTHLY", "WEEKLY", "DAILY"])
def test_yearly_byyearday_invalid_for_non_yearly(freq):
    with pytest.raises(ValueError, match="BYYEARDAY"):
        expand(freq, datetime(2023, 1, 1, 9), count=1, byyearday=[1])


def test_yearly_empty_bymonthday_is_no_rule():
    # An empty BYMONTHDAY list is like None: the day stays DTSTART's day.
    assert expand(
        "YEARLY", datetime(2024, 1, 5, 9), bymonthday=[], count=3,
    ) == [
        datetime(2024, 1, 5, 9),
        datetime(2025, 1, 5, 9),
        datetime(2026, 1, 5, 9),
    ]


def test_yearly_byweekno_20_monday_rfc_line_7179():
    # RFC l. 7175-7184: Monday of week number 20 (WKST=MO).
    assert expand(
        "YEARLY", datetime(1997, 5, 12, 9), count=3,
        byweekno=[20], byweekday=[0],
    ) == [
        datetime(1997, 5, 12, 9),
        datetime(1998, 5, 11, 9),
        datetime(1999, 5, 17, 9),
    ]


def test_yearly_byweekno_1_includes_end_of_december():
    # Week 1 of the next week-year may start in December, so 2024-12-30 (ISO
    # week 1 of 2025) and 2025-12-29 match; 2026-01-05 is ISO week 2 of 2026.
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=4,
        byweekno=[1], byweekday=[0],
    ) == [
        datetime(2024, 1, 1, 9),
        datetime(2024, 12, 30, 9),
        datetime(2025, 12, 29, 9),
        datetime(2027, 1, 4, 9),
    ]


def test_yearly_byweekno_last_week_of_year():
    # -1 is the last week of the week-year the day belongs to: 2021-01-01 is
    # the Friday of ISO week 53 of 2020, 2021-12-31 and 2022-12-30 of 2021
    # and 2022.
    assert expand(
        "YEARLY", datetime(2020, 1, 1, 9), count=3,
        byweekno=[-1], byweekday=[4],
    ) == [
        datetime(2021, 1, 1, 9),
        datetime(2021, 12, 31, 9),
        datetime(2022, 12, 30, 9),
    ]


def test_yearly_byweekno_53_only_in_long_week_years():
    # 2020 and 2026 are the next ISO years with 53 weeks; 53 matches nothing
    # in the other years (l. 2342-2344).
    assert expand(
        "YEARLY", datetime(2019, 1, 1, 9), count=2,
        byweekno=[53], byweekday=[3],
    ) == [
        datetime(2020, 12, 31, 9),
        datetime(2026, 12, 31, 9),
    ]


def test_yearly_byweekno_1_with_wkst_sunday():
    # WKST=SU: the week 2023-12-31..2024-01-06 holds the 4 January 2024, so
    # it is week 1 of 2024 and 2024 has 52 such weeks.
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=3, wkst=6,
        byweekno=[1], byweekday=[6],
    ) == [
        datetime(2023, 1, 1, 9),
        datetime(2023, 12, 31, 9),
        datetime(2024, 12, 29, 9),
    ]


def test_yearly_byweekno_1_with_wkst_monday():
    # Same rule with WKST=MO: the Sundays of ISO week 1 start one week later.
    assert expand(
        "YEARLY", datetime(2023, 1, 1, 9), count=3, wkst=0,
        byweekno=[1], byweekday=[6],
    ) == [
        datetime(2023, 1, 8, 9),
        datetime(2024, 1, 7, 9),
        datetime(2025, 1, 5, 9),
    ]


def test_yearly_byweekno_intersection_with_bymonth():
    # BYMONTH=12 restricts to December, where 2024-12-30 and 2025-12-29 are
    # the Mondays of week 1 of the following week-year.
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=2,
        bymonth=[12], byweekno=[1], byweekday=[0],
    ) == [
        datetime(2024, 12, 30, 9),
        datetime(2025, 12, 29, 9),
    ]


def test_yearly_byweekno_intersection_with_byyearday_without_byday():
    # 1 January is in week 1 of its own week-year exactly when that year
    # starts on Monday, Tuesday or (leap year) Wednesday: 2020, 2024, 2025.
    assert expand(
        "YEARLY", datetime(2020, 1, 1, 9), count=3,
        byweekno=[1], byyearday=[1],
    ) == [
        datetime(2020, 1, 1, 9),
        datetime(2024, 1, 1, 9),
        datetime(2025, 1, 1, 9),
    ]


def test_yearly_byweekno_without_byday_uses_dtstart_weekday():
    # No BYDAY/BYMONTHDAY/BYYEARDAY: only DTSTART's weekday (Wednesday) in
    # week 20 is taken (l. 2388-2393).
    assert expand(
        "YEARLY", datetime(1997, 5, 14, 9), count=3, byweekno=[20],
    ) == [
        datetime(1997, 5, 14, 9),
        datetime(1998, 5, 13, 9),
        datetime(1999, 5, 19, 9),
    ]


def test_yearly_byweekno_with_bysetpos_in_calendar_year():
    # The set is the whole calendar year: in 2024 the days of week 1 are
    # 1..7 January and 30..31 December, so -1 is 31 December.
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=2,
        byweekno=[1], byweekday=[0, 1, 2, 3, 4, 5, 6], bysetpos=[-1],
    ) == [
        datetime(2024, 12, 31, 9),
        datetime(2025, 12, 31, 9),
    ]


def test_yearly_byweekno_negative_52_in_short_week_year():
    # 2025 has 52 ISO weeks, so -52 is its week 1 and matches 2024-12-30 and
    # 2025-12-29; 2026-01-05 is in week 2 of 2026 (= -52 there too).
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=4,
        byweekno=[-52], byweekday=[0],
    ) == [
        datetime(2024, 1, 1, 9),
        datetime(2024, 12, 30, 9),
        datetime(2026, 1, 5, 9),
        datetime(2027, 1, 4, 9),
    ]


def test_yearly_byweekno_negative_53_in_long_week_year():
    # -53 is week 1 of a week-year with 53 weeks (2020, 2026); 2019-12-30 is
    # ISO 2020-W01 and lies in calendar year 2019.
    assert expand(
        "YEARLY", datetime(2019, 1, 1, 9), count=2,
        byweekno=[-53], byweekday=[0],
    ) == [
        datetime(2019, 12, 30, 9),
        datetime(2025, 12, 29, 9),
    ]


def test_yearly_byweekno_intersection_with_bymonthday():
    # Only a 1 January on Monday..Thursday is in week 1; with BYMONTHDAY the
    # DTSTART weekday does not apply.
    assert expand(
        "YEARLY", datetime(2020, 1, 1, 9), count=4,
        byweekno=[1], bymonthday=[1],
    ) == [
        datetime(2020, 1, 1, 9),
        datetime(2024, 1, 1, 9),
        datetime(2025, 1, 1, 9),
        datetime(2026, 1, 1, 9),
    ]


def test_yearly_byweekno_interval_two():
    # 2026 is active but has no Monday of week 1 in the calendar year
    # (2026-W01 starts 2025-12-29); 2025 and 2027 are inactive.
    assert expand(
        "YEARLY", datetime(2024, 1, 1, 9), count=3, interval=2,
        byweekno=[1], byweekday=[0],
    ) == [
        datetime(2024, 1, 1, 9),
        datetime(2024, 12, 30, 9),
        datetime(2028, 1, 3, 9),
    ]


def test_yearly_byweekno_until_without_match():
    # Neither 2021 nor 2022 has 53 weeks, so UNTIL in 2025 yields nothing.
    assert expand(
        "YEARLY", datetime(2021, 1, 1, 9), until=datetime(2025, 12, 31, 9),
        byweekno=[53], byweekday=[0],
    ) == []


def test_week_numbers_isocalendar_and_negative():
    assert week_numbers(date(2024, 12, 30), 0) == (1, -52)
    assert week_numbers(date(2021, 1, 1), 0) == (53, -1)
    assert week_numbers(date(2023, 12, 31), 6) == (1, -52)


@pytest.mark.parametrize("value", [0, 54, -54])
def test_yearly_byweekno_out_of_range_raises(value):
    with pytest.raises(ValueError, match="BYWEEKNO"):
        expand("YEARLY", datetime(2023, 1, 1, 9), count=1, byweekno=[value])


@pytest.mark.parametrize("freq", ["MONTHLY", "WEEKLY", "DAILY"])
def test_byweekno_invalid_for_non_yearly(freq):
    with pytest.raises(ValueError, match="BYWEEKNO"):
        expand(freq, datetime(2023, 1, 1, 9), count=1, byweekno=[1])


def test_byweekno_with_ordinal_byday_raises():
    # l. 2315-2316, erratum 1913.
    with pytest.raises(ValueError, match="BYWEEKNO"):
        expand("YEARLY", datetime(2023, 1, 1, 9), count=1,
               byweekno=[1], byweekday=[(0, 1)])


def test_wall_time_exists():
    ny = ZoneInfo("America/New_York")
    # 02:30 on 2007-03-11 is skipped by the spring-forward gap.
    assert not wall_time_exists(datetime(2007, 3, 11, 2, 30), ny)
    assert wall_time_exists(datetime(2007, 3, 10, 2, 30), ny)
    # 01:30 on 2007-11-04 occurs twice, so it exists.
    assert wall_time_exists(datetime(2007, 11, 4, 1, 30), ny)


def test_expand_tz_gap_new_york():
    # 2007-03-11 skips 02:00-03:00; fold=0 keeps the pre-gap offset (EST -5), so
    # 02:30 on the 11th is 07:30 UTC, on the 12th (EDT -4) it is 06:30 UTC.
    ny = ZoneInfo("America/New_York")
    result = expand_tz("DAILY", datetime(2007, 3, 10, 2, 30, tzinfo=ny), count=3)
    assert [w.replace(tzinfo=None, fold=0) for w in result] == [
        datetime(2007, 3, 10, 2, 30),
        datetime(2007, 3, 11, 2, 30),
        datetime(2007, 3, 12, 2, 30),
    ]
    assert [w.astimezone(timezone.utc) for w in result] == [
        datetime(2007, 3, 10, 7, 30, tzinfo=timezone.utc),
        datetime(2007, 3, 11, 7, 30, tzinfo=timezone.utc),
        datetime(2007, 3, 12, 6, 30, tzinfo=timezone.utc),
    ]
    assert all(w.tzinfo is ny and w.fold == 0 for w in result)


def test_expand_tz_ambiguous_hour_new_york():
    # 2007-11-04 repeats 01:00-02:00; fold=0 picks the first (EDT, -4). UNTIL
    # 05:30 UTC is inclusive, so the second occurrence (01:30 = 05:30 UTC) stays.
    ny = ZoneInfo("America/New_York")
    dtstart = datetime(2007, 11, 3, 1, 30, tzinfo=ny)
    result = expand_tz("DAILY", dtstart,
                       until=datetime(2007, 11, 4, 5, 30, tzinfo=timezone.utc))
    assert [w.astimezone(timezone.utc) for w in result] == [
        datetime(2007, 11, 3, 5, 30, tzinfo=timezone.utc),
        datetime(2007, 11, 4, 5, 30, tzinfo=timezone.utc),
    ]
    assert result[1].utcoffset() == timedelta(hours=-4)
    assert result[1].fold == 0
    # One second earlier drops the second occurrence.
    assert len(expand_tz("DAILY", dtstart, until=datetime(
        2007, 11, 4, 5, 29, 59, tzinfo=timezone.utc))) == 1


def test_expand_tz_half_hour_lord_howe():
    # Australia/Lord_Howe springs forward 30 min at 02:00 on 2023-10-01, so
    # 02:15 is in the gap; fold=0 uses the pre-gap offset (+10:30).
    lord_howe = ZoneInfo("Australia/Lord_Howe")
    result = expand_tz("DAILY", datetime(2023, 9, 30, 2, 15, tzinfo=lord_howe),
                       count=2)
    assert result[1].replace(tzinfo=None, fold=0) == datetime(2023, 10, 1, 2, 15)
    assert result[1].astimezone(timezone.utc) == datetime(
        2023, 9, 30, 15, 45, tzinfo=timezone.utc)


def test_expand_tz_midnight_gap_sao_paulo():
    # America/Sao_Paulo skips 00:00-01:00 on 2018-11-04; fold=0 keeps -3 there,
    # the 5th (DST -2) is 02:30 UTC.
    sao_paulo = ZoneInfo("America/Sao_Paulo")
    result = expand_tz("DAILY", datetime(2018, 11, 3, 0, 30, tzinfo=sao_paulo),
                       count=3)
    assert [w.astimezone(timezone.utc) for w in result] == [
        datetime(2018, 11, 3, 3, 30, tzinfo=timezone.utc),
        datetime(2018, 11, 4, 3, 30, tzinfo=timezone.utc),
        datetime(2018, 11, 5, 2, 30, tzinfo=timezone.utc),
    ]


def test_expand_tz_zone_without_dst_matches_expand():
    # Asia/Kolkata has no transitions, so the wall times equal the naive expand.
    kolkata = ZoneInfo("Asia/Kolkata")
    result = expand_tz("MONTHLY", datetime(2024, 1, 31, 9, 0, tzinfo=kolkata),
                       count=7, bymonthday=[31])
    assert [w.replace(tzinfo=None, fold=0) for w in result] == expand(
        "MONTHLY", datetime(2024, 1, 31, 9, 0), count=7, bymonthday=[31])
    assert all(w.tzinfo is kolkata and w.fold == 0 for w in result)


def test_expand_tz_count_includes_gap_occurrence():
    # The skipped 2007-03-11 02:30 is not dropped: it counts toward COUNT.
    ny = ZoneInfo("America/New_York")
    result = expand_tz("DAILY", datetime(2007, 3, 10, 2, 30, tzinfo=ny), count=2)
    assert len(result) == 2
    assert result[1].replace(tzinfo=None, fold=0) == datetime(2007, 3, 11, 2, 30)


def test_expand_tz_until_in_other_zone():
    # UNTIL as a Europe/Berlin instant (06:30 CET = 05:30 UTC) is the same
    # instant as in the UTC case, so both occurrences stay.
    ny = ZoneInfo("America/New_York")
    berlin = ZoneInfo("Europe/Berlin")
    result = expand_tz("DAILY", datetime(2007, 11, 3, 1, 30, tzinfo=ny),
                       until=datetime(2007, 11, 4, 6, 30, tzinfo=berlin))
    assert len(result) == 2
    assert result[-1].astimezone(timezone.utc) == datetime(
        2007, 11, 4, 5, 30, tzinfo=timezone.utc)


def test_expand_tz_input_errors():
    ny = ZoneInfo("America/New_York")
    with pytest.raises(ValueError):
        expand_tz("DAILY", datetime(2007, 3, 10, 2, 30), count=2)  # naive
    with pytest.raises(ValueError):
        expand_tz("DAILY", datetime(2007, 3, 10, 2, 30, tzinfo=timezone.utc),
                  count=2)  # timezone.utc is not a ZoneInfo
    with pytest.raises(ValueError):
        expand_tz("DAILY", datetime(2007, 3, 10, 2, 30, tzinfo=ny),
                  until=datetime(2007, 4, 10, 2, 30))  # naive until
    with pytest.raises(ValueError):
        expand_tz("DAILY", datetime(2007, 3, 11, 2, 30, tzinfo=ny),
                  count=2)  # dtstart wall time inside the DST gap

