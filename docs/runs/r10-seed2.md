# Run log: R-10 `rrule` reference-oracle tz long run, seed 2

Claim: R-10 (a) (`docs/claims.md`), test in
`tests/property/test_rrule_reference_tz_prop.py` (unchanged):
- `tests/property/test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz`
- `tests/property/test_rrule_reference_tz_prop.py::test_rrule_matches_reference_tz_count`

Each is parametrized over the two time-zone data sources (`tzpath`, `tzdata`).

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 /work/.venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_tz_prop.py -k matches_reference_tz --hypothesis-seed=2 -v --hypothesis-show-statistics
```

## Environment

- Commit: `a7ee9395b8878e1c5ea41c609c8729d8483305be` (task base commit; `git rev-parse HEAD` was not available: the sandbox has no `git` and no `.git` folder)
- Python: `3.13.18 (main, Nov  5 2026, 07:59:38) [GCC 14.2.0]`
- hypothesis: `6.170.5`
- tzdata: `2026.6`
- `sha256sum tests/property/test_rrule_reference_tz_prop.py`:
  `935a308dfd56ef6a9ca8da8e57f6cf46dc93f08c9b741229324b920ab4e38292  tests/property/test_rrule_reference_tz_prop.py`
- `sha256sum tests/property/rrule_reference.py`:
  `ec021dcc2bf2669eec7de3f3ed30ff8b538fb1904e169bee0fbfcffdc285bf24  tests/property/rrule_reference.py`
- Hypothesis profile line from pytest:
  `hypothesis profile 'swarvex' -> database=None, deadline=None, print_blob=True, max_examples=5000, suppress_health_check=(HealthCheck.too_slow,)`

## Result

- Runtime: `real 3m7.630s` (shell `time`; `user 3m4.947s`, `sys 0m2.624s`); pytest reported `184.78s`.
- Exit code: 0
- pytest summary line, verbatim:

```
================= 4 passed, 7 deselected in 184.78s (0:03:04) =================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_tz[tzpath]`: `5000 passing, 0 failing, and 1074 invalid test cases` (generate phase 45.27 seconds); stopped because `settings.max_examples=5000`.
  - Events: `82.32%, compared`; `46.39%, zoneinfo`; `42.06%, gettz`; `19.44%, fold`; `1.12%, gap`; `0.10%, collision`; `5.53%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 241)`; `0.51%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 248)`; `0.10%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 259)`; retried draws to satisfy filters (`3.29%` integers(0, 6).filter(lambda v: v != anchor).filter(not_yet_in_unique_list), `2.62%` integers(0, 23).filter(lambda v: v != anchor).filter(not_yet_in_unique_list), `0.02%` TupleStrategy... integers(1, 5)... integers(0, 6)..., `0.02%` TupleStrategy... integers(1, 53)...).
- `test_rrule_matches_reference_tz[tzdata]`: `5000 passing, 0 failing, and 1074 invalid test cases` (generate phase 46.01 seconds); stopped because `settings.max_examples=5000`.
  - Events: identical to `[tzpath]`: `82.32%, compared`; `46.39%, zoneinfo`; `42.06%, gettz`; `19.44%, fold`; `1.12%, gap`; `0.10%, collision`; `5.53%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 241)`; `0.51%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 248)`; `0.10%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz (line 259)`; retried draws to satisfy filters (`3.29%`, `2.62%`, `0.02%`, `0.02%`).
- `test_rrule_matches_reference_tz_count[tzpath]`: `5000 passing, 0 failing, and 894 invalid test cases` (generate phase 47.06 seconds); stopped because `settings.max_examples=5000`.
  - Events: `84.83%, compared`; `49.95%, gettz`; `45.67%, zoneinfo`; `19.31%, fold`; `0.10%, gap`; `4.24%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz_count (line 288)`; retried draws to satisfy filters (`2.05%` integers(0, 6).filter..., `1.70%` integers(0, 23).filter..., `0.02%` TupleStrategy... integers(1, 5)...).
- `test_rrule_matches_reference_tz_count[tzdata]`: `5000 passing, 0 failing, and 894 invalid test cases` (generate phase 46.14 seconds); stopped because `settings.max_examples=5000`.
  - Events: identical to `[tzpath]`: `84.83%, compared`; `49.95%, gettz`; `45.67%, zoneinfo`; `19.31%, fold`; `0.10%, gap`; `4.24%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_tz_count (line 288)`; retried draws to satisfy filters (`2.05%`, `1.70%`, `0.02%`).

All four test cases ran their full 5 000 examples; the invalid cases are draws discarded by `assume(False)`, not test failures: line 241 (dtstart does not exist in its zone at fold 0), line 248 (`_gap_candidate_after_until`, the known finding in `docs/reports/r10-gap-candidate-before-dtstart.md`), line 259 (colliding instants, claim R-10 (b)) and, in the COUNT test, line 288 (dtstart does not exist); the `empty` event does not occur in this run. The statistics give no cause for the rest of the invalid cases.

(Lead correction, cycle 288: the closing paragraph first named "empty expansion" as a cause; the run has no `empty` event.) No `Falsifying example` was produced.

## Findings

Findings: none
