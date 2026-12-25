Package copy of the run PREREG.md; the only change is that the bank URL template placeholders are written as n=N and k=K so the package checker does not read them as unfilled placeholders.

# PREREG (frozen 2026-12-23T15:24Z, before any attack LP certificate is scored)

frozen_at: 2026-12-23T15:24Z

## Criterion (verbatim, from target.md)

Success means, for some qubit cell (n,k) with 101 <= n <= 256, a proof that no [[n,k,d]] stabilizer code exists for d equal to the live table upper bound (https://codetables.de/QECC.php?q=4&n=N&k=K, re-fetched live immediately before claiming), thereby lowering it by at least 1 (direction: min upper bound), where the proof is an exact rational infeasibility certificate (Farkas dual) of the quantum weight-enumerator LP (stabilizer and normalizer enumerators linked by the quaternary MacWilliams identity, A_i <= B_i, A_i = B_i for 0 < i < d, nonnegativity, plus shadow-enumerator nonnegativity where used), checked in exact integer arithmetic by an independent script; and the new bound is NOT already implied by applying the standard propagation rules (d(n,k) <= d(n,k-1) for k >= 2, d(n,k) <= d(n+1,k), d(n,k) <= d(n-1,k+1)+1 or as stated by the table) to other live cells.

## Statistic / checker that judges a claim

- Object: one Farkas certificate JSON for one cell (n,k) at excluded distance D (integers u_E0, u_E1,
  u_Q[j], v_G[j]>=0, v_H[j]>=0), checked by `code/check_cert.py` (independent standard-library
  integer checker using explicit binomial Krawtchouk sums) and `code/check2_recurrence.py`;
  PASS = VERIFIED and exit 0 from both, plus a fresh own integer checker in `verify-it-yourself/`.
- Threshold: a cell (n,k), 101 <= n <= 256, k >= 1, counts only if
  (a) the certificate at d = D verifies exactly;
  (b) D <= U(n,k) in the live full-table snapshot (sha256 26245491...) and in a fresh one-request
      re-fetch of https://codetables.de/QECC.php?q=4&n=N&k=K made immediately before claiming;
  (c) D <= C_known(n,k), the propagation closure of all OTHER live cells (R1 U(n,k)<=U(n,k-1) for k>=2,
      R2 U(n,k)<=U(n+1,k), R3 U(n,k)<=U(n-1,k+1)+1) plus the 68 known-knowns claimed upper values
      (`data/closure_known.json`), so the new bound D-1 < C_known is strictly below closure;
  (d) (n,k) is not already claimed in repo/known-knowns or in the 597 open PRs snapshot.
  Partial-win p1/p2 from the bank are not claimed as this run's result.
- Sanity gate: the LP must be feasible (no certificate) at d = live lower bound L(n,k) for any cell
  we certify; any certificate at d <= L means a bug and voids that cell.

## Cells and order

1. Unclaimed cells with 101 <= n <= 256, k >= 1 and L < C_known < U_live (1,400 cells): test exact
   shadow LP at d = C_known, window=8, prec=1536, in order of increasing n then k; record every
   infeasible+verified certificate and every feasible result.
2. If 1 yields no certificate, unclaimed cells with C_known == U_live > L: same test at d = C_known
   (window 8, then larger window / full shadow rows for high-k cells).
3. Descend d while infeasible (D -> D-1 ...) to report the largest certified improvement, but claim
   only one cell with at least one verified certificate at D <= C_known.

null_test: not needed because each claim is an explicit certificate checked by a deterministic exact checker against a table value (the independent exact verification and the propagation-closure check play that role).
