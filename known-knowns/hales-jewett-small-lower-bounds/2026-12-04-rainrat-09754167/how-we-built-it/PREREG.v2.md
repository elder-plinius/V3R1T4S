# Preregistration v2 — Gallai partial win p1 (opened 2026-12-04T20:10Z)

The initial `PREREG.md` (19:54Z) froze the `(3,3)` n=22 simplex attack.  That cell
resisted every lens again, so this timestamped second plan covers the bank's
enumerated partial win `p1`, which was opened after the freeze.  It is recorded here
rather than edited into `PREREG.md`, per the kit's rule on changed plans.  The p1
criterion is fixed by the bank, so there is no threshold to fit after the fact.

## Criterion (verbatim from the bank)

- `p1`: A new exact or improved Gallai number listed as open in arXiv:2606.22155 (for example a 4-colouring of a window of length 94 or more with no monochromatic homothet of {0,1,3}, beating G_4({0,1,3}) >= 94), verified by exhaustive homothet enumeration.

## Exact statistic and checkers

For a window `{0,...,N-1}` and a colouring `c: {0,...,N-1} -> {0,1,2,3}`, count the
homothets `{b, b+k, b+3k}` with `k >= 1`, `b + 3k <= N-1` that are
monochromatic.  Accept a window iff the count is 0.  The reported value is the
largest `N` with an accepted colouring; it proves `G_4({0,1,3}) >= N+1`.

- Checker A: `check_gallai.py` in `verify-it-yourself/` (Python, standard library).
- Checker B: `check_gallai.c` in `verify-it-yourself/` (independent C).

Both must print zero monochromatic homothets and the same count of homothets.

## Threshold

The published value is `G_4({0,1,3}) >= 94` (Theorem 28(i) of arXiv:2606.22155).
Any accepted window with `N >= 94` proves `G_4 >= N+1 >= 95 > 94` and strictly
beats it.  The claim reports the largest accepted `N`.

## Baseline reproduction

The published 93-point witness is the certificate `certificates/gallai_013_window93.txt` in `ysmouhib/hj-certificates` (https://github.com/ysmouhib/hj-certificates/blob/main/certificates/gallai_013_window93.txt), sha256 `c591ca040598fd5ec2d2a586acf563de3cbb87989bcade620e3c561ef9f6d23e`.
Converted (strip the two `#` comment lines; write `i c` for each digit) it is
accepted by both checkers (1395 homothets, 0 monochromatic), reproducing
`G_4 >= 94` and validating the checkers against the published object.  The
conversion command is in `RUN_IT_YOURSELF.md`.

## Null design

null_test: not needed because the claim is an explicit finite object checked by a
deterministic exhaustive enumeration of every homothet in the window.
