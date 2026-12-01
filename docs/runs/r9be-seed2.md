# Run log: R-9 (b) `rrule` reference-oracle BYWEEKNO empty-agreement long run, seed 2

Claim: R-9 (b) (`docs/claims.md`), agreement on empty rules, test in
`tests/property/test_rrule_reference_weekno_empty_prop.py` (unchanged):

- `tests/property/test_rrule_reference_weekno_empty_prop.py::test_rrule_matches_reference_weekno_empty_agreement`

This is the second independent run (seed 2) of the anchor-free BYWEEKNO oracle;
the first (seed 1) is `docs/runs/r9be-seed1.md`.

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_weekno_empty_prop.py -k empty_agreement --hypothesis-seed=2 -v --hypothesis-show-statistics
```

`-k empty_agreement` selected exactly the test above
(`4 items / 3 deselected / 1 selected`).

## Environment

- Commit: `9d6d04c681d209f9e035c7a1dd93c791846974d5` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_weekno_empty_prop.py`:
  `2e6b7bdb48d92455131d44270599860c854f5d1e8a81e310255ef8f374940ca3  tests/property/test_rrule_reference_weekno_empty_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `e0e8c3887c2dda2d05927236adb1b12a1c7b61d357026a7255c4fb407c73dce2  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 1m22.523s` (shell `time`; `user 1m22.435s`, `sys 0m0.080s`); pytest reported `80.76s`.
- Exit code: 0
- pytest summary line, verbatim:

```
================== 1 passed, 3 deselected in 80.76s (0:01:20) ==================
```

Hypothesis statistics for the test (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_weekno_empty_agreement`: `5000 passing, 0 failing, and 4780 invalid test cases` (generate phase 80.65 seconds); stopped because `settings.max_examples=5000`. Events:
  - `36.81%, empty-horizon`
  - `36.81%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_weekno_empty_agreement (line 133)`
  - `34.52%, empty-window`
  - `16.61%, non-empty`
  - `1.51%, Retried draw from one_of(integers(min_value=1, max_value=51), integers(min_value=-51, max_value=-1)).filter(not_yet_in_unique_list) to satisfy filter`

The test ran its full 5 000 examples. Of the collected cases, `empty-window`
(34.52%) and `non-empty` (16.61%) together make up the 5 000 passing cases:
both sides agreed on emptiness in every case (`empty-window`: reference and
`rrule` both empty until `until`; `non-empty`: both yielded the same
occurrences), so the emptiness-agreement claim held. The invalid cases are
discarded draws, not test failures: the `assume(False)` for rules with no
occurrence within `HORIZON` of `dtstart` (the `empty-horizon` event, reported
as `gave up because: failed to satisfy assume() ... (line 133)`), plus draws
the strategy's `not_yet_in_unique_list` filter gave up on (the same filter that
produces the `Retried draw ... to satisfy filter` event).

## Findings

Findings: none
