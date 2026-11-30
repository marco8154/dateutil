# Run log: R-9 (b) `rrule` anchor-free BYWEEKNO empty-rule long run, seed 1

Claim: R-9 (b) (`docs/claims.md`), agreement on empty rules; test in
`tests/property/test_rrule_reference_weekno_empty_prop.py` (unchanged):

- `tests/property/test_rrule_reference_weekno_empty_prop.py::test_rrule_matches_reference_weekno_empty_agreement`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_weekno_empty_prop.py -k empty_agreement --hypothesis-seed=1 -v --hypothesis-show-statistics
```

`-k empty_agreement` selected exactly the test above
(`collected 4 items / 3 deselected / 1 selected`).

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

- Runtime: `real 2m24.269s` (shell `time`; `user 2m23.901s`, `sys 0m0.276s`); pytest reported `141.83s (0:02:21)`.
- Exit code: 0
- pytest summary line, verbatim:

```
================= 1 passed, 3 deselected in 141.83s (0:02:21) ==================
```

Hypothesis statistics (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_weekno_empty_agreement`: `5000 passing, 0 failing, and 4724 invalid test cases` (generate phase 141.63 seconds); stopped because `settings.max_examples=5000`.
- Events, verbatim:
  - `36.87%, empty-horizon`
  - `36.87%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_weekno_empty_agreement (line 133)`
  - `34.84%, empty-window`
  - `16.58%, non-empty`
  - `1.29%, Retried draw from one_of(integers(min_value=1, max_value=51), integers(min_value=-51, max_value=-1)).filter(not_yet_in_unique_list) to satisfy filter`

The percentages refer to all 9 724 test cases of the generate phase:
`empty-window` plus `non-empty` (51.42 %) are the 5 000 passing cases, so
about 3 388 compared rules were empty until `until` and about 1 612 were
non-empty; both sides agreed on all of them.

Invalid cases: 36.87 % (about 3 585) are the `empty-horizon` event, i.e. rules
without any reference occurrence within `HORIZON` that the `assume(False)` on
line 133 discards. The `invalid` event (line 136, `ValueError` from the
reference) did not occur. The remaining invalid cases (about 1 139) carry no
event and no "gave up because" line in the statistics, so their cause is not
stated here.

## Findings

Findings: none
