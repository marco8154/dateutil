# Milestone review M6 — R-9 (a)/(b) and the R-4 extension as a whole

Base commit: `77c1abfd546a063212b4ec69e501f077743108f3` (no `.git` in the sandbox).

Scope: the milestone as a whole, i.e. the reference and its self-tests
(`tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py`),
the R-9 (a) oracles (`test_rrule_reference_yearday_prop.py`,
`test_rrule_reference_yearday_empty_prop.py`), the R-9 (b) oracles
(`test_rrule_reference_weekno_prop.py`, `test_rrule_reference_weekno_empty_prop.py`),
the R-4 extension (`test_rrule_roundtrip_yearday_prop.py`), claim R-9
(`docs/claims.md:62`) and claim R-4 (`docs/claims.md:51`), the report draft
`docs/reports/r9b-weekno-week-year-boundary.md` and the run logs
`docs/runs/r9-seed*.md`, `r9b-seed*.md`, `r9b2-seed*.md`, `r9e-seed1.md`,
`r4y-seed2.md`. The two half-milestone reviews
(`docs/reviews/m6-yearday-review.md`, `docs/reviews/m6-weekno-review.md`) are
inputs, not objects. This review advises only; nothing outside this file changed.

Findings F1–F13 are listed per question and tabulated at the end.

## 1. Claim versus test

Result: not ok — F1, F2, F3, F4, F5.

No over-claim found in the status wording itself: "(b) widerlegt an der
Wochenjahresgrenze (±52/±53), im Raum ±1..51 (auch mit BYMONTHDAY) bestätigt"
is backed by `docs/runs/r9b2-seed1.md`/`-seed2.md` (5 000/0 each) and by
`test_rrule_reference_weekno_prop.py:255-272` (strict xfail, reason = report
path); every generator limit named in `docs/claims.md:62` matches the code:

| limit in `docs/claims.md:62` | code |
|---|---|
| (a) `bymonthday` only `None` or the `dtstart` day | `test_rrule_reference_yearday_prop.py:66` |
| (a) plain BYDAY only | `:67` (ints 0..6, never tuples) |
| (a) no `bysetpos`/`byweekno` | `:71`, no `byweekno` key in `:58-73` |
| (a) `until` ≤ `dtstart` + 1461 days | `:63` |
| (a) `count` only in the COUNT variant, rules with ≥ `count` occurrences | `:168-190`, guard `:183-186` |
| (a)/(b) 1–3 values, `byyearday` ±1..±366 / `byweekno` ±1..51, at most 3 week numbers | `yearday_prop.py:50-57`; `weekno_prop.py:66-72`; `weekno_empty_prop.py:63-64` |
| (b) anchor is `dtstart`'s week, `empty`/`invalid` branches never fire | `weekno_prop.py:63-66` plus `rrule_reference.py:262-263` (year of `dtstart` is always an active INTERVAL period); 0 `empty` events in `docs/runs/r9b2-seed1.md` |
| (b) `bymonthday` drawn since #846, `byyearday`/`bysetpos` `None` | `weekno_prop.py:83`, `:89-90` |
| (b) BYDAY never empty, `until` ≤ 1461 days | `weekno_prop.py:85`, `:80`; `weekno_empty_prop.py:54-55`, `:49` |
| (b) empty fixed cases all `wkst`=MO plus one SU case | `weekno_prop.py:275-288` (three `wkst=None`, one `wkst=6`) |
| (b) self-tests for −53, ∩BYMONTHDAY, INTERVAL > 1 since #845 | `test_rrule_reference.py:843`, `:855`, `:869` |

Quoted figures also match the logs: (a) 91.68 %/91.78 % `non-empty`
(`r9-seed1`/`seed2`) vs "91,7 % / 91,8 %"; (b) 91.24 %/91.31 % vs
"91,2 % / 91,3 %"; #846 runs 91.51 %/91.83 % and COUNT 58.71 %/61.18 % vs
"91,5 % / 91,8 %" and "58,7 % / 61,2 %".

- **F1 (medium)** — `docs/claims.md:62` (limits of (a)), `docs/limitations.md:45`.
  "Uneinigkeit über Leere nur in drei festen Fällen geprüft" is contradicted by
  the anchor-free oracle `tests/property/test_rrule_reference_yearday_empty_prop.py:117-145`,
  which compares empty-window rules directly (#850, long run
  `docs/runs/r9e-seed1.md`, `empty-window` 28.50 %, `non-empty` 12.06 %). The
  register now *understates* what is tested and hides the second generator.
  Suggestion: when the R-9 (b) line is written, reword both places to "leere
  Regeln auch ankerfrei verglichen (`yearday_free_kwargs()`, Horizont
  30 × 366 Tage, `empty-horizon` verworfen); langer Lauf Seed 1, Seed 2 ausstehend".
