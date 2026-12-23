# VERDICT (criterion skeptic)

context: subagent (fresh context, claim copy only)

## Clause checks

- **Cell and live upper bound:** Parsing `data/qubit_table_full_n1-256.html` gives 33,152 cells over n=1..256 and cell `(194,1)` = `[38,65]`. The saved cell page `data/QECC_q4_n194_k1_claimtime.html` reports HTTP 200, Date Wed, 23 Dec 2026 15:52:28 GMT, lower bound 38 and upper bound 65. Thus 101 <= 194 <= 256, k=1, and the literal live upper bound is d=65. The four saved artifact SHA-256 values match `CLAIM.md`.
- **Exact certificates and LP clauses:** The LP checkers enforce A_0=1, sum A_i=2^(n-k), MacWilliams B_j via quaternary Krawtchouk K_j(i), A_j=B_j for 1<=j<d, A_j<=B_j for d<=j<=n, A_i>=0, and shadow-enumerator nonnegativity. `check/check_cert.py` and `check/check2_recurrence.py` both exit 0 on `object/cert_194_1_65_sh.json` and `object/cert_194_1_64_sh.json`; a fresh exact-arithmetic recomputation also passes both. At d=65: n=194, k=1, shadow=true, positive 2478-digit RHS, all 195 column coefficients <=0, with 64 u_Q, 2 positive v_G and 65 v_H multipliers. At d=64: shadow=true, positive 2612-digit RHS, all column coefficients <=0, with 63 u_Q, 2 positive v_G and 64 v_H multipliers. Both certificates are non-vacuous Farkas duals.
- **New upper bound:** Infeasibility of the d=64 LP rules out every stabilizer code of distance d>=64, because any such code satisfies all d=64 LP constraints. Combined with the literal d=65 certificate, this gives upper bound 63, which is 2 below the live upper bound 65.
- **Propagation exclusion:** Independent fixed-point closure under R1/R2/R3 on the live table gives closure 65 at `(194,1)`; excluding the target's own entry still implies 65 from other cells via R2 from `(195,1)=65`. Applying the 68 accepted overrides (no `(194,1)` entry) leaves closure 65; adding all 1,355 Hexagon update rows (no direct `(194,1)` row) also leaves closure 65. Thus bound 63 is not already implied by propagation.
- **Prior/public sources:** No saved comparator, accepted override, or Hexagon update row gives an equal-or-better bound for this cell or propagates to one below 65. `CLAIM.md` also records no prior accepted package naming `[[194,1]]`, no matching open PR, and no TROPHY row; the saved override/update data independently confirm no target entry and no propagation stronger than 65.

confirmed_scope: For the saved live cell [[194,1]] (full table and 2026-12-23T15:52:28Z cell page both give lower 38, upper 65), exact shadow-LP Farkas certificates at d=65 and d=64, verified by two independent exact checkers and a fresh exact-arithmetic recomputation, rule out all [[194,1,d]] stabilizer codes with d>=64 and yield upper bound 63, which is 2 below 65 and is not implied by R1/R2/R3 closure 65 even after the 68 accepted overrides and all 1,355 Hexagon updates (no direct target row), with no saved comparator and no claim-documented prior package, PR, or TROPHY record providing an equal-or-better bound.

pass: true
