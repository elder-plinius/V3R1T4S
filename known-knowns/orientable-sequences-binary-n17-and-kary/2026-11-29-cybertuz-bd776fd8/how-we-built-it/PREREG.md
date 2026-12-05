# PREREG — frozen 2026-11-27T17:55Z (before any scored attack run)

Run: 2026-11-27-1739. Target: orientable-sequences-binary-n17-and-kary (open; upstream main
4798bb4; no known-knowns entry; not in TROPHY_CASE.md).

## Registered attack plan (in priority order)

1. **p2 k-ary lane (primary)**: extract the best-known periods and Table 7 upper bounds for all
   cells (k, n), 3 <= k <= 8, 4 <= n <= 8, from Table 7 of arXiv:2507.02526 and Table 3 of
   arXiv:2603.18646v2 (and any newer source - none found at scout time). For every cell with
   k^n <= 65536 whose best known period is below the Table 7 upper bound, solve the exact
   maximum-orientable-cycle ILP on the de Bruijn graph B(k,n) (binary variable per arc/vertex,
   degree constraints, lazy subtour elimination, HiGHS) seeded with the best known sequence as
   a warm start where available. SUCCESS = a verified orientable sequence with period strictly
   between the best known and the upper bound, for at least one open cell (partial win p2 of
   the bank). Each claimed sequence is checked by the bank's verification method (exhaustive
   window/reversal check) by at least two independent implementations.
2. **p1 aperiodic lane (secondary)**: exact longest-orientable-path ILP for binary n = 17 (and
   18 if the search closes): SUCCESS = verified acyclic orientable sequence strictly longer
   than max(63594 / db.org Extended-from-OS / p+n-1 of best claims) and <= Û_n.
3. **Main n = 20 lane (tertiary)**: cycle-joining construction + local search (cycle-swap moves)
   targeting period > 519160, p <= 521964. SUCCESS = a verified sequence beating 519160.
   If nothing beats the bar, the run records the best found and stops honestly.

## Success rule (frozen)

The scored statistic is: for each cell, (best_known, upper_bound, our_verified_period). A claimed
win requires our_verified_period strictly inside (best_known, upper_bound] per the bank's p1/p2/
main definitions, verified exhaustively by two independent checkers, calibrated as below. No
threshold may change after seeing results; a new rule would need a new dated prereg.

## Calibration / null design (frozen)

The window/reversal checker must (a) ACCEPT every published exact maximum for binary n <= 7
(6, 16, 36 from the DMRW/debruijnsequence tables) after regenerating or transcribing those
sequences, and (b) REJECT a de Bruijn sequence B(2,n) (it contains reverse pairs) and reject a
sequence with a duplicated window when one is synthetically injected. These are the controls:
the checker's verdicts on positive and negative controls are recorded before any new sequence
is judged. The ILP engine is additionally calibrated on cells where the exact maximum is
proven (binary n <= 7, k-ary n <= 3, k odd n = 4): it must reproduce them exactly.

## Null tests for the search claim

Not a statistical claim: every claimed sequence is verified exhaustively by direct check of all
p cyclic windows (deterministic, no sampling), so no 400-control null applies. The negative
controls above play the null role for the checker itself.

## Budget

Attack budget: this session's laptop-hours profile. Long ILP runs go to background with
checkpoints (lesson 11) and their PIDs recorded in the dossier. Hard stop: no outward action
without the human's explicit yes.
