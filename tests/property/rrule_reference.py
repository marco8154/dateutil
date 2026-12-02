"""Independent brute-force reference for simple RFC 5545 recurrence rules.

Counts calendar days from ``DTSTART`` and filters them with the rules of
RFC 5545 section 3.3.10 (with Verified errata 1913, 3747, 3779, 4271, 4414).
Independent of the library under test: this is the oracle for claim R-7 and
must not be able to repeat its mistakes, so only the standard library
(``datetime``, ``calendar``) is used.

Weekdays are ``int`` with Monday = 0 (``datetime.weekday()``); ``wkst`` uses
the same convention (the RFC default ``MO`` is 0). An occurrence set is
always bounded by ``count`` or ``until`` so the enumeration terminates.

``expand`` emits ``dtstart`` only if ``dtstart`` itself matches the rule (as
the library under test does). This deviates from the literal reading of RFC 5545
3.3.10, l. 2272-2274 ("DTSTART always counts as the first occurrence") and is
intended.

``expand_tz`` expands a rule whose ``dtstart`` carries an IANA zone: occurrences
arise as wall times in that zone (``expand`` on the naive wall clock, then the
zone attached with ``fold=0``), and ``until`` is an instant compared in UTC. A
wall time in a DST gap still counts (also for ``count``) and means the instant
with the offset before the gap, per RFC 5545 3.3.5 as corrected by erratum 4271;
this is the reading fixed in ``docs/claims.md`` (R-10).
"""

import calendar
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

_FREQS = ("YEARLY", "MONTHLY", "WEEKLY", "DAILY")

# Rough upper bound on the days scanned before a rule is declared endless
# (400 years); a well-formed rule with ``count``/``until`` stops far sooner.
_MAX_SCAN_DAYS = 400 * 366


