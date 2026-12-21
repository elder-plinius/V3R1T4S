# Criterion Review: A_2(8,4;3) >= 1353

context: fresh native Gemini subagent
confirmed_scope: The 1,353 binary 3x8 generator matrices in codewords.txt have rank 3 over GF(2) and specify 1,353 distinct three-dimensional subspaces of GF(2)^8 whose 914,628 unordered pairs all have intersection dimension at most 1 (minimum subspace distance at least 4), establishing the lower bound A_2(8,4;3) >= 1353.

## Verdict Summary

The witness in `codewords.txt` meets every clause of the verbatim full `success_criterion` for `constant-dimension-subspace-codes-table`, and also exceeds the named `p1` partial-win threshold (`A_2(8,4;3) >= 1332`). It is a full-criterion win, not merely a partial win, and is not subsumed by the Bayreuth table (`1,326`) or the Kurz survey (`arXiv:2112.11766v3`, citing `1,331`).

## Clause-by-Clause Check

### 1. Explicit witness and mathematical validity

- Criterion clause: explicit set of `M` `k`-dimensional subspaces of `F_q^n`, each given by a `k x n` generator matrix of rank `k` over `F_q`, whose pairwise intersections all have dimension `<= k - d/2`.
- File integrity: `codewords.txt` has `36,531` bytes, `1,353` lines, and SHA-256 `1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510`, matching `CLAIM.md`.
- Independent verification of `codewords.txt` (written independently of `verify_a2_843.py` and `certificate.py`):
  - Every line consists of three 8-bit binary rows separated by single spaces, forming a `3 x 8` matrix over `GF(2)`.
  - Every matrix spans exactly 8 vectors (7 nonzero), confirming rank `k = 3` over `GF(2)` for all `1,353` matrices.
  - All `1,353` subspaces are pairwise distinct (`1,353` unique vector sets).
  - Exhaustive check over all `C(1353, 2) = 914,628` unordered pairs using 256-bit vector bitmasks:
    - `743,331` pairs satisfy `|U cap W| = 1`, i.e., `dim(U cap W) = 0` (`d_S(U, W) = 6`).
    - `171,297` pairs satisfy `|U cap W| = 2`, i.e., `dim(U cap W) = 1` (`d_S(U, W) = 4`).
    - `0` pairs satisfy `dim(U cap W) >= 2`.
    - `743,331 + 171,297 = 914,628`.
  - Cross-check on 2-dimensional subspaces: every 3-dimensional subspace over `GF(2)` contains 7 two-dimensional subspaces, and all `1,353 * 7 = 9,471` two-dimensional subspaces are pairwise distinct.
- Reproduction check: running `verify_a2_843.py codewords.txt 1353`, `certificate.py`, and `certificate.py --emit` reproduced `codewords.txt` byte for byte and returned the exact counts in `REPRODUCE.md`.
- Result: PASS.

### 2. Parameter constraints

- Criterion clause: `q` a prime power `<= 9`, `n <= 19`, `d < 2k`, and `(q, n, d, k)` neither `(2, 7, 4, 3)` nor `(2, 7, 4, 4)`.
- Checked values for `(q, n, d, k) = (2, 8, 4, 3)`:
  - `q = 2` is prime (`2 <= 9`).
  - `n = 8 <= 19`.
  - `d = 4 < 2k = 6`, with `k - d/2 = 3 - 2 = 1`.
  - `(2, 8, 4, 3)` is neither `(2, 7, 4, 3)` nor `(2, 7, 4, 4)`.
- Result: PASS.

### 3. Comparison against Bayreuth table, dual cell, and literature baseline

