# Pre-registration (`PREREG.md`)

- **Frozen UTC**: `2026-12-19T16:05:00Z`
- **Target id**: `oeis-keyword-more-new-terms`
- **Sequence**: OEIS A399997, next unknown term `a(18)` ($m = 153$).
- **Budget**: ~2.5–3 hours wall clock (standard run per user request "for a few hours"), 3–4 lenses.

## Success criterion (verbatim)

Success means one new term for one OEIS sequence A-number that carries keyword 'more' in its live entry (https://oeis.org/Annnnnn and its b-file, re-fetched immediately before claiming). The term must be at least one new value at the first index not present in DATA or the b-file. It must be computed by two independently written programs (different algorithms or languages) that agree, and both must reproduce all existing terms. The term must not appear in the entry's comments/links/extensions, in the OEIS edit history (https://oeis.org/Annnnnn/history, including pending drafts), or in an OEIS search for the term value. Excluded: any A-number named in another entry of the V3R1T4S bank (bank/targets.json or an open bank proposal), e.g. A075458, A088202, A292192, A250000, A279405, A006075, A028420, A389689, A389690, A392305, A391791, A387261, A387262, A357271; those terms count only under their own targets. Near-repdigit/repunit prime-index sequences are excluded unless the claimed term lies beyond the searched limit reported by the external search project that covers them (e.g. Makoto Kamada's pages), checked live. No submission to the OEIS.

## Partial win criterion (`p2`, verbatim)

A proven lower or upper bound for the next term (e.g. exhaustive search to a limit with no hit) for a 'search' sequence, with logs.

*(Note: A399997 is a maximum-value extremal sequence, not a prime-search sequence; whether an improved lower bound alone satisfies `p2` will be evaluated literally by the CRITERION skeptic if exact `a(18)` is not closed. Our primary objective is exact `a(18)` — or, failing full closure within budget, the sharpest verified lower bound and exhaustive span exclusions / algorithmic progress.)*

## Deterministic checker & thresholds

- Independent checker `checker.py` verifies for any candidate set $S$:
  1. $|S| = n$, all elements are distinct integers in $\{0, 1, \dots, n(n-1)/2\}$.
  2. Exact count $D(S) = |\{y - x : x, y \in S,\; x < y\}|$.
- Calibration: `checker.py` must reproduce the OEIS example counts for $n \in \{3, 5, 9, 15, 16, 17\}$ and reject invalid/corrupted witnesses.
- For any **exact upper-bound proof** $a(18) \le T - 1$:
  - Every Fourier/spectral bound inequality must be certified in exact integer arithmetic (derived via exact rational / interval arithmetic with outward rounding, independently re-verified).
  - Every span $L \in [T, 153]$ must be exhaustively excluded with zero incomplete/timed-out leaves, and all prefix partitions must cover 100% of the search tree.
  - To claim full `solution_claim` for `a(18)`, two independently written programs must agree on `a(3)..a(18)`.

## Null test

`null_test: not needed because A399997 is a deterministic combinatorial extremum verified by an exact finite witness checker (for lower bounds) and exhaustive certified pruning (for upper bounds), not a statistical or heuristic signal against chance.`
