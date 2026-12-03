# Run log: R-10 (a) `rrule` reference-oracle time zone long run, seed 1

Claim: R-10 (a) (`docs/claims.md`), tests in
`tests/property/test_rrule_reference_tz_prop.py` (unchanged), each
parametrized over both time zone data sources (`TZ_SOURCES`):

- `tests/property/test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz[tzpath]`
- `tests/property/test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz[tzdata]`
- `tests/property/test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz_count[tzpath]`
- `tests/property/test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz_count[tzdata]`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_tz_prop.py -k matches_reference_tz --hypothesis-seed=1 -v --hypothesis-show-statistics
```

`-k matches_reference_tz` selected exactly the four test cases above
(`collected 11 items / 7 deselected / 4 selected`). No test case was skipped,
so both data sources were available and no `-rs` skip reason applies.

## Environment

- Commit: `a7ee9395b8878e1c5ea41c609c8729d8483305be` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]` (pytest `9.2.0`)
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_tz_prop.py`:
  `935a308dfd56ef6a9ca8da8e57f6cf46dc93f08c9b741229324b920ab4e38292  tests/property/test_rrule_reference_tz_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `ec021dcc2bf2669eec7de3f3ed30ff8b538fb1904e169bee0fbfcffdc285bf24  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 1m46.192s` (shell `time`; `user 1m45.052s`, `sys 0m1.116s`); pytest reported `104.72s`.
- Exit code: 0
- pytest summary line, verbatim:

```
================= 4 passed, 7 deselected in 104.72s (0:01:44) ==================
```

Hypothesis statistics (with `--hypothesis-show-statistics`); every test case
stopped because `settings.max_examples=5000`. The `tzpath` and `tzdata`
cases of each test drew identical inputs (same seed) and report identical
numbers.

### `test_rrule_matches_reference_tz[tzpath]` and `[tzdata]`

`5000 passing, 0 failing, and 1041 invalid test cases` each (generate phase
25.04 s for `tzpath`, 26.00 s for `tzdata`). Events:

- `82.77%, compared`
- `46.55%, zoneinfo`
- `42.05%, gettz`
- `19.37%, fold`
- `5.35%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 241)`
- `2.67%, Retried draw from integers(0, 6).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter`
- `2.12%, Retried draw from integers(0, 23).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter`
- `0.70%, gap`
- `0.38%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 248)`
- `0.10%, collision`
- `0.10%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 259)`
- `0.03%, Retried draw from TupleStrategy((integers(0, 6), integers(min_value=1, max_value=5).flatmap(lambda n: st.sampled_from([n, -n])))).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter`

Invalid cases attributed by the statistics: line 241 is the `assume(False)`
for a `dtstart` wall time that does not exist in its zone; line 248 the
`assume(False)` for `_gap_candidate_after_until` (the known finding
`docs/reports/r10-gap-candidate-before-dtstart.md`, excluded here); line 259
the `assume(False)` after the `collision` event (claim R-10 (b)). The `empty`
event did not occur on this seed. The statistics give no cause for the rest
of the 1041 invalid cases.

### `test_rrule_matches_reference_tz_count[tzpath]` and `[tzdata]`

`5000 passing, 0 failing, and 874 invalid test cases` each (generate phase
26.61 s for `tzpath`, 26.94 s for `tzdata`). Events:

- `85.12%, compared`
- `48.94%, gettz`
- `47.48%, zoneinfo`
- `18.90%, fold`
- `4.07%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz_count (line 288)`
- `1.97%, Retried draw from integers(0, 6).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter`
- `1.31%, Retried draw from integers(0, 23).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter`
- `0.15%, gap`
- `0.02%, Retried draw from TupleStrategy((integers(0, 6), integers(min_value=1, max_value=5).flatmap(lambda n: st.sampled_from([n, -n])))).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter`

Invalid cases attributed by the statistics: line 288 is the `assume(False)`
for a `dtstart` wall time that does not exist in its zone. The `empty` and
`collision` events did not occur on this seed. The statistics give no cause
for the rest of the 874 invalid cases.

## Findings

Findings: none
