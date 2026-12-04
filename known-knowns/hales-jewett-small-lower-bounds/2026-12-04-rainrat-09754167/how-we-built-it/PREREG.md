# Preregistration — frozen 2026-12-04T19:54Z

## Criterion (verbatim from the bank)

Success means an explicit r-colouring of [t]^n (given as a full table, or as a function of the letter-count vector if it is symmetric) with no monochromatic combinatorial line, verified by two independent checkers, proving HJ(t,r) >= n+1, where n+1 is STRICTLY GREATER (direction: max) than the best lower bound for that (t,r) at verification time: the maximum over the latest version of https://arxiv.org/abs/2606.22155 re-fetched live immediately before claiming, the ysmouhib/hj-certificates repository, and a fresh arXiv search for 'Hales-Jewett' lower bounds over the last 24 months. Bounds that only hold for a restricted line family (bracket, q-fold or interval lines) do not count.

## Exact statistic and checkers

A candidate is a table `(v, colour)` for every `v in T_22^(3)` (276 cells).  It is
accepted iff every corner tuple `v + m e_i` (`m >= 1`) is non-monochromatic.

- Checker A: `attempts/cube-walk/code/check_symmetric.py` (Python, written from the
  definition; positive on the published `[3]^21` certificate, negative on a
  deliberately corrupted table, `--brute` cross-checked on `[3]^8`).
- Checker B: `attempts/cube-sat/code/hj_check.c` (independent C enumeration).

Both must report zero monochromatic lines, and the cell/constraint counts must agree.

## Thresholds (strict, direction max)

The live record is `HJ(3,3) >= 22` (Table 1 of arXiv:2612.00469; Question 67(i) of
arXiv:2606.22155).  A line-free colouring of `[3]^22` proves `HJ(3,3) >= 23`, which
is strictly greater.  A colouring of `[3]^21` is a tie and is not a win.

## Decision rule

`solution_claim` only if Checker A and Checker B both accept a `[3]^22` table and
the live status source still shows the lower bound at `22`.  A refutation of the
symmetric instance (all 24 cubes UNSAT with a checked proof) is reported as
`progress` and decides Question 67(i); a solver UNSAT answer without a checked
proof is reported as evidence only.  A capped or partial search is `nothing`.

## Null design

null_test: not needed because the claim is an explicit finite object checked by a
deterministic exhaustive enumeration of every corner tuple, not a search, key,
period or "beats chance" statistic.

## Baseline reproduction

`data/hj33_ge22_T21.cert` (253 cells) PASSes both checkers.  The 24-way split is
calibrated on the same n=21 instance: its 24 corner patterns include the true one,
and the corresponding cube must be SAT.
