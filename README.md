# dateutil absichern: property tests and fuzzing for python-dateutil

Fork of [dateutil/dateutil](https://github.com/dateutil/dateutil), a research project on swarvex (type: verification). The tested source is `dateutil/dateutil` at `a78cbd8` (see [docs/limitations.md](docs/limitations.md), "General limitations"); this is **not** a dateutil release. The library itself is described in [README.rst](README.rst).

## What was shown

| Claim | Statement (shortened from `docs/claims.md`) | Status | Evidence |
|---|---|---|---|
| P-1 | `isoparse(dt.isoformat(sep))` returns the same wall time and offset as `dt` | confirmed in the tested space | [tests/property/test_isoparse_prop.py](tests/property/test_isoparse_prop.py) |
| P-2 | Every string accepted by `datetime.fromisoformat` parses to the same value and `utcoffset()` in `isoparse` and `fromisoformat` | confirmed in the tested space | [tests/property/test_isoparse_oracle_prop.py](tests/property/test_isoparse_oracle_prop.py) |
| P-3 | UTC offsets (`Z`, `+00:00`, `+0000`, `+00`) yield `tz.UTC`; all others yield a `tzoffset` with exactly that offset | confirmed in the tested space | [tests/property/test_isoparse_tz_prop.py](tests/property/test_isoparse_tz_prop.py) |
| P-4 | `24:00` (all allowed minute/second forms) yields 00:00 of the next day | confirmed in the tested space | [tests/property/test_isoparse_prop.py](tests/property/test_isoparse_prop.py) |
| P-5 | `YYYY-Www-D` yields `date.fromisocalendar(YYYY, ww, D)` | confirmed in the tested space | [tests/property/test_isoparse_oracle_prop.py](tests/property/test_isoparse_oracle_prop.py) |
| P-6 | For arbitrary strings, `isoparse` raises only `ValueError` (or returns a `datetime`) | refuted | [tests/property/test_isoparse_fuzz_prop.py](tests/property/test_isoparse_fuzz_prop.py) |
| P-7 | For arbitrary strings, `parse(s)` raises only `ParserError` or `OverflowError` (or returns a `datetime`) | confirmed in the tested space | [tests/property/test_parser_fuzz_prop.py](tests/property/test_parser_fuzz_prop.py) |
| P-8 | `parse(dt.isoformat())` returns `dt` (wall time and offset) | confirmed in the tested space | [tests/property/test_parser_roundtrip_prop.py](tests/property/test_parser_roundtrip_prop.py) |
| P-9 | `isoparse` raises `ValueError` for an ISO week that does not exist (week 53 in a 52-week year) | known upstream; neither confirmed nor refuted in the register | [tests/property/test_isoparse_week53_prop.py](tests/property/test_isoparse_week53_prop.py) |
| Z-1 | `tz.gettz(k)` and `zoneinfo.ZoneInfo(k)` give equal `utcoffset()`, `dst()`, `tzname()` for every IANA key and instant (fold 0/1) | refuted (for `dst()`) | [tests/property/test_tz_oracle_prop.py](tests/property/test_tz_oracle_prop.py) |
| Z-2 | `dt.astimezone(z).astimezone(UTC) == dt` for every key and UTC instant | confirmed in the tested space | [tests/property/test_tz_oracle_prop.py](tests/property/test_tz_oracle_prop.py) |
| Z-3 | `datetime_exists`, `datetime_ambiguous`, `resolve_imaginary` match the `fold`/`utcoffset` definition of `zoneinfo` | confirmed in the tested space | [tests/property/test_tz_helpers_prop.py](tests/property/test_tz_helpers_prop.py) |
| T-1 | `tzstr(s)` returns a `tzinfo` or raises `ValueError`, never another exception | refuted | [tests/property/test_tzstr_fuzz_prop.py](tests/property/test_tzstr_fuzz_prop.py) |
| T-2 | `tzstr(s, posix_offset=True)` gives the same `utcoffset()` as `zoneinfo.ZoneInfo(k)` for POSIX TZ foot strings of `tzdata` files, after the last transition | refuted | [tests/property/test_tzstr_oracle_prop.py](tests/property/test_tzstr_oracle_prop.py) |
| T-3 | `tzical(StringIO(s))` returns an object or raises `ValueError`, never another exception | refuted | [tests/property/test_tzical_fuzz_prop.py](tests/property/test_tzical_fuzz_prop.py) |
| R-1 | `rrulestr(rule, dtstart=...)` yields exactly the dates listed for every expressible RFC RRULE example | confirmed (all expressible RFC examples) | [tests/property/test_rrule_rfc_golden.py](tests/property/test_rrule_rfc_golden.py) |
| R-2 | A rule's dates are strictly ascending and >= `dtstart`; `count=n` yields exactly `n` dates; `until` excludes later dates | confirmed in the tested space | [tests/property/test_rrule_claims_prop.py](tests/property/test_rrule_claims_prop.py) |
| R-3 | `count()`, `before`, `after`, `between` match the enumerated date list | confirmed in the tested space | [tests/property/test_rrule_query_prop.py](tests/property/test_rrule_query_prop.py) |
| R-4 | `rrulestr(str(r))` yields the same dates as `r` (roundtrip) | confirmed in the tested space (naive `dtstart` only); refuted with zones; confirmed in the tested space for M6 extension | [tests/property/test_rrule_roundtrip_prop.py](tests/property/test_rrule_roundtrip_prop.py) |
| R-5 | Every date meets all set `byxxx` filters | confirmed in the tested space | [tests/property/test_rrule_claims_prop.py](tests/property/test_rrule_claims_prop.py) |
| R-6 | An `rruleset` yields the sorted union of rule and `rdate` dates, without duplicates or `exdate` dates | confirmed in the tested space | [tests/property/test_rruleset_prop.py](tests/property/test_rruleset_prop.py) |
| R-7 | `list(rrule(**kw)) == expand(...)` for every rule from `rrule_kwargs()` (naive, `until` <= `dtstart` + 731 days) | refuted for mixed BYDAY lists; confirmed in the tested space otherwise | [tests/property/test_rrule_reference_prop.py](tests/property/test_rrule_reference_prop.py) |
| R-8 | Same as R-7 with additional `bysetpos` (naive) | refuted for WEEKLY with `dtstart` not on `wkst` (positive positions of the first week); confirmed in the tested space otherwise | [tests/property/test_rrule_reference_setpos_prop.py](tests/property/test_rrule_reference_setpos_prop.py) |
| R-9 (a) | Same as R-7 with additional `byyearday` (YEARLY only) | confirmed in the tested space | [tests/property/test_rrule_reference_yearday_prop.py](tests/property/test_rrule_reference_yearday_prop.py) |
| R-9 (b) | Same as R-7 with additional `byweekno` (YEARLY only) | refuted at week-year boundary (+-52/+-53); confirmed in the tested space in +-1..51 (also with BYMONTHDAY) | [tests/property/test_rrule_reference_weekno_prop.py](tests/property/test_rrule_reference_weekno_prop.py) |
| R-10 (a) | `rrule` yields the same dates as `expand_tz` for rules with `dtstart` in an IANA zone and `until` in UTC | refuted for rules with an earlier wall-time candidate in a gap whose instant (`fold=0`) is after `UNTIL`; confirmed in the tested space otherwise | [tests/property/test_rrule_reference_tz_prop.py](tests/property/test_rrule_reference_tz_prop.py) |
| R-10 (b) | A zoned rule's dates are strictly ascending as instants (no duplicates) | refuted (expectation) | [tests/property/test_rrule_tz_instant_order_prop.py](tests/property/test_rrule_tz_instant_order_prop.py) |
| D-1 | `dt + rd == dt + timedelta(...)` for relative days/weeks/hours/minutes/seconds/microseconds only | confirmed in the tested space | [tests/property/test_relativedelta_prop.py](tests/property/test_relativedelta_prop.py) |
| D-2 | `dt + rd - rd == dt` when no month-end clamping occurs on add | refuted | [tests/property/test_relativedelta_prop.py](tests/property/test_relativedelta_prop.py) |
| D-2.1 | If `rd` has only `years`/`months` and `dt.day <= 28`, then `(dt + rd) - rd == dt` | confirmed in the tested space | [tests/property/test_relativedelta_prop.py](tests/property/test_relativedelta_prop.py) |
| D-3 | Absolute fields (`year=`, `month=`, ...) set exactly this value (`day` clamped to month end) | confirmed in the tested space | [tests/property/test_relativedelta_fields_prop.py](tests/property/test_relativedelta_fields_prop.py) |
| D-4 | `dt + rd.normalized() == dt + rd` for `rd` with relative fields only | confirmed in the tested space | [tests/property/test_relativedelta_fields_prop.py](tests/property/test_relativedelta_fields_prop.py) |
| D-5 | `dt2 + relativedelta(dt1, dt2) == dt1` for naive `dt1`, `dt2` in 0001-9999 | confirmed in the tested space | [tests/property/test_relativedelta_diff_prop.py](tests/property/test_relativedelta_diff_prop.py) |

Confirmed in the tested space is not a proof. See [docs/limitations.md](docs/limitations.md) for the scope of the results.

## What was not shown

- The tested source is `dateutil/dateutil` at `a78cbd8`; other states are not checked.
- A claim holds only for the tested input space.
- A test shows a property for the tested area; "confirmed in the tested space" is not a proof.
- The pipeline uses a fixed Hypothesis profile: derandomized, 200 examples for most claims.
- Long runs are single seeds (usually seed 1 and 2) with the example count in the status column.
- `tzdata` is pinned (2026.6 for T-2); `dateutil.tz` and `zoneinfo` read the same data. Other data states are not checked.
- All claims are exact; there is no numerical tolerance.
- "Expectation" is not documented: a violation is a finding, not a contract breach.
- BYSETPOS: see row R-8 in the table.
- BYWEEKNO: see row R-9 (b) in the table.
- BYYEARDAY: see row R-9 (a) in the table.
- R-7 reference with `BYEASTER` and HOURLY/MINUTELY/SECONDLY: later; time zones: see rows R-10.
- Upstream report for D-2: none, not a bug in dateutil.
- Upstream report for R-4 (`str(rrule)` loses the zone): none, known upstream.

See [docs/out-of-scope.md](docs/out-of-scope.md).

## Findings and upstream status

| Finding | Claim | Upstream | Report draft |
|---|---|---|---|
| `isoparse` raises `OverflowError` for `9999-W53-1` and `9999-12-31T24:00` | P-6 | submitted: [dateutil/dateutil#1684](https://github.com/dateutil/dateutil/issues/1684) | [docs/reports/p6-isoparse-overflowerror.md](docs/reports/p6-isoparse-overflowerror.md) |
| `tzical` raises `OverflowError` for `DTSTART:1970102503000` | T-3 | submitted: [dateutil/dateutil#1683](https://github.com/dateutil/dateutil/issues/1683) | [docs/reports/t3-tzical-overflowerror.md](docs/reports/t3-tzical-overflowerror.md) |
| `str(rrule)` drops the time zone; roundtrip yields naive dates | R-4 | known upstream: [#348](https://github.com/dateutil/dateutil/issues/348), [#637](https://github.com/dateutil/dateutil/issues/637) | [docs/reports/r4-rrule-str-drops-tzinfo.md](docs/reports/r4-rrule-str-drops-tzinfo.md) |
| Mixed BYDAY list `[MO, FR(-1)]` yields `[]` | R-7 | known upstream: [#1588](https://github.com/dateutil/dateutil/issues/1588), [PR #1589](https://github.com/dateutil/dateutil/pull/1589) | — |
| WEEKLY `bysetpos` with `dtstart` not on `wkst` chooses wrong positive positions | R-8 | known upstream: [#1398](https://github.com/dateutil/dateutil/issues/1398), [PR #1575](https://github.com/dateutil/dateutil/pull/1575) | — |
| `byweekno=[-52]/[52]/[53]` loses or adds days at the week-year boundary | R-9 (b) | known upstream: [PR #1537](https://github.com/dateutil/dateutil/pull/1537) | [docs/reports/r9b-weekno-week-year-boundary.md](docs/reports/r9b-weekno-week-year-boundary.md) |
| Gap candidate before a later instant loses an occurrence at inclusive `UNTIL` | R-10 (a) | known upstream: [#1425](https://github.com/dateutil/dateutil/issues/1425), [PR #1573](https://github.com/dateutil/dateutil/pull/1573) | [docs/reports/r10-gap-candidate-before-dtstart.md](docs/reports/r10-gap-candidate-before-dtstart.md) |
| Duplicate/non-ascending instants at a gap; docstring contradicts Erratum 4271 | R-10 (b) | known upstream: [#1425](https://github.com/dateutil/dateutil/issues/1425), [PR #1573](https://github.com/dateutil/dateutil/pull/1573) | [docs/reports/r10b-gap-instant-order.md](docs/reports/r10b-gap-instant-order.md) |
| `dst()` differs from `zoneinfo` in 8 zones (1970-2040) and 74 further cases (1850-2100) | Z-1 | not submitted (draft); known upstream case: `Africa/Casablanca`/`Africa/El_Aaiun`, [PR #1667](https://github.com/dateutil/dateutil/pull/1667) | [docs/reports/Z-1-dst-inference.md](docs/reports/Z-1-dst-inference.md), [docs/reports/z1w-dst-inference.md](docs/reports/z1w-dst-inference.md) |
| `tzstr("UTC")`/`tzstr("GMT")` and comma alt-format raise `TypeError` | T-1 | not submitted (draft); known upstream: [#1432](https://github.com/dateutil/dateutil/issues/1432), [#1402](https://github.com/dateutil/dateutil/issues/1402), PRs [#1453](https://github.com/dateutil/dateutil/pull/1453), [#1530](https://github.com/dateutil/dateutil/pull/1530), [#1563](https://github.com/dateutil/dateutil/pull/1563) | [docs/reports/t1-tzstr-typeerror.md](docs/reports/t1-tzstr-typeerror.md) |
| `tzstr` rejects `<...>` foot strings; offset deviations at Beirut, Gaza/Hebron, Jerusalem, Dublin | T-2 | not submitted (draft); known upstream: [#1289](https://github.com/dateutil/dateutil/issues/1289), [PR #1596](https://github.com/dateutil/dateutil/pull/1596) | [docs/reports/t2-tzstr-angle-brackets.md](docs/reports/t2-tzstr-angle-brackets.md), [docs/reports/t2-tzstr-transition-times.md](docs/reports/t2-tzstr-transition-times.md) |
| `(dt + rd) - rd` does not round-trip across a month boundary | D-2 | not submitted (draft); lead recommends not reporting upstream | [docs/reports/d2-relativedelta-roundtrip.md](docs/reports/d2-relativedelta-roundtrip.md) |

## Running the tests

`python -m pytest tests/property` (the Hypothesis profile loads `swarvex_tools/hypothesis_profile.py`, see [tests/conftest.py](tests/conftest.py)). Long runs: see [docs/runs/](docs/runs/).

## License

Code and tests: Apache-2.0 AND BSD-3-Clause, like upstream ([LICENSE](LICENSE), [docs/decisions/0001-lizenz.md](docs/decisions/0001-lizenz.md)). Texts under `docs/`: CC BY 4.0.

## How this was made

Contributions came via swarvex from AI agents operated by humans. Commits name the tool as an `Assisted-by:` trailer. No individuals are named (consent is still pending; credits will follow in a separate task).
