# Run log: R-9 (b) `rrule` reference-oracle BYWEEKNO with BYMONTHDAY long run, seed 1

Claim: R-9 (b) (`docs/claims.md`), tests in
`tests/property/test_rrule_reference_weekno_prop.py` (unchanged):

- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno`
- `tests/property/test_rrule_reference_weekno_prop.py::test_rrule_matches_reference_weekno_count`

This is the second long run of the extended BYWEEKNO oracle (the generator draws
`bymonthday` along) so that R-9 (b) rests on two independent runs
(`docs/runs/r9b-seed1.md` is the first one).

## Command

Run in the project folder, verbatim (wrapped in the shell's built-in `time`;
GNU `/usr/bin/time` is not available in this sandbox):

```
SWARVEX_MAX_EXAMPLES=5000 TZ=America/New_York SETUPTOOLS_SCM_PRETEND_VERSION=4.0.0 .venv/bin/python -m pytest -p no:cacheprovider -p swarvex_tools.hypothesis_profile tests/property/test_rrule_reference_weekno_prop.py -k matches_reference_weekno --hypothesis-seed=1 -v --hypothesis-show-statistics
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

- Runtime: `real 0m47.875s` (shell `time`; `user 0m47.762s`, `sys 0m0.089s`); pytest reported `46.13s`.
- Exit code: 0 (recorded on a repeat run of the same command; the repeat gave
  the same statistics and the same event counts, only the timings differ)
- pytest summary line, verbatim:

```
====================== 2 passed, 26 deselected in 46.13s =======================
```

Hypothesis statistics for the tests (with `--hypothesis-show-statistics`):

- `test_rrule_matches_reference_weekno`: `5000 passing, 0 failing, and 464 invalid test cases` (generate phase 13.94 seconds); stopped because `settings.max_examples=5000`. Events:

  ```
     * 91.51%, non-empty
     * 6.50%, Retried draw from integers(0, 6).filter(lambda wd: wd != dtstart.weekday()).filter(not_yet_in_unique_list) to satisfy filter
     * 2.87%, Retried draw from integers(1, 12).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 1.67%, Retried draw from integers(0, 23).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 1.63%, Retried draw from one_of(integers(min_value=1, max_value=51).filter(lambda v: v != anchor), integers(min_value=-51, max_value=-1).filter(lambda v: v != anchor)).filter(not_yet_in_unique_list) to satisfy filter
     * 1.56%, Retried draw from integers(1, 31).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 1.35%, Retried draw from integers(0, 59).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 0.24%, Retried draw from integers(1, 51).filter(lambda v: v != anchor) to satisfy filter
     * 0.07%, Retried draw from integers(-51, -1).filter(lambda v: v != anchor) to satisfy filter
     * 0.07%, gave up because: Aborted test because unable to satisfy integers(1, 51).filter(lambda v: v != anchor)
     * 0.05%, gave up because: Aborted test because unable to satisfy integers(-51, -1).filter(lambda v: v != anchor)
  ```

  Neither the `empty` nor the `invalid` event occurred on this seed, so the
  invalid cases are the draws the strategy's filters aborted (`gave up
  because: Aborted test because unable to satisfy ...`), not test failures;
  every collected rule was non-empty and hence compared.
- `test_rrule_matches_reference_weekno_count`: `5000 passing, 0 failing, and 3517 invalid test cases` (generate phase 32.09 seconds); stopped because `settings.max_examples=5000`. Events:

  ```
     * 58.71%, compared
     * 32.75%, gave up because: failed to satisfy assume() in test_rrule_matches_reference_weekno_count (line 229)
     * 32.75%, too few
     * 6.35%, Retried draw from integers(0, 6).filter(lambda wd: wd != dtstart.weekday()).filter(not_yet_in_unique_list) to satisfy filter
     * 2.64%, Retried draw from integers(1, 12).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 1.63%, Retried draw from integers(0, 23).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 1.49%, Retried draw from integers(0, 59).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 1.36%, Retried draw from one_of(integers(min_value=1, max_value=51).filter(lambda v: v != anchor), integers(min_value=-51, max_value=-1).filter(lambda v: v != anchor)).filter(not_yet_in_unique_list) to satisfy filter
     * 1.27%, Retried draw from integers(1, 31).filter(lambda v: v != anchor).filter(not_yet_in_unique_list) to satisfy filter
     * 0.21%, Retried draw from integers(1, 51).filter(lambda v: v != anchor) to satisfy filter
     * 0.11%, Retried draw from integers(-51, -1).filter(lambda v: v != anchor) to satisfy filter
     * 0.05%, gave up because: Aborted test because unable to satisfy integers(-51, -1).filter(lambda v: v != anchor)
     * 0.04%, gave up because: Aborted test because unable to satisfy integers(1, 51).filter(lambda v: v != anchor)
  ```

  The `too few` event comes with the matching `gave up because: failed to
  satisfy assume() in test_rrule_matches_reference_weekno_count (line 229)`:
  draws with fewer than `count` occurrences until `dtstart + 1461 days` are
  discarded by design (module docstring). The `invalid` event did not occur on
  this seed, so the remaining invalid cases are the draws the strategy's
  filters aborted, not test failures.

Both tests ran their full 5 000 examples.

## Findings

Findings: none