def expand(freq: str, dtstart: datetime, *, interval: int = 1,
           count: int | None = None, until: datetime | None = None,
           wkst: int = 0, bymonth=None, bymonthday=None, byweekday=None,
           byhour=None, byminute=None, bysecond=None,
           bysetpos=None, byyearday=None, byweekno=None) -> list[datetime]:
    """Return the occurrences of one simple recurrence rule, ascending.

    ``freq`` is ``"YEARLY"``, ``"MONTHLY"``, ``"WEEKLY"`` or ``"DAILY"``.
    Exactly one of ``count`` / ``until`` must be given. ``byweekday`` entries
    are an ``int`` weekday or a ``(weekday, n)`` ordinal pair (``n`` in
    +/-1..53). Invalid dates such as February 30 never occur because only real
    calendar days are counted (RFC 5545 3.3.10, l. 2382).

    ``byyearday`` is ``None`` or a list of ``int`` in 1..366 / -366..-1; at
    YEARLY it is a further day-of-year filter (1 Jan = 1; negatives count from
    the end of the year, l. 2325-2327). It is an input error for any other
    FREQ (l. 2328-2329). An empty list is like ``None``.

    ``bysetpos`` is ``None`` or a list of ``int`` in 1..366 / -366..-1. It
    selects from the sorted candidates of one FREQ period (year, month, week
    from ``wkst``, day), counted from the start of the period, so candidates
    before ``dtstart`` take part in the positions. Only then are occurrences
    before ``dtstart`` dropped, followed by ``until`` and ``count``.

    ``byweekno`` is ``None`` or a list of ``int`` in 1..53 / -53..-1. At
    YEARLY a day passes when its week number (weeks start at ``wkst``, week 1
    of a week-year is the week containing 4 January, negatives count from the
    end of that week's week-year, l. 2331-2343) is one of them; 53 and -53
    match nothing in a week-year with 52 weeks. The FREQ period stays the
    calendar year, so a day of late December in week 1 of the next week-year
    matches here. It is an input error for any other FREQ (l. 2338-2339) and
    together with an ordinal BYDAY (l. 2315-2316, erratum 1913). An empty list
    is like ``None``.
    """
    if freq not in _FREQS:
        raise ValueError(f"unsupported FREQ {freq!r}")  # RFC 5545 3.3.10, l. 2153
    if (count is None) == (until is None):
        # UNTIL and COUNT MUST NOT occur together, and one is required here to
        # keep the rule finite. RFC 5545 3.3.10, l. 2124-2125, 2270.
        raise ValueError("exactly one of count/until must be set")

    for term in byweekday or ():
        wd, n = term if isinstance(term, tuple) else (term, None)
        if not 0 <= wd <= 6:
            raise ValueError(f"weekday must be in 0..6, got {wd!r}")
        if n is None:
            continue
        if freq in ("DAILY", "WEEKLY"):
            # BYDAY MUST NOT have a numeric value unless FREQ is MONTHLY or
            # YEARLY. RFC 5545 3.3.10, l. 2312-2314.
            raise ValueError(f"ordinal BYDAY {term!r} is not allowed for {freq}")
        if n == 0 or abs(n) > 53:
            # The ordinal is +/-(1..53). RFC 5545 3.3.10, l. 2178 (ordwk).
            raise ValueError(f"BYDAY ordinal must be +/-1..53, got {n!r}")

    yeardays = None
    if byyearday:
        # BYYEARDAY is valid only for FREQ=YEARLY (l. 2328-2329).
        if freq != "YEARLY":
            raise ValueError(
                f"BYYEARDAY is not valid for FREQ {freq!r}")  # l. 2328-2329
        yeardays = []
        for value in byyearday:
            if value == 0 or abs(value) > 366:
                # yeardaynum: +/-1..366 (l. 2197-2200, 2325).
                raise ValueError(
                    f"BYYEARDAY must be +/-1..366, got {value!r}")
            yeardays.append(value)
        # An empty list is like None.
        if not yeardays:
            yeardays = None

    weeknos = None
    if byweekno:
        # BYWEEKNO MUST NOT be used when FREQ is not YEARLY (l. 2338-2339).
        if freq != "YEARLY":
            raise ValueError(f"BYWEEKNO is not valid for FREQ {freq!r}")
        if any(isinstance(term, tuple) for term in byweekday or ()):
            # BYDAY MUST NOT have a numeric value at YEARLY when BYWEEKNO is
            # given (l. 2315-2316, erratum 1913).
            raise ValueError("ordinal BYDAY is not allowed with BYWEEKNO")
        weeknos = []
        for value in byweekno:
            if value == 0 or abs(value) > 53:
                # weeknum: +/-1..53 (l. 2203-2205, 2332-2333).
                raise ValueError(f"BYWEEKNO must be +/-1..53, got {value!r}")
            weeknos.append(value)

    if bysetpos:
        for pos in bysetpos:
            if pos == 0 or abs(pos) > 366:
                # Valid values are 1 to 366 or -366 to -1.
                # RFC 5545 3.3.10, l. 2211-2213, 2376.
                raise ValueError(f"BYSETPOS must be +/-1..366, got {pos!r}")
        if not any((bymonth, bymonthday, byweekday, byhour, byminute,
                    bysecond, yeardays, weeknos)):
            # RFC 5545 3.3.10, l. 2372-2373. BYYEARDAY and BYWEEKNO count as
            # another BYxxx rule part.
            raise ValueError("BYSETPOS needs another BYxxx rule part")

    plain_wd, nth_wd = _split_weekdays(byweekday)
    months = set(bymonth) if bymonth is not None else None
    # Missing BYHOUR/BYMINUTE/BYSECOND are taken from DTSTART.
    # RFC 5545 3.3.10, l. 2388-2393, 2484-2490.
    hours = sorted(byhour) if byhour else [dtstart.hour]
    minutes = sorted(byminute) if byminute else [dtstart.minute]
    seconds = sorted(bysecond) if bysecond else [dtstart.second]

    occurrences: list[datetime] = []
    day = dtstart.date()
    if bysetpos:
        # The first set starts at the beginning of its period, which may lie
        # before DTSTART. RFC 5545 3.3.10, l. 2368-2369.
        day = _period_start(freq, day, wkst)
    pending: list[datetime] = []
    period = _period_start(freq, day, wkst)
    last_day = day + timedelta(days=_MAX_SCAN_DAYS)
    while True:
        if day > last_day:
            raise ValueError("rule did not terminate within 400 years")
        if bysetpos and _period_start(freq, day, wkst) != period:
            # The period just ended: select from its set (l. 2364-2367), drop
            # what precedes DTSTART, then apply UNTIL and COUNT
            # (l. 2418-2420). UNTIL is inclusive, l. 2255-2258.
            for occ in _select_positions(pending, bysetpos):
                if occ >= dtstart and (until is None or occ <= until):
                    occurrences.append(occ)
            pending = []
            period = _period_start(freq, day, wkst)
            if until is not None and day > until.date():
                break
            if count is not None and len(occurrences) >= count:
                break
        if _is_active_day(freq, dtstart, interval, wkst, day):
            if _is_selected_day(freq, dtstart, day, months, bymonthday,
                                yeardays, plain_wd, nth_wd, weeknos, wkst):
                for hour in hours:
                    for minute in minutes:
                        for second in seconds:
                            occ = datetime(day.year, day.month, day.day,
                                           hour, minute, second)
                            if bysetpos:
                                pending.append(occ)
                                continue
                            if occ < dtstart:
                                # Occurrences before DTSTART are never emitted;
                                # see the module docstring.
                                continue
                            if until is not None and occ > until:
                                continue  # UNTIL is inclusive, l. 2255-2258
                            occurrences.append(occ)
        if not bysetpos:
            if until is not None and day >= until.date():
                break  # every later day exceeds an inclusive UNTIL
            if count is not None and len(occurrences) >= count:
                break
        day += timedelta(days=1)

    if count is not None:
        # COUNT is evaluated after the BYxxx parts. RFC 5545 3.3.10, l. 2418-2420.
        occurrences = occurrences[:count]
    return occurrences


