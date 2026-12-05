# Honesty Gate: `levine-hat-two-player-value`

status: CONFIRMED_PARTIAL
confirmed_scope: Exact rational certification of V_{2,4} = 89/256 = 0.34765625 via full canonical branch-and-bound search over all 178,973,355 restricted growth string states covering all 4-hat strategies (Partial Win p1).

## Gate Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Independent verification of bucket reduction, calibrations h=1..3, full canonical search in `how-we-built-it/canonical_search.rs` built with `how-we-built-it/Cargo.toml` certifying max wins strictly 89/256 in recorded `5.17 s` run time, and standalone Python simulation of `object/v24_exact_certificate.json` in `verify-it-yourself/check_v24.py`).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Status source arXiv:2508.01737v2 confirmed open; first all-pairs search across asymmetric and symmetric 4-hat strategies confirming the h=4 lower bound that arXiv:2508.01737v2 calls likely sharp without proof; zero prior claims in `TROPHY_CASE.md`).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Literal clause-by-clause satisfaction of Partial Win p1 with exact rational value and certified optimal witness pair).
- **Verdict**: CONFIRMED_PARTIAL (Partial Win p1 candidate certified, packaged for draft submission).
