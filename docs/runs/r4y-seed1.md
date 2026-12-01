# Run log: R-4 `rrule` round-trip BYYEARDAY/BYWEEKNO/BYSETPOS long run, seed 1

Claim: R-4 (`docs/claims.md`), tests in
`tests/property/test_rrule_roundtrip_yearday_prop.py` (unchanged):

- `tests/property/test_rrule_roundtrip_yearday_prop.py::test_str_roundtrip_yearday_weekno`
- `tests/property/test_rrule_roundtrip_yearday_prop.py::test_str_roundtrip_yearday_weekno_count`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_roundtrip_yearday_prop.py --hypothesis-seed=1 -v --hypothesis-show-statistics
```

No `-k` filter was used, so both tests in the file ran
(`2 items / 0 deselected / 2 selected`).

## Environment

- Commit: `f8b526f6033b1c4ebf9878fc1b9edc281b7a0843` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_roundtrip_yearday_prop.py`:
  `39f64c8710fc402c1f7471cbdf022a4b943e40e8979dfd4e54926c8315acb6ce  tests/property/test_rrule_roundtrip_yearday_prop.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 17m36.076s` (shell `time`; `user 17m35.511s`, `sys 0m0.452s`); pytest reported `1052.73s (0:17:32)`.
- Exit code: 0
- pytest summary line, verbatim:

```
======================== 2 passed in 1052.73s (0:17:32) ========================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_str_roundtrip_yearday_weekno`: `5000 passing, 0 failing, and 952 invalid test cases` (generate phase 558.54 seconds); stopped because `settings.max_examples=5000`. Events: `61.44%, empty`; `22.56%, non-empty`; `4.33%, Retried draw from one_of(integers(min_value=1, max_value=3), integers(min_value=-3, max_value=-1)).filter(not_yet_in_unique_list)`; `0.91%, Retried draw from one_of(integers(min_value=1, max_value=366), integers(min_value=-366, max_value=-1)).filter(not_yet_in_unique_list)`; `0.74%, Retried draw from one_of(integers(min_value=1, max_value=53), integers(min_value=-53, max_value=-1)).filter(not_yet_in_unique_list)`.
- `test_str_roundtrip_yearday_weekno_count`: `5000 passing, 0 failing, and 11140 invalid test cases` (generate phase 493.89 seconds); stopped because `settings.max_examples=5000`. Events: `57.29%, gave up because: failed to satisfy assume() in test_str_roundtrip_yearday_weekno_count (line 120)`; `4.19%, Retried draw from one_of(integers(min_value=1, max_value=3), integers(min_value=-3, max_value=-1)).filter(not_yet_in_unique_list)`; `0.72%, Retried draw from one_of(integers(min_value=1, max_value=53), integers(min_value=-53, max_value=-1)).filter(not_yet_in_unique_list)`; `0.54%, Retried draw from one_of(integers(min_value=1, max_value=366), integers(min_value=-366, max_value=-1)).filter(not_yet_in_unique_list)`.

Both tests ran their full 5 000 examples. In the `count` test the invalid
cases are the draws discarded by `assume()` when a rule has no occurrences
(line 120), i.e. the `gave up because: failed to satisfy assume()` event,
plus draws aborted by the strategy's `unique` filters; neither is a test
failure. In the first test every collected rule was valid — drawn rules are
never invalid by assumption, only the empty/non-empty event distinguishes
them — so its invalid cases are only filter aborts.

## Findings

Findings: none
