# Run log: R-9 `rrule` reference-oracle BYYEARDAY long run, seed 2

Claim: R-9 (`docs/claims.md`), test in
`tests/property/test_rrule_reference_yearday_prop.py` (unchanged):
- `tests/property/test_rrule_reference_yearday_prop.py::test_rrule_matches_reference_yearday`
- `tests/property/test_rrule_reference_yearday_prop.py::test_rrule_matches_reference_yearday_count`

Second, independent long run of both BYYEARDAY oracle tests with a different
seed, so that the two runs together carry the result for R-9.

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_yearday_prop.py -k matches_reference_yearday --hypothesis-seed=2 -v --hypothesis-show-statistics
```

## Environment

- Commit: `b62bc18abf239505be27fcd874855bf089432483` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_yearday_prop.py`:
  `b0423f11b9b1985e913899b7514b538e1724ce8fbe355e3c2dc70fc8e45129ed  tests/property/test_rrule_reference_yearday_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `e0e8c3887c2dda2d05927236adb1b12a1c7b61d357026a7255c4fb407c73dce2  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 2m25.897s` (shell `time`; `user 2m25.476s`, `sys 0m0.378s`); pytest reported `142.68s (0:02:22)`.
- Exit code: 0
- pytest summary line, verbatim:

```
================= 2 passed, 13 deselected in 142.68s (0:02:22) =================
```

Exactly two tests ran: `test_rrule_matches_reference_yearday` and
`test_rrule_matches_reference_yearday_count` (13 parametrized tests deselected);
the five pinned examples count within the 5 000 examples per test.

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_yearday`: `5000 passing, 0 failing, and 448 invalid test cases` (generate phase 43.00 seconds); stopped because `settings.max_examples=5000`.
- Events: `91.78%, non-empty` (with retries for the strategy's `filter`s: `4.70%` integers(0, 6).filter(lambda v: v != anchor)..., `4.70%, 2.99%, 1.85%, 1.38%` retries for byweekday/bymonth/byhour/byminute/bysecond filters respectively).

- `test_rrule_matches_reference_yearday_count`: `5000 passing, 0 failing, and 3642 invalid test cases` (generate phase 99.42 seconds); stopped because `settings.max_examples=5000`.
- Events: `57.86%, compared` and `33.85%, too few` (the matching `33.85%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_yearday_count (line 186)` counts the same discarded draws); `4.74%` retries for the byweekday filter, plus strategy-filter aborts.

Both tests ran their full 5 000 examples; the invalid cases are draws discarded
by `assume(False)` — rules with fewer than `count` occurrences until `until`
for the COUNT variant (`too few`), plus draws the strategy's filters aborted,
not test failures.

## Findings

Findings: none
