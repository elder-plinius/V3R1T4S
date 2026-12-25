# PREREG (frozen 2026-12-23T15:50:00Z, before any new LP for this continuation)

frozen_at: 2026-12-23T15:50:00Z

## Criterion (verbatim from the bank; URL placeholders written n=N and k=K)

Success means, for some qubit cell (n,k) with 101 <= n <= 256, a proof that no [[n,k,d]] stabilizer code exists for d equal to the live table upper bound (https://codetables.de/QECC.php?q=4&n=N&k=K, re-fetched live immediately before claiming), thereby lowering it by at least 1 (direction: min upper bound), where the proof is an exact rational infeasibility certificate (Farkas dual) of the quantum weight-enumerator LP (stabilizer and normalizer enumerators linked by the quaternary MacWilliams identity, A_i <= B_i, A_i = B_i for 0 < i < d, nonnegativity, plus shadow-enumerator nonnegativity where used), checked in exact integer arithmetic by an independent script; and the new bound is NOT already implied by applying the standard propagation rules (d(n,k) <= d(n,k-1) for k >= 2, d(n,k) <= d(n+1,k), d(n,k) <= d(n-1,k+1)+1 or as stated by the table) to other live cells.

## Exact statistic / checker

- Object of a claim: one cell (n,k) with exact integer Farkas certificates for the shadow LP at
  d = live upper U and at the strongest infeasible d found by linear descent. A cell counts if
  the strongest infeasible d gives a new upper D-1 strictly below U by at least 1, strictly below
  every comparator found publicly (including Hexagon updates), and not implied by R1/R2/R3
  closure of the live table, the accepted overrides, or the Hexagon overrides.
- Checkers: independent standard-library integer `check_cert.py` and recurrence/Fraction
  `check2_recurrence.py`. PASS = both return 0 and print VERIFIED/PASS. No numeric tolerance.
- Sanity gate: LP must be feasible at the live lower bound; a certificate at or below lower bound
  voids the claim.

## Cells and order

1. [[189,1]], U=63; descend d=62,61,...
2. [[194,1]], U=65; descend d=64,63,...
3. [[195,1]], U=65; descend d=64,63,...
4. [[205,1]], U=69; descend d=68,67,62,... and package only if final upper <=67 (beats Hexagon 68).
5. [[206,1]], U=69; descend d=68,67,...
6. [[207,1]], U=69; descend d=68,67,...
7. Optional after the six: soft cell [[109,2]] (live 24..37) or high-k [[200,20]] (34..59) /
   [[256,60]] (35..63) with wider rows if time allows.

One claim per cell; each claim gets its own three-skeptic panel and outbox package.

null_test: not needed because each claim is an explicit exact certificate checked by a deterministic integer checker against a table value; independent exact verification and propagation checks play that role.
