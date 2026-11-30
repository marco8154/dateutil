# Run log: R-9 (b) `rrule` reference-oracle BYMONTHDAY long run, seed 2

Claim: R-9 (b) (`docs/claims.md`), tests in
`tests/property/test_rrule_reference_weekno_prop.py` (unchanged):

- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno`
- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno_count`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_weekno_prop.py -k matches_reference_weekno --hypothesis-seed=2 -v --hypothesis-show-statistics
```

`-k matches_reference_weekno` selected exactly the two tests above
(`28 items / 26 deselected / 2 selected`).

## Environment

- Commit: `273f53df26d3beb1f12cba081723c161a698a0a5` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_weekno_prop.py`:
  `686be5b9764e02c265f504e40db892257f99b351d1f034fccf94a5a68d3bd1b2  tests/property/test_rrule_reference_weekno_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `e0e8c3887c2dda2d05927236adb1b12a1c7b61d357026a7255c4fb407c73dce2  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 2m20.314s` (shell `time`; `user 2m19.805s`, `sys 0m0.393s`); pytest reported `137.37s` (0:02:17).
- Exit code: 0
- pytest summary line, verbatim:

```
================= 2 passed, 26 deselected in 137.37s (0:02:17) =================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_weekno`: `5000 passing, 0 failing, and 445 invalid test cases` (generate phase 44.97 seconds); stopped because `settings.max_examples=5000`. Events: `91.83%, non-empty`; the `empty` event did not occur on this seed, and the invalid cases are draws the strategy's filters aborted (`gave up because: Aborted test because unable to satisfy ...`), not test failures.
- `test_rrule_matches_reference_weekno_count`: `5000 passing, 0 failing, and 3172 invalid test cases` (generate phase 92.08 seconds); stopped because `settings.max_examples=5000`. Events: `61.18%, compared` and `29.76%, too few` (with the matching `29.76%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_weekno_count (line 229)`).

Both tests ran their full 5 000 examples. In the `count` test the invalid
cases are the draws discarded by the `assume(False)` for rules with fewer than
`count` occurrences until `dtstart + 1461 days` (the `too few` event, see the
module docstring) plus draws the strategy's filters aborted, not test
failures. In the first test every collected rule was non-empty (and hence
compared), so its only invalid cases are filter aborts.

## Findings

Findings: none
