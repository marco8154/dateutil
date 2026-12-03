# Milestone review M7 — zone-aware reference, oracle R-10 (a), test R-10 (b)

Result: **not ok — F1, F2, F3, F4, F5, F6.**

Base commit: `a7ee9395b8878e1c5ea41c609c8729d8483305be` (no `.git` in the sandbox).

Scope: the zone reading of the reference (`tests/property/rrule_reference.py`,
`expand_tz` / `wall_time_exists`), the oracle `tests/property/test_rrule_reference_tz_prop.py`,
the RFC-example check `tests/property/test_rrule_reference_tz_rfc.py`, the R-10 (b)
tests `tests/property/test_rrule_tz_instant_order_prop.py`, claim R-10
(`docs/claims.md:63`), the report drafts `docs/reports/r10b-gap-instant-order.md`
and `docs/reports/r10-gap-candidate-before-dtstart.md`, and the sources they cite
(`docs/sources/rfc5545.txt`, `docs/sources/rfc5545-errata.md`). This review advises
only; nothing outside this file changed. Findings F1–F6 are listed per question
and tabulated at the end.

## 1. Reading versus ruling and RFC

Result: ok.

`expand_tz` (`rrule_reference.py:213-254`) implements the ruling of `docs/claims.md:63`
point by point:

| ruling point | code | source text |
|---|---|---|
| (1) occurrences arise as wall times of DTSTART's zone, zone attached with `fold=0` | `:235` (`wall = dtstart.replace(tzinfo=None, fold=0)`), `:242`, `:250-251`; missing BYHOUR/BYMINUTE/BYSECOND taken from DTSTART at `:139-143` | l. 2388-2393 "Information, not contained in the rule … derived from the Start Time"; expansion in the zone is grounded by l. 2492-2496 "If the computed local start time of a recurrence instance does not exist, or occurs more than once … interpreted … as specified in Section 3.3.5" — the passage the note of Erratum 4271 quotes (`rfc5545-errata.md:445-451`) |
| (2) a gap wall time counts (also for `count`) with the offset before the gap | `expand` never filters zone validity (gap walls pass like any other); `wall_time_exists` only guards `dtstart` (`:236-237`); stamping at `:242`, `:251` with `fold=0` | l. 1894-1896 "interpreted using the UTC offset before the gap in local times"; Erratum 4271 (`rfc5545-errata.md:417-454`) replaces l. 2382-2386 ("MUST be ignored and MUST NOT be counted", verified verbatim); counting follows l. 2492 calling them "recurrence instance[s]" |
| (3) ambiguous wall time = first occurrence = `fold=0` | `:242`, `:251` | l. 1890-1893 "the DATE-TIME value refers to the first occurrence" |
| (4) UNTIL is an instant, inclusive | `:233-234` (aware required), `:247-252` (`occ.astimezone(timezone.utc) <= until_utc`) | l. 2256 "bounds the recurrence rule in an inclusive manner"; l. 2263-2265 zoned DTSTART ⇒ UNTIL in UTC (the redundant UTC sentence removed by Verified Erratum 4414, `rfc5545-errata.md:456-507`) |
| (5) rules with two wall times on one instant are outside (a) | not filtered in the reference, excluded in the test (`test_rrule_reference_tz_prop.py:256-259`, `:300-302`) | — (scope carve-out of the ruling, not of the RFC) |

The slack bound for the wall-clock pass (`:245-248`, +1 day) covers every
wall→instant shift reachable in the tested zones (largest in-zone offset change
is 1 h); a zone whose offsets differed by more than 24 h between two candidate
days would defeat it — no real IANA zone does (the 2011 Samoa jump is exactly
24 h and stays inside). `test_rrule_reference_tz_rfc.py` runs the reference with
`America/New_York` and instant-`UNTIL` against the RFC examples: 38 run, 4
skipped (HOURLY/MINUTELY), enforced by `:86-92`, and the UTC-`UNTIL` case
L6882 is pinned at `:66-83`. The docstring/behaviour disagreement
(`src/dateutil/rrule.py:332-339` still quotes the pre-4271 text) is correctly
described in `r10b-gap-instant-order.md:9,54` and `docs/claims.md:63`
("Lead-Beobachtung"), and `docs/claims.md:63` line's "Nicht im Raum" list
matches the guards (dtstart-in-gap rejected at `:236-237`).

