# dateutil absichern v1.0

This release archives the fork `marco8154/dateutil` on Zenodo. It is the state of the property tests and findings of the swarvex project "dateutil absichern" at the tagged commit; it is **not** a dateutil release. The tested source is `dateutil/dateutil` at `a78cbd8`; results hold only for the input spaces actually exercised, as recorded in `docs/limitations.md`.

## Milestones M1–M7

- M1: Hypothesis foundation for parser and time zones — shared strategies that make every claim testable as a small task.
- M2: Fuzz targets for `parse`, `isoparse`, `tzstr` and `tzical`, with long runs as simulation tasks.
- M3: `rrule` and `relativedelta` — claims R-1 to R-5 and D-1 to D-3 against RFC 5545 golden examples and standard-library oracles.
- M4: `rrule` against an independent brute-force reference — claim R-7.
- M5: `rrule` with BYSETPOS against the reference — claim R-8.
- M6: `rrule` with BYYEARDAY and BYWEEKNO against the reference — claim R-9 (a) and (b).
- M7: `rrule` with time zones against the reference — claim R-10 (a) and (b).

See `README.md` for what is shown and what is not, `docs/claims.md` for the claim register, and `docs/limitations.md` for the scope of the results.

## License

Code and tests: Apache-2.0 AND BSD-3-Clause, like upstream (`LICENSE`, `docs/decisions/0001-lizenz.md`). Texts under `docs/`: CC BY 4.0.

## How to cite

See `CITATION.cff` (DOI follows after archiving).