def wall_time_exists(wall: datetime, zone: ZoneInfo) -> bool:
    """True if the naive ``wall`` time exists in ``zone``.

    A wall time skipped by a DST gap is mapped to a different wall time when
    it is round-tripped through UTC; normal and ambiguous times round-trip to
    themselves. RFC 5545 3.3.5 (erratum 4271), reading of docs/claims.md R-10.
    """
    aware = wall.replace(tzinfo=zone)
    return (aware.astimezone(timezone.utc).astimezone(zone).replace(tzinfo=None)
            == wall)


def expand_tz(freq: str, dtstart: datetime, *, count: int | None = None,
              until: datetime | None = None, **parts) -> list[datetime]:
    """Return the occurrences of a rule whose ``dtstart`` carries an IANA zone.

    Occurrences arise as wall times in ``dtstart``'s zone (``expand`` on the
    naive wall clock) and are then stamped with that zone at ``fold=0``: a wall
    time in a DST gap still counts (also for ``count``) and means the instant
    with the offset before the gap, an ambiguous one the first occurrence
    (RFC 5545 3.3.5, erratum 4271; docs/claims.md R-10). ``until`` is an instant
    and inclusive: a wall occurrence is kept when its UTC instant is ``<=
    until``. ``parts`` are the keywords of ``expand`` (``interval``, ``wkst``,
    ``bymonth``, ...) and the result is in the generation order of ``expand``.

    ``dtstart.tzinfo`` must be a ``zoneinfo.ZoneInfo``, ``until`` (when given)
    must be aware and the wall time of ``dtstart`` must exist; every other
    input is checked by ``expand``.
    """
    zone = dtstart.tzinfo
    if not isinstance(zone, ZoneInfo):
        raise ValueError(f"dtstart must carry a zoneinfo.ZoneInfo, got {zone!r}")
    if until is not None and until.tzinfo is None:
        raise ValueError("until must be aware (carry a time zone)")
    wall = dtstart.replace(tzinfo=None, fold=0)
    if not wall_time_exists(wall, zone):
        raise ValueError(f"wall time {wall!r} does not exist in {zone.key}")

    if count is not None or until is None:
        # A wall-clock bound: ``expand`` rejects a missing or doubled bound; no
        # instant filter is needed, each wall time is stamped directly.
        return [w.replace(tzinfo=zone, fold=0)
                for w in expand(freq, wall, count=count, until=until, **parts)]

    # ``until`` is an instant: expand the wall clock with a day of slack (more
    # than any wall-to-instant shift) and keep only instants at or before it.
    until_utc = until.astimezone(timezone.utc)
    slack = until.astimezone(zone).replace(tzinfo=None) + timedelta(days=1)
    occurrences: list[datetime] = []
    for naive in expand(freq, wall, until=slack, **parts):
        occ = naive.replace(tzinfo=zone, fold=0)
        if occ.astimezone(timezone.utc) <= until_utc:
            occurrences.append(occ)
    return occurrences