No contradiction found between the reference and the cited RFC lines; the only
reading step is (2)'s "counts also for COUNT", which is a defensible
interpretation of 4271 + l. 2492 (the erratum says "handled as specified in
Section 3.3.5", and l. 2492 still calls such instances recurrence instances).

## 2. Independence

Result: ok.

Command, verbatim:

```
grep -n "dateutil" tests/property/rrule_reference.py
```

Output, verbatim: *(no output; exit status 1 — the string does not occur in the
file, not even in comments)*. Imports are `calendar`, `datetime` and `zoneinfo`
only (`rrule_reference.py:26-28`). The algorithm is independent of `rrule`:
`expand` counts calendar days and applies mask-free filters, while `rrule`
generates from lookup masks, so a shared computation is not the failure mode;
the wall side cannot repeat an `rrule` arithmetic error. On the zone side the
reference deliberately follows Python's PEP 495 `fold` semantics and
`zoneinfo` — that is the sanctioned oracle (`AGENTS.md`, fork section: "zoneinfo
… als Orakel") and it is what makes the `tz.gettz` half of the oracle non-vacuous:
the UTC comparison at `test_rrule_reference_tz_prop.py:272`/`:315` converts
through the *dateutil* zone of the `rrule` result and fails if its offsets
differ from `zoneinfo` (the Z-1 axis). The one place the reference follows the
library rather than the RFC letter — `expand` emits `dtstart` only if it matches
the rule (`rrule_reference.py:13-16`) — is documented and was already reviewed
(M5, F2).

## 3. Claim versus oracle test

Result: not ok — F2, F3, F4.

What `test_rrule_reference_tz_prop.py` does check: wall times **and** UTC
instants (`:271-272`, `:314-315`), both zone kinds (`zone_kind` drawn `:81`,
events 45.55 % zoneinfo / 43.87 % gettz), both data sources
(`@pytest.mark.parametrize("source", TZ_SOURCES)` `:224`, `:276` with
`tz_source_context` `:234`, `:281`), UNTIL- and COUNT-bounded rules
(`:231`, `:278`).

Own short run, command verbatim:

```
SWARVEX_MAX_EXAMPLES=500 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile --hypothesis-seed=1 tests/property/test_rrule_reference_tz_prop.py tests/property/test_rrule_tz_instant_order_prop.py -q --hypothesis-show-statistics
```

Summary, verbatim: `13 passed, 5 xfailed in 6.10s`. Event blocks (the `[tzdata]`
blocks are identical):

```
test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz[tzpath]:
    - 500 passing, 0 failing, and 95 invalid test cases
      * 84.03%, compared
      * 45.55%, zoneinfo
      * 43.87%, gettz
      * 24.03%, fold
      * 5.38%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 241)
      * 0.17%, gap

test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz_count[tzpath]:
    - 500 passing, 0 failing, and 66 invalid test cases
      * 88.34%, compared
      * 55.65%, gettz
      * 42.40%, zoneinfo
      * 16.96%, fold
      * 0.53%, gap

test_rrule_tz_instant_order_prop.py::test_rrule_tz_instants_ascending_without_gap:
    - 500 passing, 0 failing, and 145 invalid test cases
      * 77.52%, no gap
      * 0.31%, gap
```

- **F2 (medium)** — `docs/claims.md:63` vs `test_rrule_reference_tz_prop.py:88-113`.
  "Regeln wie in R-7" over-describes the space: the strategy never draws
  `bymonth` or `bymonthday` (which the R-7 wide space has,
  `test_rrule_reference_wide_prop.py:67-73`), `bysecond` is only `None` or
  `[0]` (`:99`) and `byminute` extras only from `{0, 15, 30, 45}` (`:97-98`)
  where wide draws arbitrary 0..59 (`:82-83`), and `dtstart` is only ±2 days
  around transitions of six keys in 1970–2040 (`:40-41`, `:82`,
  `strategies_tz.py:116-142`). The module docstring (`:9-15`) mentions the
  anchoring but not the dropped dimensions. Suggestion: when the status line
  is written, spell out these limits the way R-5/R-7 do, instead of
  "wie in R-7".
- **F3 (medium)** — evidence concentration for the gap reading (ruling point 2).
  In the 500-example run above the generator reaches a gap occurrence in 0.17 %
  of events (`until` test) and 0.53 % (`count` test); `collision` and `empty`
  never fire. The five pins (`:163-215`) all bound by `UNTIL` — nothing pins
  the "counts also for COUNT" half of point (2). The gap reading of (a) thus
  rests on five pinned cases plus ~2 generated cases per 500. Suggestion: add
  a `count` pin that crosses a gap (e.g. the New York case of
  `r10b-gap-instant-order.md` compared against `expand_tz` with `count`), and
  let the long runs report the `gap`/`fold` event rates next to the pass count.
- **F4 (low)** — `test_rrule_reference_tz_prop.py:137-154`, `:246-248`.
  `_gap_candidate_after_until` checks candidates on **DTSTART's day only**;
  the root cause it excludes ("`rrule` stops at `res > until` in `_iter`",
  `r10-gap-candidate-before-dtstart.md:5,51`) applies to any gap day inside
  the `until` window, not only DTSTART's. The class was not produced in a
  longer probe (command and result in section 6), and whether the strategy can
  produce it (with `until` quantized to whole days after the DTSTART instant)
  was not shown either way. Suggestion: either widen the predicate to the
  active days up to `until`, or state in the report and the code comment that
  the exclusion is scoped to DTSTART's day, so a long-run failure of this kind
  is not mistaken for a new finding.

## 4. Pins

Result: ok.

`test_pins_cross_a_transition` (`test_rrule_reference_tz_prop.py:318-334`)
claims each pin's reference expansion has ≥ 2 occurrences and contains a gap or
ambiguous wall time; the comment at `:157-160` additionally claims no pin is
assumed away. Checked independently (script at `/tmp/opencode/check_pins.py`,
outside the project; it recomputes `expand_tz`, the assume predicates and the
full comparison against `rrule`). Command, verbatim:

```
.venv/bin/python /tmp/opencode/check_pins.py
```

Output, verbatim:

```
== pins in test_rrule_reference_tz_prop.py ==
daily_ny_gap             n= 3 gap=1 fold=0 collision=False excluded-by-assume=False rrule==ref=True
daily_ny_fold            n= 2 gap=0 fold=1 collision=False excluded-by-assume=False rrule==ref=True
daily_lh_gap30           n= 3 gap=1 fold=0 collision=False excluded-by-assume=False rrule==ref=True
daily_sp_midnight        n= 3 gap=1 fold=0 collision=False excluded-by-assume=False rrule==ref=True
monthly_berlin_last_sun  n= 4 gap=1 fold=0 collision=False excluded-by-assume=False rrule==ref=True
```

Every pin hits a transition (four gaps — including the 30-minute Lord_Howe gap
and a midnight gap — and one fold), none is filtered by `_gap_candidate_after_until`
or by the collision guard, and `rrule` equals the reference for all five. The
fixed cases of `test_rrule_tz_instant_order_prop.py` behave as their meta test
`test_gap_cases_hit_a_gap` (`:148-153`) and the report claim:

```
America/New_York           n=8 dup=2 ascending=False gap-occurrences=2 instants=['03-10 07:15', '03-10 07:30', '03-10 08:15', '03-10 08:30', '03-11 07:15', '03-11 07:30', '03-11 07:15', '03-11 07:30']
tzfile('/usr/share/zoneinfo/America/New_York') n=8 dup=2 ascending=False gap-occurrences=2 instants=[same as first line]
Europe/Berlin              n=8 dup=2 ascending=False gap-occurrences=2 instants=['03-30 01:00', '03-30 01:30', '03-30 02:00', '03-30 02:30', '03-31 01:00', '03-31 01:30', '03-31 01:00', '03-31 01:30']
```

— two nonexistent wall times, two repeated instants, matching the list in
`r10b-gap-instant-order.md:28-31` digit for digit. The strict xfail itself
guarantees the non-ascension keeps failing (see Q5). Per AGENTS.md fork rule
the pins' named feature is the transition, and it does change the comparison
space; see F3 for the missing `count` pin.

## 5. R-10 (b): finding description

Result: not ok — F1, F5.

The finding is framed as an expectation, not a contract breach, consistently:
report status line `r10b-gap-instant-order.md:3` ("not submitted: expectation,
not a documented contract"), `:9` ("a violation is a finding, not a breach of
contract, and is reported as such"), and the test module docstring
`test_rrule_tz_instant_order_prop.py:6-12`. Report and test agree in detail:
the three parametrized cases (`_GAP_CASES`, `:78-118`) are the NY/`ZoneInfo`,
NY/`gettz` and Berlin cases the report lists (`:40`), the xfail reason is the
report path (`:137-139`, fork convention), the reproducer output matches the
run in section 4, and the `d=0`/`d=1` outputs of the companion report match
the code exactly (checked verbatim, section 6). Both xfail parameterizations
of `test_until_gap_candidate_before_dtstart` fail (`xx`), as
`r10-gap-candidate-before-dtstart.md:40` states.

- **F1 (medium)** — `docs/claims.md:63` vs `test_rrule_reference_tz_prop.py:337-357`,
  `docs/reports/r10-gap-candidate-before-dtstart.md`. The register line for
  R-10 does not mention this second pinned finding, and it is a refutation of
  **(a)** inside the claimed space: `FREQ=DAILY`, `byhour`/`byminute`,
  zoned `dtstart`, UTC `until` — a rule exactly as R-10 (a) describes — where
  `rrule` loses an occurrence whose instant equals the inclusive `until`.
  Ruling carve-out (5) does not cover it (it excludes only rules with two wall
  times on one *instant*; here the instants are distinct, the failure is the
  wall-ordered `res > until` stop). The property test hides the class via
  `assume` (`:246-248`), so the *test's* space agrees, but the *claim text*
  covers the failing rule. Suggestion: when the lead enters the verdict, word
  (a) like the R-7/R-8 rows ("widerlegt für Regeln mit Gap-Kandidat vor einem
  weiteren Termin [report], sonst bestätigt im getesteten Raum") or add the
  class to the ruling as an explicit exclusion; do not enter (a) as simply
  "bestätigt".
- **F5 (low)** — `test_rrule_tz_instant_order_prop.py:123-132`. After the gap
  `assume` (`:125-127`), strict ascension holds by construction: `rrule` emits
  wall times ascending, and the `fold=0` wall→instant map is strictly
  monotonic on existing wall times across both a gap and a fold (a duplicate
  or a decrease needs a nonexistent wall time, as the pinned cases show). The
  assertion can therefore only fire on a dateutil-zone-vs-`zoneinfo` offset
  divergence — the Z-1 axis — not on ordering logic. The empirical content of
  (b) is carried entirely by the three pinned xfail cases. This matches the
  status draft in `docs/claims.md:63` ("Bestätigt durch #952" citing the fixed
  cases); keep it that way and do not cite the hypothesis test as evidence.

## 6. Runs

Result: ok.

All commands run from `/work`; the profile is
`swarvex_tools/hypothesis_profile.py` (derandomized at default 200, seeded with
`--hypothesis-seed` for long runs per its docstring).

Reference self-tests and RFC-example check (pipeline profile, default 200 plus
500 — `SWARVEX_MAX_EXAMPLES` does not affect these non-`@given` tests):

```
SWARVEX_MAX_EXAMPLES=500 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile --hypothesis-seed=1 tests/property/test_rrule_reference_tz_rfc.py tests/property/test_rrule_reference.py -q
```

```
152 passed, 4 skipped in 0.23s
```

(The 4 skips are the two HOURLY and two MINUTELY examples, enforced by
`test_rrule_reference_tz_rfc.py:86-92`.)

The 500-example run with event statistics is in section 3 (5 xfailed: 3 gap
parameterizations of `test_rrule_tz_gap_instants_ascending` + 2 zone-factory
parameterizations of `test_until_gap_candidate_before_dtstart`, all strict).

Longer probe for F4 (property tests only, xfail deselected):

```
SWARVEX_MAX_EXAMPLES=20000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile --hypothesis-seed=3 tests/property/test_rrule_reference_tz_prop.py -q -k "not xfail"
```

```
9 passed, 2 deselected in 219.61s (0:03:39)
```

No mid-window gap-candidate divergence surfaced at 20 000 examples (seed 3).

Report-consistency check of `r10-gap-candidate-before-dtstart.md:44-45` (its
`d=0`/`d=1` claims), verbatim output:

```
d= 0 until= 1981-02-28 14:00:00+00:00
  ref : ['1981-03-01 00:30:00+10:30']
  rrule: []
d= 1 until= 1981-03-01 14:00:00+00:00
  ref : ['1981-03-01 00:30:00+10:30', '1981-03-02 00:15:00+10:30', '1981-03-02 00:30:00+10:30']
  rrule: ['1981-03-01 00:30:00+10:30', '1981-03-02 00:15:00+10:30', '1981-03-02 00:30:00+10:30']
```

## 7. Duplication

Result: not ok — F6.

- **F6 (low)** — helpers copied from `test_rrule_reference_wide_prop.py` that
  could live in the shared strategy modules (the `strategies_rrule.py`
  proposal of the M6 review, F6, already covers `_with_extras`-style helpers):
  `_with_extras` (`test_rrule_reference_tz_prop.py:47-54` vs
  `test_rrule_reference_wide_prop.py:24-30`, same body, composite vs. raw
  `draw`), `_ordinal_terms` (`:57-61` vs `:33-37`, verbatim), `_ordinal_anchor`
  (`:64-74` vs `:40-51`, minus the `from_end` branch, with a local
  `calendar` re-import at `:66`), the `(wd, n)`→`weekday` conversion
  `_rrule_parts` (`:129-134` vs `_rrule_kw` `:87-92`), `FREQ_NAMES` (`:43-44`
  vs `NAMES` `:19`); the zone key list exists twice with different content
  (`test_rrule_reference_tz_prop.py:40-41` six keys vs
  `test_rrule_tz_instant_order_prop.py:26` four); `_gap_candidate_after_until`
  (`test_rrule_reference_tz_prop.py:142-144`) re-implements the
  BYHOUR/BYMINUTE/BYSECOND-from-DTSTART anchoring of `expand`
  (`rrule_reference.py:141-143`); and the two files round wall times to the
  clock differently (`test_rrule_reference_tz_prop.py:84-87` zeroes seconds,
  `test_rrule_tz_instant_order_prop.py:33-38` `_round_quarter_hour`). Naming
  only, per the task; no change proposed here.

## Findings

| # | Severity | Q | Location | Summary |
|---|---|---|---|---|
| F1 | medium | 5 | docs/claims.md:63; test_rrule_reference_tz_prop.py:337-357; docs/reports/r10-gap-candidate-before-dtstart.md | Pinned (a)-refutation (gap candidate stops `rrule` before an occurrence at inclusive `until`) is inside the claimed space, not carved out by ruling point (5), and absent from the register line; do not enter (a) as simply "bestätigt" |
| F2 | medium | 3 | docs/claims.md:63; test_rrule_reference_tz_prop.py:88-113,40-41,82-99; test_rrule_reference_wide_prop.py:67-83; strategies_tz.py:116-142 | "Regeln wie in R-7" over-describes the space: no `bymonth`/`bymonthday` at all, `bysecond` only `None`/`[0]`, `byminute` extras `{0,15,30,45}`, `dtstart` only ±2 days around transitions 1970–2040 |
| F3 | medium | 3,4 | test_rrule_reference_tz_prop.py:163-215,256-267,300-310; run statistics above | Gap reading rests mostly on pins: `gap` 0.17 %/0.53 % of events at 500 examples, `collision`/`empty` never fire, and all five pins use UNTIL — no pin for "gap counts also toward COUNT" |
| F4 | low | 3 | test_rrule_reference_tz_prop.py:137-154,246-248; docs/reports/r10-gap-candidate-before-dtstart.md:5,51 | Exclusion `_gap_candidate_after_until` checks only DTSTART's day while the root cause applies to any gap day before `until`; 20 000 examples (seed 3) hit nothing; scope difference undocumented |
| F5 | low | 5 | test_rrule_tz_instant_order_prop.py:123-132 | `test_rrule_tz_instants_ascending_without_gap` is true by construction after the gap assume (fold=0 mapping is monotonic on existing wall times); only a Z-1-style offset divergence could fail it — (b)'s evidence is the three pinned xfail cases |
| F6 | low | 6 | test_rrule_reference_tz_prop.py:43-74,84-99,129-134,142-144; test_rrule_tz_instant_order_prop.py:26,33-38; test_rrule_reference_wide_prop.py:19-51,87-92; rrule_reference.py:141-143 | Duplicated helpers: `_with_extras`, `_ordinal_terms` (verbatim), `_ordinal_anchor`, `_rrule_parts`/`_rrule_kw`, `FREQ_NAMES`/`NAMES`, zone `KEYS` twice, h/m/s anchoring re-implemented, two different clock-rounding helpers |