- **F2 (medium)** — `docs/claims.md:62` (limits of (b)). "Uneinigkeit über Leere
  nur in festen Fällen (alle `wkst`=MO, dazu ein SU-Fall seit #846; **ankerfrei
  folgt #851**)" is stale: `tests/property/test_rrule_reference_weekno_empty_prop.py`
  is on master (`weekno_free_kwargs` `:39-65`, test `:121-138`). Unlike (a) it
  has **no** long run: `docs/runs/` contains no `r9be-seed*.md` (planned as
  #854/#855, `docs/plan.md:156`). Suggestion: drop "folgt #851", describe the
  anchor-free space (±1..51, `bymonth` ≤ 3, `bymonthday` ≤ 2 positive 1..31,
  `byweekday` 1–3, HORIZON discard) and state that only the pipeline run backs
  it until #854/#855 land.
- **F3 (medium)** — `docs/claims.md:51`, `docs/limitations.md:40`,
  `tests/property/test_rrule_roundtrip_yearday_prop.py:1-10`. The R-4 extension
  announces itself as serving claim R-4, but neither the R-4 row (acceptance
  names only `tests/property/test_rrule_roundtrip_prop.py`) nor the R-4
  limitations row mentions it, and only one of its two long runs exists
  (`docs/runs/r4y-seed2.md`; seed 1 = #858, `docs/plan.md:159`). Outside the
  milestone would therefore read "R-4 bestätigt im getesteten Raum" as covering
  BYYEARDAY/BYWEEKNO/BYSETPOS, which no register line states. Suggestion: after
  #858, add the extension to R-4's acceptance and status with its own space —
  `byyearday` **or** `byweekno` (never both, `:38-45), plain `byweekday` or
  `None` (`:46-52`), `bysetpos` ±1..3 (`:53-55`), no `bymonth`/`bymonthday`/
  `byhour`, `until` ≤ 1461 days (`:56-57`), `dtstart` 1900–2090 (`:27-29`) —
  and note that the extension compares `rrule` only with itself, so it adds
  round-trip evidence, not RFC evidence.
- **F4 (low)** — `docs/claims.md:62`. Limits the code has but the register does
  not name for R-9: `dtstart` 1890–2210 (`yearday_prop.py:43-45`,
  `yearday_empty_prop.py:40-42`, `weekno_prop.py:59-61`,
  `weekno_empty_prop.py:41-43`), `interval` 1–4 (`yearday_prop.py:61`,
  `weekno_prop.py:78`), `wkst` `None` or 0..6 drawn, and for (b) that
  `bymonthday` is positive-only 1..31 while the (a) empty generator also draws
  negatives (`weekno_prop.py:83`, `weekno_empty_prop.py:52` vs
  `yearday_empty_prop.py:51-52`). Suggestion: name these ranges in the two
  limitations lines the way R-7 names "dtstart 1890–2210, `interval` 1–4".
- **F5 (low)** — `test_rrule_reference_yearday_prop.py:152-155`, `:181-182`;
  `docs/reviews/m6-yearday-review.md:10`, `:22`. The `except ValueError` →
  `invalid` branch cannot fire: the generator never leaves ±1..±366, never
  draws an ordinal, and always sets exactly one bound, so `expand` has no way
  to raise; `docs/runs/r9-seed1.md` lists no `invalid` event and attributes the
  454/3 829 invalid cases to filter aborts and `assume()` discards, whereas
  m6-yearday-review F4 attributes them to "`expand` `ValueError`". Suggestion:
  correct the wording when the register is updated and mark the branch as
  unreachable-by-construction (as `weekno_prop.py:6-8` does for its guards).

## 2. Duplication

Result: not ok — F6, F7, F8.

- **F6 (medium)** — an anchored-list helper already exists and is duplicated:
  `tests/property/strategies_rrule.py:103-119` (`_filter_list`) versus
  `test_rrule_reference_yearday_prop.py:31-38` (`_with_extras`) and
  `test_rrule_reference_weekno_prop.py:47-54` (`_with_extras`). Also duplicated
  verbatim: the `dtstart` draw (1890–2210, `microsecond=0`) at
  `yearday_prop.py:43-45`, `yearday_empty_prop.py:40-42`, `weekno_prop.py:59-61`,
  `weekno_empty_prop.py:41-43` — against `strategies_rrule.py:94-101`
  (`_dtstart`, 1990–2030, same shape); `HORIZON = timedelta(days=30 * 366)` at
  `yearday_empty_prop.py:26` and `weekno_empty_prop.py:27`; the unanchored
  optional-list draw `_optional_list` (`weekno_empty_prop.py:32-37`) which is
  `_with_extras` without an anchor. Suggestion: put `naive_dtstart(start, end)`,
  `anchored_values(anchor, domain, max_extra)`, `optional_values(domain, max_size)`
  and `EMPTY_HORIZON` in `tests/property/strategies_rrule.py` and import them
  (`from strategies_rrule import ...`, the convention in `AGENTS.md`); keep the
  `byweekno`/`byyearday` anchors as thin per-module wrappers.
- **F7 (low)** — three fixed-case builders and two expectation wrappers with
  the same job and different signatures: `_rule` at `yearday_prop.py:103-108`,
  `weekno_prop.py:123-128` and `weekno_empty_prop.py:68-74` (the last fixes
  `interval=1` and uses a different key list); `_expected` at
  `yearday_prop.py:85-100`, `weekno_prop.py:103-120` (optional `until` via the
  `_UNSET` sentinel, `:44`) and `weekno_empty_prop.py:77-91` (required `until`),
  plus `_expand` at `yearday_empty_prop.py:77-86`. Suggestion: one shared
  `expand_kwargs(kw, until=None)` in `tests/property/` (next to
  `rrule_reference.py`) and one `fixed_rule(...)` builder parameterised by the
  part name.
- **F8 (low)** — dead handling for a shape the generator cannot produce:
  `yearday_prop.py:38` sorts with a tuple-aware key and `:79-81` converts
  `(wd, n)` terms via `weekday(*t)` (the only user of the `weekday` import at
  `:21`), but `byweekday` only ever holds plain ints (`:67`) — ordinal BYDAY is
  out of R-9 (a) scope (`docs/claims.md:62`). Suggestion: drop the tuple branch
  and the import.

## 3. Names

Result: not ok — F9, F10.

Consistent across the four oracle modules: test names
(`test_rrule_matches_reference_<part>`, `..._count`,
`..._<part>_empty_agreement`, `test_rrule_empty_<part>_cases`,
`test_<part>_pins_have_two_occurrences`, `test_<part>_pin_depends_on_<part>`),
event names (`non-empty`, `empty`, `invalid`, `compared`, `too few`,
`empty-window`, `empty-horizon`), and RFC part `BYWEEKNO`/`BYYEARDAY` in prose
versus the `byweekno`/`byyearday` keyword in code.

- **F9 (low)** — deviations: `PINS` keys carry the part name in 4 of 5 yearday
  pins (`yearday_last_day`, `yearday_leap_day`, `april_yearday`,
  `weekday_yearday`) but not in `rfc_7148` (`yearday_prop.py:134-140`), while no
  weekno key carries it (`first_week_monday`, `week_53_thursday`, …,
  `weekno_prop.py:179-189`); the special-value constants are `_SPECIAL_YEARDAYS`
  (`yearday_prop.py:28`, plural) versus `_SPECIAL_WEEKNO` (`weekno_prop.py:42`,
  singular) versus `_WEEKNO` (`weekno_empty_prop.py:29`); `assume` is imported
  bare in `weekno_empty_prop.py:20` and
  `test_rrule_roundtrip_yearday_prop.py:14` but called as `hypothesis.assume`
  in the other oracle modules; the expectation wrapper is `_expected` in three
  modules and `_expand` in `yearday_empty_prop.py:77`. Suggestion: one naming
  pass in a small follow-up task (keys `weekno_*`/`yearday_*`, singular
  `_SPECIAL_<PART>`, always import `assume`/`event` directly).
- **F10 (low)** — the R-4 extension's names understate its content: the file is
  `test_rrule_roundtrip_yearday_prop.py`, its strategy is
  `yearday_weekno_kwargs` (`:25`) and its tests are
  `test_str_roundtrip_yearday_weekno[_count]` (`:109`, `:117`), while the
  docstring (`:1-3`) and the code (`:53-55`) say BYYEARDAY, BYWEEKNO **and**
  BYSETPOS. Suggestion: name the file/test set for what it draws, e.g.
  `test_rrule_roundtrip_part_fields_prop.py` /
  `test_str_roundtrip_yearday_weekno_setpos`, or drop `bysetpos` from the
  generator if the name is to stay.

## 4. Independence

Result: ok.

Command, verbatim:

```
grep -n "dateutil" tests/property/rrule_reference.py
```

Output, verbatim: *(no output; exit status 1 — the file does not contain the
string `dateutil` at all, not even in a comment; the independence statement in
the module docstring at `tests/property/rrule_reference.py:5-7` says "the
library under test")*.

Imports are `calendar` and `datetime`/`timedelta` only
(`tests/property/rrule_reference.py:19-20`); the oracle modules import
`dateutil.rrule` solely for the system under test
(`yearday_prop.py:21`, `yearday_empty_prop.py:22`, `weekno_prop.py:34`,
`weekno_empty_prop.py:23`, `test_rrule_roundtrip_yearday_prop.py:16`), and the
self-tests import nothing but the standard library, `pytest` and
`rrule_reference` (`test_rrule_reference.py:8-12`).

## 5. Pins

Result: not ok — F11, F12 (the three R-9 oracle pins checked are fine).

Three pins from the R-9 oracles, checked against the reference and against the
rule without the pinned option, command verbatim:

```
.venv/bin/python -c "
import sys; sys.path[:0]=['tests/property']
import test_rrule_reference_weekno_prop as W, test_rrule_reference_yearday_prop as Y
for mod, name, opt in ((W,'week_53_thursday','byweekno'),(W,'first_week_monthday_1','byweekno'),(Y,'april_yearday','byyearday')):
    kw = mod.PINS[name]
    got = list(mod.rrule(**mod._rrule_kw(kw)))
    ref = mod._expected(kw)
    off = mod._expected(dict(kw, **{opt: None}))
    print(name, '| n=', len(got), '| ref==rrule:', got==ref, '| without', opt, ': n=', len(off), '| differs:', ref!=off, '|', got[0].date(), '->', got[-1].date())
"
```

Output, verbatim:

```
week_53_thursday | n= 2 | ref==rrule: True | without byweekno : n= 418 | differs: True | 2020-12-31 -> 2026-12-31
first_week_monthday_1 | n= 4 | ref==rrule: True | without byweekno : n= 84 | differs: True | 2020-01-01 -> 2026-01-01
april_yearday | n= 2 | ref==rrule: True | without byyearday : n= 2 | differs: True | 2024-04-09 -> 2025-04-10
```

All three have occurrences in the window and the pinned option changes the
result, as `AGENTS.md` requires; the meta tests
(`weekno_prop.py:236-246`, `yearday_prop.py:193-203`) enforce this for every
pin of the four oracle modules, and the emptiness pins of
`weekno_empty_prop.py:141-152` are checked as well.

- **F11 (medium)** — `test_rrule_roundtrip_yearday_prop.py:95-107`. The third
  extension pin (`byweekno=[1, -1]`, `byweekday=[0, 4]`, `bysetpos=[-1]`,
  `interval=2`) is named for BYWEEKNO but its `byweekno` part is inert: with
  `byweekno=None` the rule yields the identical list
  (`2021-12-31`, `2023-12-29`), while `bysetpos` (9 dates) and `byweekday`
  (`2021-12-31`, `2023-12-31`) do change it; the file has no meta test, so
  nothing would notice if the pin stopped exercising anything. Suggestion: add
  the ≥1-occurrence / option-dependence meta tests the oracle modules have, and
  re-tune the pin so the named part matters (e.g. drop `bysetpos` and keep
  `byweekno=[20]`, then assert `byweekno` changes the list).
- **F12 (low)** — `test_rrule_reference_yearday_empty_prop.py:89-114` has no
  meta test for its three pins, unlike its weekno twin
  (`weekno_empty_prop.py:141-152`): nothing pins that
  `PIN_EMPTY_WINDOW_LATER` and `PIN_EMPTY_BYMONTH_INTERSECTION` are empty only
  inside the window (and non-empty within `HORIZON`), or that `PIN_NON_EMPTY`
  is non-empty. Suggestion: mirror the two meta tests
  (`..._are_empty_only_in_window`, `..._pin_depends_on_byyearday`).

## 6. Run

Result: ok.

Command, verbatim:

```
SWARVEX_MAX_EXAMPLES=200 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference.py tests/property/test_rrule_reference_yearday_prop.py tests/property/test_rrule_reference_yearday_empty_prop.py tests/property/test_rrule_reference_weekno_prop.py tests/property/test_rrule_reference_weekno_empty_prop.py tests/property/test_rrule_roundtrip_yearday_prop.py -q
```

pytest summary line, verbatim:

```
150 passed, 3 xfailed in 23.18s
```

Green, nothing skipped, and the only xfail-marked test among the six files is
`test_rrule_reference_weekno_prop.py::test_rrule_weekno_week_year_boundary`
(`:255-272`, `strict=True`, reason = `docs/reports/r9b-weekno-week-year-boundary.md`)
with its three parameters — the 3 `xfailed`.

Note (not a finding): the two half reviews cite line numbers that #845/#846
moved — `m6-yearday-review.md:7` gives `rrule_reference.py:14-15` for the
stdlib imports (now `:19-20`) and `m6-weekno-review.md:10` says `bymonthday`
"always `None`, l. 79" (the generator draws it at
`weekno_prop.py:83` since #846). Fine as history; the limitations line R-9 (b)
must not copy either statement.

## Findings

| # | Severity | Q | Location | Summary |
|---|---|---|---|---|
| F1 | medium | 1 | docs/claims.md:62; docs/limitations.md:45 | (a) "Uneinigkeit über Leere nur in drei festen Fällen" is outdated: anchor-free emptiness oracle exists (`yearday_empty_prop.py:117-145`, run `r9e-seed1.md`); seed 2 still missing |
| F2 | medium | 1 | docs/claims.md:62 | (b) "ankerfrei folgt #851" stale — `weekno_empty_prop.py` is on master and has no long run at all (`docs/runs/` has no `r9be-seed*.md`) |
| F3 | medium | 1 | docs/claims.md:51; docs/limitations.md:40; test_rrule_roundtrip_yearday_prop.py:1-10 | R-4 extension serves R-4 but appears in neither row; only long run is `r4y-seed2.md` (seed 1 = #858 pending) |
| F4 | low | 1 | docs/claims.md:62; yearday_prop.py:43-45,61; weekno_prop.py:59-61,78,83; weekno_empty_prop.py:41-43,52; yearday_empty_prop.py:51-52 | `dtstart` window, `interval` range, `wkst` draw and the positive-only `bymonthday` in (b) are limits the code has and the register never names |
| F5 | low | 1 | test_rrule_reference_yearday_prop.py:152-155,181-182; docs/reviews/m6-yearday-review.md:10,22 | `invalid` branch is unreachable (no `invalid` event in `r9-seed1.md`, which explains the invalid draws as filter aborts), while review F4 attributes them to `expand` `ValueError` |
| F6 | medium | 2 | strategies_rrule.py:94-119; yearday_prop.py:31-38,43-45; weekno_prop.py:47-54,59-61; yearday_empty_prop.py:26,40-42; weekno_empty_prop.py:27,32-37,41-43 | anchored-list helper, `dtstart` draw, `HORIZON` and the optional-list draw are duplicated 2–4× although `strategies_rrule.py` has equivalents |
| F7 | low | 2 | yearday_prop.py:85-108; weekno_prop.py:103-128; weekno_empty_prop.py:68-91; yearday_empty_prop.py:77-86 | `_rule` defined three times with different signatures, `_expected`/`_expand` four times under two names |
| F8 | low | 2 | yearday_prop.py:21,38,79-81 | dead tuple handling (sort key, `weekday(*t)`, `weekday` import) for ordinal BYDAY that the generator cannot draw |
| F9 | low | 3 | yearday_prop.py:28,134-140; weekno_prop.py:42,179-189; weekno_empty_prop.py:20,29; yearday_empty_prop.py:77 | naming drift: `PINS` key patterns, `_SPECIAL_YEARDAYS` vs `_SPECIAL_WEEKNO` vs `_WEEKNO`, bare `assume` vs `hypothesis.assume`, `_expected` vs `_expand` |
| F10 | low | 3 | test_rrule_roundtrip_yearday_prop.py:1-3,25,53-55,109,117 | file and test names say yearday/weekno while generator, docstring and BYSETPOS make it a three-part round trip |
| F11 | medium | 5 | test_rrule_roundtrip_yearday_prop.py:95-107 | pin whose named part (`byweekno`) does not change the result (identical list without it) and no meta test to catch it |
| F12 | low | 5 | test_rrule_reference_yearday_empty_prop.py:89-114 | no meta tests for the three emptiness pins, unlike `weekno_empty_prop.py:141-152` |
| F13 | low | 4 | docs/reviews/m6-yearday-review.md:7; docs/reviews/m6-weekno-review.md:10 | half-review line references predate #845/#846 (imports now `rrule_reference.py:19-20`; `bymonthday` now drawn at `weekno_prop.py:83`) — do not carry into the limitations line |
