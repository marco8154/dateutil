# Run log: R-9 (a) `rrule` reference-oracle BYYEARDAY empty-window long run, seed 2

Claim: R-9 (a) (`docs/claims.md`, agreement over empty rules), test in
`tests/property/test_rrule_reference_yearday_empty_prop.py` (unchanged):

- `tests/property/test_rrule_reference_yearday_empty_prop.py::test_rrule_matches_reference_yearday_empty_agreement`

This is the second independent run (seed 2) of the anchor-free BYYEARDAY
oracle, so the emptiness result rests on two seeds (seed 1 in
`docs/runs/r9e-seed1.md`, seed 2 here).

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_yearday_empty_prop.py -k empty_agreement --hypothesis-seed=2 -v --hypothesis-show-statistics
```

`-k empty_agreement` selected exactly the test above
(`collected 1 item`, `1 selected`, no deselected).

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

- Runtime: `real 1m42.533s` (shell `time`; `user 1m42.424s`, `sys 0m0.084s`); pytest reported `100.49s`.
- Exit code: 0
- pytest summary line, verbatim:

```
======================== 1 passed in 100.49s (0:01:40) =========================
```

Hypothesis statistics for the test (with `--hypothesis-show-statistics`),
verbatim:

```
tests/property/test_rrule_reference_yearday_empty_prop.py::test_rrule_matches_reference_yearday_empty_agreement:

  - during generate phase (100.38 seconds):
    - Typical runtimes: ~ 1-15 ms, of which ~ 1ms in data generation
    - 5000 passing, 0 failing, and 7060 invalid test cases
    - Events:
      * 47.10%, empty-horizon
      * 47.10%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_yearday_empty_agreement (line 141)
      * 29.92%, empty-window
      * 11.54%, non-empty
      * 1.86%, Retried draw from one_of(integers(min_value=-31, max_value=-1), integers(min_value=1, max_value=31)).filter(not_yet_in_unique_list) to satisfy filter
      * 0.69%, Retried draw from one_of(integers(min_value=-366, max_value=-1), integers(min_value=1, max_value=366)).filter(not_yet_in_unique_list) to satisfy filter

  - Stopped because settings.max_examples=5000
```

The test ran its full 5 000 examples; every collected case that was compared
passed (`5000 passing, 0 failing`). Of the passing cases, `29.92%` were
`empty-window` (empty in the `until` window but with an occurrence within the
horizon, so emptiness was compared and agreed) and `11.54%` were `non-empty`.

The `7060 invalid test cases` are not failures; the only causes visible in the
statistics are:

- draws discarded by `assume(False)` after the `empty-horizon` event — rules
  with no occurrence out to `dtstart + 30*366 days`, for which no bounded
  comparison is possible (the matching `47.10%, gave up because: failed to
  satisfy assume() ... (line 141)` event); and
- draws abandoned by the strategy's `unique=True` filters, indicated by the two
  `Retried draw from one_of(...) ... to satisfy filter` events (the
  `bymonthday` and `byyearday` value lists).

No `invalid` event (the `expand` `ValueError` branches) occurred on this seed.

## Findings

Findings: none