def week_numbers(day: date, wkst: int) -> tuple[int, int]:
    """(positive, negative) week number of the week containing ``day``.

    The week starts on ``wkst`` (Monday = 0) and belongs to the week-year that
    holds at least four of its days, i.e. the year of its fourth day; week 1
    of a week-year is the week containing 4 January of that year (RFC 5545
    3.3.10, l. 2331-2343, WKST l. 2349-2362). The negative number counts from
    the last week of the same week-year, which has 52 or 53 weeks. For
    ``wkst=0`` the positive number is ``date.isocalendar()[1]``.
    """
    week_start = _week_start(day, wkst)
    week_year = (week_start + timedelta(days=3)).year
    first = _week_start(date(week_year, 1, 4), wkst)
    positive = (week_start - first).days // 7 + 1
    next_first = _week_start(date(week_year + 1, 1, 4), wkst)
    weeks = (next_first - first).days // 7
    return positive, positive - weeks - 1


def _period_start(freq, day, wkst):
    """First day of the FREQ period containing ``day``.

    RFC 5545 3.3.10, l. 2366-2369 (the set is one interval of the rule).
    """
    if freq == "YEARLY":
        return date(day.year, 1, 1)
    if freq == "MONTHLY":
        return date(day.year, day.month, 1)
    if freq == "WEEKLY":
        return _week_start(day, wkst)
    return day


def _select_positions(candidates, bysetpos):
    """The ``bysetpos``-th elements of ``candidates``, ascending, once each.

    A negative position counts from the end; one outside the set selects
    nothing. RFC 5545 3.3.10, l. 2377-2380.
    """
    chosen = set()
    for pos in bysetpos:
        index = pos - 1 if pos > 0 else len(candidates) + pos
        if 0 <= index < len(candidates):
            chosen.add(index)
    return [candidates[i] for i in sorted(chosen)]


def _split_weekdays(byweekday):
    """Split BYDAY terms into plain weekdays and ``(weekday, n)`` ordinals."""
    plain, nth = [], []
    for term in byweekday or ():
        if isinstance(term, tuple):
            nth.append(term)
        else:
            plain.append(term)
    return set(plain), nth


