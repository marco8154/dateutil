# Run log: R-9 `rrule` reference-oracle BYWEEKNO long run, seed 2

Claim: R-9 (b) (`docs/claims.md`), test in
`tests/property/test_rrule_reference_weekno_prop.py` (unchanged):
- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno`
- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno_count`

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 /work/.venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_weekno_prop.py -k matches_reference_weekno --hypothesis-seed=2 -v --hypothesis-show-statistics
```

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

- Runtime: `real 2m3.642s` (shell `time`; `user 2m3.309s`, `sys 0m0.295s`); pytest reported `120.81s`.
- Exit code: 0
- pytest summary line, verbatim:

```
================= 2 passed, 19 deselected in 120.81s (0:02:00) =================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_weekno`: `5000 passing, 0 failing, and 476 invalid test cases` (generate phase 41.83 seconds); stopped because `settings.max_examples=5000`.
- Events: `91.31%, non-empty`; retried draws to satisfy filters (`6.45%` integers(0, 6) weekday filter, `3.40%` integers(1, 12) month filter, `2.26%` weekno domain filter, `1.66%` integers(0, 23) hour filter, `1.39%` integers(0, 59) minute filter, `0.33%` integers(1, 51), `0.16%` integers(-51, -1)); `0.05%` gave up because unable to satisfy integers(-51, -1)... and `0.05%` integers(1, 51)... (aborted draws, not failures).

- `test_rrule_matches_reference_weekno_count`: `5000 passing, 0 failing, and 2239 invalid test cases` (generate phase 78.72 seconds); stopped because `settings.max_examples=5000`.
- Events: `69.07%, compared` and `21.74%, too few` (with the matching `21.74%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_weekno_count (line 214)`); retried draws to satisfy filters (`6.63%` integers(0, 6) weekday filter, `3.61%` integers(1, 12) month filter, `2.20%` weekno domain filter, `2.09%` integers(0, 23) hour filter, `1.11%` integers(0, 59) minute filter, `0.29%` integers(1, 51), `0.14%` integers(-51, -1)); `0.11%` integers(1, 51)... and `0.07%` integers(-51, -1)... aborted draws.

Both test cases ran their full 5 000 examples; the invalid cases are draws discarded by `assume(False)` (the `too few` event for rules with fewer than `count` occurrences until `until`, `invalid`/`empty` for rules the reference cannot expand) plus draws the strategy's filters aborted, not test failures.

## Findings

Findings: none

## Lead note (cycle 241)

The closing sentence of "Result" overstates the causes of the invalid cases:
the `invalid` and `empty` branches never fire with this generator (no such
event appears in the statistics above; review M6 (b), F4), and the COUNT
variant cuts at `dtstart + 1461 days`, not at `until`. The invalid cases are
the `too few` discards and the filter aborts listed above.
