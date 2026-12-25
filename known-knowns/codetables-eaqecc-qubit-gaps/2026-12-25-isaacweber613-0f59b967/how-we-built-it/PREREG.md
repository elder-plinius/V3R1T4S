# Pre-registration (frozen before search)

frozen_utc: 2026-12-23T15:25:40Z
target_id: codetables-eaqecc-qubit-gaps
null_test: not needed because this is an explicit stabilizer object checked by a deterministic exact checker against the live table value

## Criterion (verbatim from repo/bank/targets.json, id codetables-eaqecc-qubit-gaps)

Success means, for a cell with c >= 1, an explicit stabilizer matrix S over GF(2) in symplectic form, with n-k+c rows and 2n columns (the standard EA representation), such that an independent script verifies (1) GF(2)-rank of S is n-k+c, (2) the symplectic Gram matrix S Omega S^T has GF(2)-rank exactly 2c (so exactly c ebits are needed), and (3) the EA minimum distance d, defined as in the table (minimum symplectic weight of a vector in the symplectic dual of rowspace(S) that is not in rowspace(S) ∩ its symplectic dual), is computed EXACTLY by full enumeration; and d is STRICTLY GREATER (direction: max) than d_lower for (n,k,c) in http://www.codetables.de/EAQECC/qubit.php re-fetched live immediately before claiming, with d <= d_upper.

## What will be judged

One cell only. The claim is a k x n generator matrix G over GF(4) (encoded in the object as its stabilizer matrix S = phi(C^perp_H) over GF(2), 2n columns) for which:
1. the checker recomputes GF(2) rank(S) = n-k+c, rank(S Omega S^T) = 2c, and k = n - rank(S) + c;
2. the checker computes d by full enumeration (never sampling) of every vector of span(S)^perp, separating the isotropic part span(S) ∩ span(S)^perp and taking the minimum symplectic weight outside it, and cross-checks against full enumeration of all 4^kappa - 1 nonzero codewords of the classical GF(4) code C;
3. d > live d_lower(n,k,c) in the qubit EAQECC table fetched from https://eaqecc.codetables.de/qubit.php, and d <= live d_upper;
4. the cell is not in known-knowns/codetables-eaqecc-qubit-gaps, not in an open pull request of elder-plinius/V3R1T4S, and d is not implied by any neighbouring live table cell through the table's own propagation rules.

Primary planned cell: (n,k,c) = (26,10,16), live d_lower = 8, live d_upper = 17 (fetched 2026-12-23T15:15:21Z, sha256 c84dea1ab3b3657e268462019569f0bf6b3cb15872ae0675d47ae9ae62536e6a). Threshold: d >= 9. This is the only cell to be claimed; other cells found by the search are reported as observations only, not bundled into the claim.

## Search rule (frozen)

Method A: random systematic generator matrices [I_10 | A] over GF(4), keep only Hermitian-LCD matrices (hull dimension 0), compute exact d by full enumeration (early abort below 9), stop at first matrix with d >= 9. If time allows, continue local search for larger d in the same cell, but only one final object is claimed.
Method B: a different real-code search (quasi-cyclic/quasi-twisted GF(4) codes and direct symplectic stabilizer search) documented in its own attempts/ folder; its result is not needed for the claim threshold.

A tie does not count. If no object reaches d >= 9 for the planned cell, the outcome is a negative report.
