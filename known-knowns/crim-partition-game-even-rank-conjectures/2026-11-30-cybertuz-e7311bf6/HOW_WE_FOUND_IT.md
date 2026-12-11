# HOW WE FOUND IT — contributor text, unverified

(The account below is written by the contributor, not checked by the panel. The panel's verdicts
live in panel/; the checker is verify-it-yourself/.)

## The brief

The CRIM game (arXiv:2606.16828v1) plays row moves (delete a part) and column moves (decrement
every part ≥ j, drop zeros) on integer partitions under normal play. The paper conjectures that
P-positions have even Dyson rank (C1), that melds of losing thick hooks are losing (C7), that
stacks of losing hooks are losing (C8), and characterizes PSC N-positions as stacks of odd hooks
ending [1] (C9, verified by the authors only to n ≤ 50). The bank asked for a formal proof
(branch A) or a counterexample (branch B); the partial win ladder (as updated by draft PR #1095)
climbs by exhaustive verification with two independent solvers — first to n ≤ 65 (done
2026-11-16 by a prior run), then to n ≤ 75. We took the n ≤ 75 rung.

## What we did

Two solvers, written in isolated contexts, neither seeing the other's code:

- **Solver A** (extender lens, C): partitions enumerated in descending-tuple lexicographic order,
  each mapped to a dense index by a combinatorial rank table P(k, ≤ m); one ascending-size pass
  computes Grundy values (mex over the move set, represented as a contiguous interval after the
  interval hypothesis was validated to n = 14), the meld-of-≥1 flag for C7 splits, the PSC peel
  under two readings for C9, OAE/EAO theorem checks, and per-n agreement hashes
  (FNV1a64 of the part tuple, weighted by G+1). 178 s single core to n = 75; a timed re-run was
  byte-identical.
- **Solver B** (independent-rerun lens, C): partitions stored ascending and enumerated in
  ascending colexicographic order (largest-part-major blocks, recursive capped remainder) with a
  perfect-packing rank from a Q[s][c] table; memoized DFS over explicit move generation,
  validated against its own naive Python reference on all partitions ≤ 20 (and ≤ 26 on the full
  output) before the big run. 33 s to n = 75.

Both run the same calibration battery: the six printed Grundy anchors (G([2,2,1]) = 3,
G([4,4,3,2,1]) = 3, G([3,3,2,1]) = 2, G([5,5,4,3,2,1]) = 5, G(PS₆) = 1, G(PS₇) = 3),
Proposition 10 on all 2-part partitions, Theorem 11 (with the λ₁ ≥ 3 guard the literal statement
needs) on all 3-part partitions, and the n ≤ 65 baseline of the prior run. All pass.

## What failed first

- Solver A's first Theorem 11 reading (hook ⟺ λ₃ = 1 for 3-part partitions) failed calibration;
  the correct reading is λ₂ = 1. Dead.
- Solver A's conjugate lookup initially filled only single indices, leaving gaps for repeated
  parts; caught by the G(λ) = G(λ′) test at n ≤ 14. Fixed by interval fill.
- A calibration overflow guard (queries beyond the computed NMAX) was added after the failure
  mode was noticed during development.
- Solver B's first version had a parity off-by-one and a conjugate-height pointer bug, both
  caught by its small-n reference comparison before any large run.
- The mex-interval hypothesis (reachable Grundy sets are contiguous) was validated only to
  n = 14; the invariant "G > 0 iff some move reaches G = 0" was checked directly at every n ≤ 75,
  so no conjecture verdict depends on the hypothesis. Grundy values above 0 matter only in the
  six printed anchors.
- An early sweep counted the empty partition inconsistently against the baseline conventions;
  the run was restarted with pinned conventions (P includes [], psc includes [], the 0..65
  rollup expects 15,587 = 15,586 + []). The v1 outputs are preserved in the run folder.

## Outcome

Zero violations of C1/C7/C8/C9 anywhere in 0 ≤ n ≤ 75; A and B agree on every field at every n
(including the per-n hashes and the full rank histograms); all calibrations pass; the n ≤ 65
baseline reproduces exactly. Claim level: partial_win_claim (the PR-#1095-proposed p1).