def _is_active_day(freq, dtstart, interval, wkst, day):
    """True if ``day`` lies in an active INTERVAL period of ``freq``.

    INTERVAL counts periods of the rule's frequency starting from DTSTART.
    RFC 5545 3.3.10, l. 2247-2253.
    """
    if freq == "DAILY":
        return (day - dtstart.date()).days % interval == 0
    if freq == "MONTHLY":
        months = (day.year - dtstart.year) * 12 + (day.month - dtstart.month)
        return months % interval == 0
    if freq == "YEARLY":
        return (day.year - dtstart.year) % interval == 0
    # WEEKLY: whole weeks measured from the week containing DTSTART.
    # RFC 5545 3.3.10, l. 2349-2362 (WKST).
    weeks = (_week_start(day, wkst) - _week_start(dtstart.date(), wkst)).days
    return (weeks // 7) % interval == 0


def _week_start(day, wkst):
    # RFC 5545 3.3.10, l. 2349-2362: the week starts on ``wkst`` (default MO).
    return day - timedelta(days=(day.weekday() - wkst) % 7)


def _is_selected_day(freq, dtstart, day, months, bymonthday, yeardays,
                     plain_wd, nth_wd, weeknos, wkst):
    """True if the calendar ``day`` passes the BYxxx day rules of ``freq``.

    The Expand/Limit behaviour per frequency is the table of RFC 5545 3.3.10,
    l. 2431-2451 (with the corrected Note 1/Note 2, erratum 3747, l. 2453-2459).
    """
    has_day_rule = bool(bymonthday or plain_wd or nth_wd or yeardays or
                        weeknos)

    # BYMONTH is Limit except at YEARLY where it is Expand; when missing and no
    # day rule expands across months, the month comes from DTSTART.
    # RFC 5545 3.3.10, l. 2434, 2388-2393.
    if freq == "YEARLY":
        if months is not None:
            if day.month not in months:
                return False
        elif not has_day_rule and day.month != dtstart.month:
            return False
    elif months is not None and day.month not in months:
        return False

    if freq == "DAILY":
        # BYMONTHDAY and BYDAY are both Limit at DAILY (l. 2440, 2442).
        if bymonthday and not _monthday_matches(day, bymonthday):
            return False
        if plain_wd and day.weekday() not in plain_wd:
            return False
        return True

    if freq == "WEEKLY":
        # BYDAY is Expand at WEEKLY (l. 2442); the base weekday is DTSTART's.
        allowed = plain_wd if plain_wd else {dtstart.weekday()}
        if day.weekday() not in allowed:
            return False
        # BYMONTHDAY is N/A at WEEKLY (l. 2321-2322, 2440); if given anyway it
        # only restricts, which is not an RFC-conform rule.
        if bymonthday and not _monthday_matches(day, bymonthday):
            return False
        return True

    if freq == "MONTHLY":
        # BYDAY (l. 2442 Note 1, erratum 3747): Limit when BYMONTHDAY present,
        # otherwise special expand; ordinals are within the month.
        if bymonthday:
            if not _monthday_matches(day, bymonthday):
                return False
            if plain_wd or nth_wd:
                return _weekday_matches(day, plain_wd, nth_wd, "month")
            return True
        if plain_wd or nth_wd:
            return _weekday_matches(day, plain_wd, nth_wd, "month")
        # No day rule: base day-of-month from DTSTART, invalid dates skipped.
        # RFC 5545 3.3.10, l. 2382, 2388-2393.
        return day.day == dtstart.day

    # YEARLY (l. 2442 Note 2, errata 3779/1913 in docs/sources/rfc5545-errata.md):
    # ordinal is within the month when BYMONTH is present, otherwise within the
    # year. BYYEARDAY is a further day-of-year filter at YEARLY (l. 2324-2329);
    # together with BYMONTH/BYMONTHDAY/weekday it is the intersection, and as a
    # day rule it keeps the month from being pinned to DTSTART's month.
    # BYWEEKNO is a further day filter in the same intersection (l. 2331-2343,
    # order l. 2418); plain BYDAY only restricts these days (Note 2, l. 2456).
    scope = "month" if months else "year"
    if weeknos and not (bymonthday or plain_wd or nth_wd or yeardays):
        # No BYDAY/BYMONTHDAY/BYYEARDAY: only DTSTART's weekday matches, while
        # BYWEEKNO expands the days (l. 2388-2393).
        plain_wd = {dtstart.weekday()}
    if bymonthday and not _monthday_matches(day, bymonthday):
        return False
    if (plain_wd or nth_wd) and not _weekday_matches(day, plain_wd, nth_wd,
                                                     scope):
        return False
    if not _yearday_matches(day, yeardays):
        return False
    if not _weekno_matches(day, weeknos, wkst):
        return False
    if not has_day_rule:
        # Nothing expanded the days: the day of month comes from DTSTART
        # (l. 2388-2393).
        return day.day == dtstart.day
    return True


def _weekno_matches(day, weeknos, wkst):
    """True if ``day``'s positive or negative week number is in ``weeknos``.

    The number is that of the week containing ``day``, counted in the
    week-year the week belongs to; 53 and -53 therefore match nothing in a
    week-year with 52 weeks (RFC 5545 3.3.10, l. 2331-2343). Without BYWEEKNO
    every day passes.
    """
    if not weeknos:
        return True
    positive, negative = week_numbers(day, wkst)
    return positive in weeknos or negative in weeknos


def _yearday_matches(day, yeardays):
    """True if ``day``'s number in its year is one of ``yeardays``.

    1 Jan = 1; negative values count from the end of the year (-1 = 31 Dec,
    l. 2325-2327). 366/-366 exist only in leap years and match nothing in a
    non-leap year (l. 2324-2327).
    """
    doy = day.timetuple().tm_yday
    length = date(day.year + 1, 1, 1).toordinal() - date(day.year, 1, 1).toordinal()
    if not yeardays:
        # No BYYEARDAY filter: every day passes.
        return True
    for value in yeardays:
        target = value if value > 0 else length + value + 1
        if doy == target:
            return True
    return False


def _monthday_matches(day, bymonthday):
    """True if ``day`` is one of the BYMONTHDAY values of its month.

    Negative values count from the end of the month. RFC 5545 3.3.10,
    l. 2318-2320.
    """
    days_in_month = calendar.monthrange(day.year, day.month)[1]
    for value in bymonthday:
        target = value if value > 0 else days_in_month + value + 1
        if day.day == target:
            return True
    return False


def _weekday_matches(day, plain_wd, nth_wd, scope):
    """True if ``day`` matches a plain weekday or an ordinal ``(wd, n)``."""
    if day.weekday() in plain_wd:
        return True
    for wd, n in nth_wd:
        if day.weekday() == wd and _nth_weekday(day, wd, n, scope) == day:
            return True
    return False


def _nth_weekday(day, wd, n, scope):
    """The date of the ``n``-th weekday ``wd`` in ``day``'s month or year.

    ``None`` when the period has no such day, e.g. a fifth Friday in a month
    with only four (RFC 5545 3.3.10, l. 2303-2309; ordinal scope per errata
    1913/3779). Out-of-range ordinals therefore simply never match a day
    instead of raising.
    """
    if scope == "year":
        return _nth_weekday_of_year(day.year, wd, n)
    days_in_month = calendar.monthrange(day.year, day.month)[1]
    if n >= 1:
        dom = 1 + (wd - date(day.year, day.month, 1).weekday()) % 7 + 7 * (n - 1)
        return date(day.year, day.month, dom) if dom <= days_in_month else None
    dom = days_in_month - (date(day.year, day.month, days_in_month).weekday()
                           - wd) % 7 + 7 * (n + 1)
    return date(day.year, day.month, dom) if dom >= 1 else None


def _nth_weekday_of_year(year, wd, n):
    """The date of the ``n``-th weekday ``wd`` in ``year`` (RFC l. 2303-2309)."""
    jan1 = date(year, 1, 1)
    length = date(year + 1, 1, 1).toordinal() - jan1.toordinal()
    if n >= 1:
        doy = 1 + (wd - jan1.weekday()) % 7 + 7 * (n - 1)
        return jan1 + timedelta(days=doy - 1) if doy <= length else None
    dec31 = jan1 + timedelta(days=length - 1)
    doy = length - (dec31.weekday() - wd) % 7 + 7 * (n + 1)
    return jan1 + timedelta(days=doy - 1) if doy >= 1 else None
