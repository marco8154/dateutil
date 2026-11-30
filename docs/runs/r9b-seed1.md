# Run log: R-9 (b) `rrule` reference-oracle BYWEEKNO long run, seed 1

Claim: R-9 (b) (`docs/claims.md`), tests in
`tests/property/test_rrule_reference_weekno_prop.py` (unchanged):

- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno`
- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno_count`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_weekno_prop.py -k matches_reference_weekno --hypothesis-seed=1 -v --hypothesis-show-statistics
```

`-k matches_reference_weekno` selected exactly the two tests above
(`21 items / 19 deselected / 2 selected`).

## Environment

- Commit: `a672b89993072cdd64cb8222153e9f8b42b3efc8` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_weekno_prop.py`:
  `b076c385aee6a4c1dcc90a62874f9cfc6deddfa3a0187d6a655df4b03fa43f78  tests/property/test_rrule_reference_weekno_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `e0e8c3887c2dda2d05927236adb1b12a1c7b61d357026a7255c4fb407c73dce2  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 0m41.215s` (shell `time`; `user 0m41.134s`, `sys 0m0.060s`); pytest reported `39.66s`.
- Exit code: 0
- pytest summary line, verbatim:

```
====================== 2 passed, 19 deselected in 39.66s =======================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_weekno`: `5000 passing, 0 failing, and 480 invalid test cases` (generate phase 13.02 seconds); stopped because `settings.max_examples=5000`. Events: `91.24%, non-empty`; the `empty` event did not occur on this seed, and the invalid cases are draws the strategy's filters aborted (`gave up because: Aborted test because unable to satisfy ...`), not test failures.
- `test_rrule_matches_reference_weekno_count`: `5000 passing, 0 failing, and 2227 invalid test cases` (generate phase 26.54 seconds); stopped because `settings.max_examples=5000`. Events: `69.19%, compared` and `21.88%, too few` (with the matching `21.88%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_weekno_count (line 214)`).

Both tests ran their full 5 000 examples. In the `count` test the invalid
cases are the draws discarded by the `assume(False)` for rules with fewer than
`count` occurrences until `dtstart + 1461 days` (the `too few` event, see the
module docstring) plus draws the strategy's filters aborted, not test
failures. In the first test every collected rule was non-empty (and hence
compared), so its only invalid cases are filter aborts.

## Findings

Findings: none
