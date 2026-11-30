# Run log: R-4 `rrule` round-trip BYYEARDAY/BYWEEKNO/BYSETPOS long run, seed 2

Claim: R-4 (`docs/claims.md`), test in
`tests/property/test_rrule_roundtrip_yearday_prop.py` (unchanged):
- `tests/property/test_rrule_roundtrip_yearday_prop.py::test_str_roundtrip_yearday_weekno`
- `tests/property/test_rrule_roundtrip_yearday_prop.py::test_str_roundtrip_yearday_weekno_count`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_roundtrip_yearday_prop.py --hypothesis-seed=2 -v --hypothesis-show-statistics
```

## Environment

- Commit: `f8b526f6033b1c4ebf9878fc1b9edc281b7a0843` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- pytest: `9.2.0`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_roundtrip_yearday_prop.py`:
  `39f64c8710fc402c1f7471cbdf022a4b943e40e8979dfd4e54926c8315acb6ce  tests/property/test_rrule_roundtrip_yearday_prop.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 11m25.956s` (shell `time`; `user 11m25.511s`, `sys 0m0.312s`); pytest reported `682.93s`. This is above the expected 3–10 minutes.
- Exit code: 0
- pytest summary line, verbatim:

```
======================== 2 passed in 682.93s (0:11:22) =========================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_str_roundtrip_yearday_weekno`: `5000 passing, 0 failing, and 1063 invalid test cases` (generate phase 316.02 seconds); stopped because `settings.max_examples=5000`.
- Events: `59.18%, empty`, `23.29%, non-empty`; retried draws to satisfy the unique-list filter (`4.16%` `_nonzero(3)` BYSETPOS, `1.09%` `_nonzero(53)` BYWEEKNO, `0.56%` `_nonzero(366)` BYYEARDAY).
- The statistics show no `gave up because` line and no event for the 1063 invalid cases; their cause is not shown in the statistics. (The `empty`/`non-empty` events together cover 82.47% of 6063 test cases, i.e. the 5000 valid ones.)

- `test_str_roundtrip_yearday_weekno_count`: `5000 passing, 0 failing, and 12477 invalid test cases` (generate phase 366.69 seconds); stopped because `settings.max_examples=5000`.
- Events: `59.30%, gave up because: failed to satisfy assume() in test_str_roundtrip_yearday_weekno_count (line 120)`; retried draws to satisfy the unique-list filter (`4.17%` `_nonzero(3)` BYSETPOS, `0.67%` `_nonzero(53)` BYWEEKNO, `0.62%` `_nonzero(366)` BYYEARDAY).
- Line 120 is `assume(occurrences)`: those invalid cases are rules whose `until` variant has no occurrence. They are 59.30% of 17477 test cases (about 10 360 of the 12477 invalid ones); the statistics show no cause for the rest.

Both test cases ran their full 5 000 examples.

## Findings

Findings: none

Note: in `test_str_roundtrip_yearday_weekno`, the `empty` event (59.18% of all
test cases, about 72% of the 5000 passing ones) means most passing examples
compare two empty occurrence lists.
