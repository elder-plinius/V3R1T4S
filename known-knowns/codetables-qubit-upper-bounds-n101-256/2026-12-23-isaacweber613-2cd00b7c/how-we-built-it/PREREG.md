# PREREG (frozen 2026-12-23T15:22:01Z, before any LP for n > 100 was run)

frozen_at: 2026-12-23T15:22:01Z

## Criterion (verbatim from the bank; URL placeholders written n=N and k=K)

Success means, for some qubit cell (n,k) with 101 <= n <= 256, a proof that no [[n,k,d]] stabilizer code exists for d equal to the live table upper bound (https://codetables.de/QECC.php?q=4&n=N&k=K, re-fetched live immediately before claiming), thereby lowering it by at least 1 (direction: min upper bound), where the proof is an exact rational infeasibility certificate (Farkas dual) of the quantum weight-enumerator LP (stabilizer and normalizer enumerators linked by the quaternary MacWilliams identity, A_i <= B_i, A_i = B_i for 0 < i < d, nonnegativity, plus shadow-enumerator nonnegativity where used), checked in exact integer arithmetic by an independent script; and the new bound is NOT already implied by applying the standard propagation rules (d(n,k) <= d(n,k-1) for k >= 2, d(n,k) <= d(n+1,k), d(n,k) <= d(n-1,k+1)+1 or as stated by the table) to other live cells.

## Exact statistic / checker

- Object per cell: a JSON Farkas certificate with integer multipliers u_E0, u_E1, u_Q[j],
  v_G[j] >= 0, v_H[j] >= 0 for one (n,k,d), checked by an independent standard-library integer
  checker from the definition. PASS = VERIFIED on the explicit binomial Krawtchouk check, and a
  second recurrence-based Fraction checker agrees.
- A cell (n,k) counts if (a) a certificate verifies at d = live table upper bound U from the saved
  full-table snapshot AND at the strongest infeasible d below it found by linear descent, (b) the
  new upper D-1 is strictly below U by at least 1, (c) the closure of the saved full table under
  R1/R2/R3 at (n,k) is >= U (so the bound is not propagation-implied), and (d) the cell is absent
  from the 68 known-knowns INDEX.csv claims and from open PR searches.
- Sanity gate: the LP must be feasible at d = live lower bound (a real code is known to exist).
  Any certificate at or below the live lower bound is treated as a bug and voids the claim.
- Threshold: no numeric tolerance in the certificate decision; exact integer arithmetic only.

## Cells and order

1. Primary: [[188,1]], U = 63 from the 2026-12-23 table snapshot. Build and verify a certificate at
   d = 63; if verified, linearly descend d = 62, 61, ... until the LP is feasible, stopping before the
   live lower bound.
2. If the primary yields no verified certificate below 63, try in this order (each unclaimed and
   not propagation-implied): [[189,1]], [[194,1]], [[195,1]], [[206,1]], [[207,1]].
3. Only the first verified cell is packaged as one claim (one cell per claim). Other verified cells
   are recorded in the dossier as PROMISING, not bundled.

## Lens plan

- solver: exact shadow-LP solving and linear descent for the primary and fallback cells.
- structured: independent propagation-closure audit and a structured scan of unclaimed k=1 cells
  n >= 184 that are not propagation-implied, plus no-shadow/load-bearing checks.
- Three fresh skeptics (REPRODUCE, NOVELTY, CRITERION) will see only claim/ if a claim is built.

null_test: not needed because each claim is an explicit exact certificate checked by a deterministic integer checker against a table value; the independent exact verification and propagation check play that role.
