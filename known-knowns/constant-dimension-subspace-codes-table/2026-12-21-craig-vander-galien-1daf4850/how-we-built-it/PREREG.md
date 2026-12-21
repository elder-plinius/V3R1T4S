# Preregistration for constant-dimension-subspace-codes-table (A_2(8,4;3))

Frozen UTC: 2026-12-21T21:45:00Z

## Target and criterion (verbatim)

Target id: `constant-dimension-subspace-codes-table`
Cell: `A_2(8,4;3)`

Success criterion: An explicit set of M k-dimensional subspaces of F_q^n (each given by a k x n generator matrix of rank k over F_q; q a prime power <= 9, n <= 19, d < 2k, and (q,n,d,k) neither (2,7,4,3) nor (2,7,4,4)) whose pairwise intersections all have dimension <= k - d/2, with M STRICTLY GREATER (direction: max) than the larger of: the lower bound shown for that cell (equivalently its dual cell k -> n-k) on subspacecodes.uni-bayreuth.de at verification time (if the live site is unreachable, the newest web.archive.org snapshot of that cell's table page, with its date recorded in the claim), and every value for that cell in arXiv 2112.11766, 2502.12518, 2507.07842, 2508.01258, 2508.03196, 2510.27071, 2609.24239 or any newer paper. M must not exceed the tabulated upper bound (that would mean a bug).

## Frozen verification rule and thresholds

1. Input: an explicit text file of `M` lines, each containing three 8-bit binary generator rows (`[01]{8} [01]{8} [01]{8}`).
2. Standalone checker (`verify_a2_843.py`, Python standard library only) reduces every 3x8 matrix to RREF over `GF(2)`, asserts rank 3 and distinctness of all `M` planes, checks all `7M` two-dimensional subspaces (lines) are distinct, and computes `dim(U cap W) = 6 - rank([U; W])` (and nonzero-point intersection size) for all `M(M-1)/2` unordered pairs with zero sampling.
3. Pass threshold: `M = 1353 > max(1326, 1331) = 1331`, `M <= 1493`, rank 3 for every codeword, `0` duplicate planes, `0` pairs with `dim(U cap W) >= 2` (equivalently minimum subspace distance `>= 4`).
4. Secondary independent check: Plücker/exterior-algebra checker verifying 1,353 nonzero distinct trivectors and 9,471 distinct 2-vectors, plus negative controls rejecting rank deficiency, duplicate planes, shared lines, malformed syntax, and single-digit corruption.

null_test: not needed because the claim is a deterministic existence witness of 1,353 explicit binary generator matrices checked exhaustively on all 914,628 unordered pairs against fixed published lower and upper bounds.