- Criterion clause: `M` strictly greater than the larger of (a) the lower bound on `subspacecodes.uni-bayreuth.de` for `(q, n, d, k)` or its dual cell `k -> n - k` (using the newest Wayback Machine snapshot with date recorded in the claim if the live site is unreachable) and (b) every value for that cell in `arXiv` `2112.11766`, `2502.12518`, `2507.07842`, `2508.01258`, `2508.03196`, `2510.27071`, `2609.24239` or any newer paper; and `M` must not exceed the tabulated upper bound.
- Live fallback and Wayback snapshot:
  - `RECORD.md` records a single live GET attempt to `https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/` on `2026-12-21T21:43:46Z` that timed out after 20 s.
  - `CLAIM.md` and `RECORD.md` record the newest Wayback Machine snapshot `20260315045032` (`2026-03-15`, `x-archive-orig-date: Sun, 15 Mar 2026 05:16:09 GMT`).
  - Direct inspection of `bayreuth_2_8_4_3.html` (`19,635` bytes, SHA-256 `672a630e425257c98adca2de6d5fffcca9fe893aa78704ce15a1666afdb5e324`, matching `RECORD.md`) confirms the entry `A_2(8,4;3)` has best known code / lower bound `1326` (Östergård, ALCOMA15; Braun–Östergård–Wassermann 2016) and tightest upper bound `1493` (`Ahlswede_Aydinian`, `ilp_1`, `improved_johnson`, `johnson_1`).
- Dual cell equivalence:
  - For `n = 8, k = 3`, the dual cell is `A_2(8,4;5)` (`n - k = 5`), which satisfies `A_2(8,4;5) = A_2(8,4;3)` by orthogonal duality in `GF(2)^8`.
  - `RECORD.md` confirms Wayback availability queries for `table/2/8/4/5/` (HTTPS and HTTP) returned empty `archived_snapshots`, consistent with Bayreuth indexing only `k <= n/2`.
- Status source and newer arXiv papers:
  - Direct inspection of `arxiv_2112_11766_abs.html` (`38,689` bytes, SHA-256 `24723303e32759e552581a62d1225c82e1632f1df345be55454c90db8b129dd6`, matching `RECORD.md`) confirms Kurz, "Constructions and bounds for subspace codes", `arXiv:2112.11766v3` (revised `20 Dec 2025`).
  - `RECORD.md` reports `1,331` as the highest value cited in `arXiv:2112.11766v3` for `A_2(8,4;3)` (Zhou et al., WASA 2021, no public matrices).
  - Note on claim bundle completeness: `claim/` does not archive copies of the six additional arXiv papers listed in the criterion (`2502.12518`, `2507.07842`, `2508.01258`, `2508.03196`, `2510.27071`, `2609.24239`); a web check of those IDs indicates multilevel/FDRM/linkage constructions with no reported bound exceeding `1,331` for `A_2(8,4;3)` (exhaustive prior-art verification rests with the prior-art skeptic).
- Inequality checks:
  - `1,353 > 1,326` (`+27` strictly above Bayreuth lower bound).
  - `1,353 > 1,331` (`+22` strictly above `arXiv:2112.11766` / Zhou et al. bound).
  - `1,353 <= 1,493` (strictly below the tabulated upper bound `1,493`, gap `140`).
- Result: PASS.

### 4. Full criterion vs. partial wins (`p1`, `p2`)

- `p1` names `A_2(8,4;3) >= 1332` (strictly above any newer value for that cell). `M = 1,353 >= 1,332` satisfies `p1` (`+21`).
- Because `(2, 8, 4, 3)` is inside the full criterion's parameter domain and `M = 1,353` satisfies every full-criterion clause, this qualifies as a full `success_criterion` win, not merely a partial win.
- `p2` (upper-bound rational certificate) is not claimed.

### 5. Null model requirement

- The claim is a deterministic finite existence witness verified exhaustively over all `914,628` pairs with zero sampling, estimation, or statistical inference. No null model test is required.

### 6. Hidden quantifiers, stretched definitions, and scope discipline

- `CLAIM.md` restricts the claim explicitly to the fixed set of `1,353` generator matrices in `codewords.txt` and the resulting lower bound `A_2(8,4;3) >= 1353`.
- No optimality (`A_2(8,4;3) = 1353`), maximality, uniqueness, or family-wide generalization is claimed.
- Standard mathematical definitions of `k`-dimensional subspaces over `GF(2)^n`, rank, intersection dimension, and subspace distance `d_S(U, W) = 2(k - dim(U cap W))` are used without modification.

pass: true
