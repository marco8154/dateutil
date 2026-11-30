# Run log: R-9 (a) `rrule` reference-oracle BYYEARDAY long run, seed 1

Claim: R-9 (`docs/claims.md`), test in
`tests/property/test_rrule_reference_yearday_prop.py` (unchanged):
- `tests/property/test_rrule_reference_yearday_prop.py::test_rrule_matches_reference_yearday`
- `tests/property/test_rrule_reference_yearday_prop.py::test_rrule_matches_reference_yearday_count`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_yearday_prop.py -k matches_reference_yearday --hypothesis-seed=1 -v --hypothesis-show-statistics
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

- Runtime: `real 2m16.781s` (shell `time`; `user 2m16.415s`, `sys 0m0.350s`); pytest reported `133.82s`.
- Exit code: 0
- pytest summary line, verbatim:

```
================= 2 passed, 13 deselected in 133.82s (0:02:13) =================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_yearday`: `5000 passing, 0 failing, and 454 invalid test cases` (generate phase 41.41 seconds); stopped because `settings.max_examples=5000`.
- Events: `91.68%, non-empty` plus retried-draw events; `0.11%, Retried draw from one_of(integers(-366, -1)...` and `0.07%, gave up because: Aborted test because unable to satisfy integers(-366, -1).filter(lambda v: v != anchor)` (draws aborted by the strategy's filters, not test failures).
- `test_rrule_matches_reference_yearday_count`: `5000 passing, 0 failing, and 3829 invalid test cases` (generate phase 92.13 seconds); stopped because `settings.max_examples=5000`.
- Events: `56.63%, compared` and `34.78%, too few` (`gave up because: failed to satisfy assume() in test_rrule_matches_reference_yearday_count (line 186)`), plus retried-draw events.

Both test cases ran their full 5 000 examples; the invalid cases are draws discarded by `assume()` (empty expected lists / fewer than `count` occurrences until `until`) plus draws the strategy's filters aborted, not test failures.

## Findings

Findings: none
