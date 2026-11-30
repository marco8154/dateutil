# Run log: R-9 (a) `rrule` reference-oracle BYYEARDAY empty-agreement long run, seed 1

Claim: R-9 (a) (`docs/claims.md`), tests in
`tests/property/test_rrule_reference_yearday_empty_prop.py` (unchanged):

- `tests/property/test_rrule_reference_yearday_empty_prop.py::test_rrule_matches_reference_yearday_empty_agreement`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_yearday_empty_prop.py -k empty_agreement --hypothesis-seed=1 -v --hypothesis-show-statistics
```

`-k empty_agreement` selected exactly the one test above
(`1 item / 0 deselected / 1 selected`).

## Environment

- Commit: `273f53df26d3beb1f12cba081723c161a698a0a5` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_yearday_empty_prop.py`:
  `21fdeca414d17d076cc8daa486a5ff37f8a6578c5f0026a409cda685ba35682d  tests/property/test_rrule_reference_yearday_empty_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `e0e8c3887c2dda2d05927236adb1b12a1c7b61d357026a7255c4fb407c73dce2  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 4m54.842s` (shell `time`; `user 4m54.372s`, `sys 0m0.429s`); pytest reported `291.55s`.
- Exit code: 0
- pytest summary line, verbatim:

```
======================== 1 passed in 291.55s (0:04:51) ========================
```

Hypothesis statistics for the test (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_yearday_empty_agreement`: `5000 passing, 0 failing, and 7326 invalid test cases` (generate phase 291.20 seconds); stopped because `settings.max_examples=5000`. Events: `48.56%, empty-horizon`; `48.56%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_yearday_empty_agreement (line 141)`; `28.50%, empty-window`; `12.06%, non-empty`; `2.11%, Retried draw from one_of(integers(min_value=-31, max_value=-1), integers(min_value=1, max_value=31)).filter(not_yet_in_unique_list) to satisfy filter`; `0.57%, Retried draw from one_of(integers(min_value=-366, max_value=-1), integers(min_value=1, max_value=366)).filter(not_yet_in_unique_list) to satisfy filter`.

The test ran its full 5 000 examples. The invalid cases are draws discarded by
`assume(False)` after the `empty-horizon` event (rules with no occurrence even
out to the horizon `dtstart + 30*366 days`, see the module docstring) plus draws
the strategy's uniqueness filters aborted (the `Retried draw ...` events).
None of these are test failures; no `failing` cases occurred.

## Findings

Findings: none
