# Preregistration — frozen 2026-12-09T14:12Z

## Criterion (verbatim from the bank)

Success means an explicit r-colouring of [t]^n (given as a full table, or as a function of the letter-count vector if it is symmetric) with no monochromatic combinatorial line, verified by two independent checkers, proving HJ(t,r) >= n+1, where n+1 is STRICTLY GREATER (direction: max) than the best lower bound for that (t,r) at verification time: the maximum over the latest version of https://arxiv.org/abs/2606.22155 re-fetched live immediately before claiming, the ysmouhib/hj-certificates repository, and a fresh arXiv search for 'Hales-Jewett' lower bounds over the last 24 months. Bounds that only hold for a restricted line family (bracket, q-fold or interval lines) do not count.

Partial wins `p1` and `p2` are as quoted in `target.md`.

## Statistic and checkers

For each candidate, the statistic is the number of violated constraints, counted
by exhaustive enumeration:

- 1-D Gallai: monochromatic homothets `{c, c+ka, c+kb}` in the window.
- Rado: monochromatic homothets of `{0,1,3}` or `{0,2,3}`.
- `ah(3,4)`: rainbow combinatorial lines of `[3]^4` in a surjective colouring.
- HJ: monochromatic corner tuples of the simplex (symmetric) or full lines
  (block-symmetric).

Acceptance requires zero violations, checked by two independent implementations.

## Thresholds

A candidate is claimed only if it strictly beats the value in `scout.md` (and the
live re-fetch), with the correct off-by-one (`N` points => `G >= N+1`; `[t]^n` =>
`HJ >= n+1`; `r` colours => `ah >= r+1`).  Ties are not wins.

## Decision rule

`solution_claim` / `partial_win_claim` only for a zero-violation object that
strictly beats the live value and passes two checkers.  Capped searches, near-misses
and matches are `progress` or `nothing`.

## Null design

null_test: not needed because every claim is an explicit finite object checked by a
deterministic exhaustive enumeration of all constraints, not a search, key, period
or "beats chance" statistic.

## Baseline reproduction

`G4({0,1,3})` at 93 points is reproduced from `Theorem 28(i)` before the `N=99`
attempt.  The other targets are calibrated by re-deriving the paper's stated
off-by-one and by checking the known n=21 HJ certificate.
