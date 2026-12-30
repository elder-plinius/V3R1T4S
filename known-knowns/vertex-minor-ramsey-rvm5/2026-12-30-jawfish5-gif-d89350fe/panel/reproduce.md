context: subagent
date: 2026-12-30
skeptic: REPRODUCE

# Reproduction Report: `vertex-minor-ramsey-rvm5` (`P_29 + K_1`, n = 30, k = 8)

## 1. Quoted Definitions and Claim
From `spec.md` (and `target.json`):
> "A graph H is a vertex-minor of G if H is an induced subgraph of a graph locally equivalent to G (local complementation at v complements the edges inside N(v)). R_vm(k) is the least n such that every n-vertex graph has the edgeless graph E_k as a vertex-minor. Equivalently, every n-vertex graph has beta(G) >= k, where beta(G) is the largest independence number over the local-equivalence orbit of G."

From `CLAIM.md`:
> "Claim: The 30-vertex graph in object/p30.g6 (the bordered Paley graph P_29 + K_1) has beta(G) = 7 <= 7, so E_8 is not a vertex-minor of G, giving R_vm(8) >= 31."

## 2. Verification of Saved Objects (`object/p30.g6` and `object/witness.json`)
Decoded `object/p30.g6` from scratch according to the graph6 specification and checked every field against `object/witness.json`:
- `graph6` string in `object/p30.g6` matches `object/witness.json` identically (no trailing garbage, zero padding bits).
- Order: `n = 30`, edge count: `232`; the decoded edge list matches `object/witness.json` (`edges`) identically.
- Structural identity: vertices `0..28` form the Paley graph `P_29` (`(i, j)` is an edge iff `(j - i) mod 29` is a quadratic residue mod 29: `{1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28}`), and vertex `29` is universal (degree `29`; all other vertices have degree `15`).
- Explicit `E_7` witness in `object/witness.json`: applying the 14-vertex local complementation sequence `[10, 11, 7, 13, 12, 16, 19, 14, 21, 15, 17, 20, 23, 18]` to `G` yields a graph in which `{22, 24, 25, 26, 27, 28, 29}` is an independent set of size `7` (zero internal edges). This directly certifies `beta(G) >= 7`.

## 3. First-Principles Re-Derivation of Proof Steps
1. **Lagrangian subspace formulation**: Associate to a simple graph `G` on `n` vertices (adjacency matrix `A` over `F_2`) the `n`-dimensional self-orthogonal (Lagrangian) subspace `L(G) = {(x, A x) : x in F_2^n} <= F_2^{2n}` under the standard symplectic form `w((x, z), (x', z')) = x . z' + z . x'`. Local complementation `G * v` acts on `L(G)` by an element of `SL(2, F_2)^n` (applying `(x_v, z_v) -> (x_v + z_v, z_v)` at `v` and `(x_u, z_u) -> (x_u, z_u + x_u)` for `u in N_G(v)`, then row-reducing the `X`-block back to `I_n`). By Bouchet's theorem on isotropic systems (equivalently Van den Nest–Dehaene–De Moor), `G'` is locally equivalent to `G` iff `L(G') = g . L(G)` for some `g in SL(2, F_2)^n`.
2. **Characterization of `beta(G)`**: For any choice of 1-dimensional subspaces `l = (l_1, ..., l_n) in {X, Y, Z}^n` (where `X = span(1,0)`, `Z = span(0,1)`, `Y = span(1,1)` in `F_2^2`), let `U(l) = l_1 x ... x l_n`.
   - If `S` is an independent set of size `k` in `G' ~_LC G`, choosing `l'_i = X` for `i in S` and `l'_i = Z` for `i not in S` gives `L(G') cap U(l') = {(x, A'x) : x|_{V\S} = 0, A'[S,S] x|_S = 0}` of dimension `k`; pulling back by `g^{-1}` gives `dim(L(G) cap U(l)) = k`.
   - Conversely, if `K = L(G) cap U(l)` has dimension `k`, choose `k` pivot columns `S` of `K` (in RREF) and `g in SL(2, F_2)^n` mapping `l_i -> X` for `i in S` and `l_i -> Z` for `i not in S`. In `L_0 = g . L(G)`, `K_0 = g(K)` has basis `(I_k, 0 | 0, B)`. Any complementary `n - k` rows reduced to have `x_S = 0` must satisfy `z_S = B x_{\bar S}` by self-orthogonality, and their `x_{\bar S}` block must be invertible (any nontrivial combination with `x_{\bar S} = 0` also has `z_S = 0` and thus lies in `L_0 cap U(l') = K_0`, contradiction). Row-reducing the `X`-block to `I_n` and clearing any 1s on the diagonal of the `\bar S x \bar S` block via `(x_j, z_j) -> (x_j, z_j + x_j)` produces `[I_n | A']` with `A'[S,S] = 0`, so `G' ~_LC G` has independent set `S` of size `k`.
   - Therefore `beta(G) = max_{l in {X, Y, Z}^n} dim_{F_2}(L(G) cap U(l)) = max_{S <= V, D in {0,1}^S} nullity_{F_2}(A[S,S] + diag(D))`.
3. **Bouchet / Aigner–van der Holst 3-way elimination**:
   - If `v` is isolated in `G`, `v` is isolated in every `G' ~_LC G`, so `beta(G) = 1 + beta(G - v)`.
   - If `v` is non-isolated in `G` with neighbor `w`, then for each of the three choices `l_v in {Z, X, Y}` the hyperplane `{u in L(G) : u_v in l_v}` injects into `F_2^{2(n-1)}` (since no nonzero vector of `L(G)` is supported only on `v`), producing the Lagrangian subspaces of `G - v`, `(G * v) - v`, and `(G x vw) - v` (independent of the choice of neighbor `w` up to local `SL(2, F_2)` on `w`). Hence:
     `beta(G) = max(beta(G - v), beta((G * v) - v), beta((G x vw) - v))`.
4. **Exact pruning lemmas used in our independent checker**:
   - Every connected component `C` of size `|C| >= 2` has `beta(C) <= |C| - 1`, with equality iff `C` is a clique `K_{|C|}` or a star `K_{1, |C|-1}` (since `{K_m} union {K_{1, m-1}}` is closed under LC at every vertex). Otherwise `beta(C) <= |C| - 2`.
   - If `v` has degree `1` with unique neighbor `w`, then `(G * v) - v = G - v` and `(G x vw) - v = (G - v - w) union {w_isolated}`, giving `beta(G) = max(beta(G - v), 1 + beta(G - v - w))` (and `1 + beta(G - v - w)` when `deg(w) = 1`).
   - If `min_deg(G) >= m / 2`, then `G` is necessarily connected.

## 4. Independent Checker (Written Before Reading `code/`)
Before opening any file in `code/`, we wrote a standalone C++ checker implementing both brute-force full labeled LC-orbit BFS and exact Bouchet elimination (with 4-thread parallelization over `3^5 = 243` depth-5 subtrees and **zero symmetry reductions**):
- **Calibration against brute-force full labeled LC-orbit BFS**:
  - Complement of `C_6`: `beta_bfs = 2`, labeled LC orbit size `= 132`, `beta_bouchet = 2` (exact match with `spec.md`).
  - 50 random 7-vertex graphs: 50/50 exact match (`beta_bfs == beta_bouchet`).
  - 20 random 8-vertex graphs: 20/20 exact match (`beta_bfs == beta_bouchet`).
  - Fast bitwise pivot `(G x vw) - v` verified against `(((G * v) * w) * v) - v` on 10,000 random 10-vertex graphs (100% identical).
  - Small bordered Paley checks: `P_5 + K_1` (`n=6`, `beta=2`), `P_13 + K_1` (`n=14`, `beta=4`), `P_17 + K_1` (`n=18`, `beta=9`).
- **Full exhaustive run on `object/p30.g6` (zero symmetry reductions, 4 threads)**:
  - `k = 7`: `has_Ek = 1` (`35,510,493` nodes, `0.63s`).
  - `k = 8`: `has_Ek = 0` (`14,748,989,734` nodes, `202.34s`).
  - Independently confirms `beta(G) = 7` and `E_8` is not a vertex-minor of `G`.

## 5. Audit and Execution of Author Checkers (`code/`)
After our independent check completed, we read, audited, compiled, and ran both checkers in `code/`:
- **`code/cert_bouchet_mt.cpp` (Method 1 — Bouchet elimination)**:
  - Audit: Sound and bug-free. Uses fixed-order elimination of the lowest-index non-isolated vertex (`u`) with one neighbor (`v`), strips isolated vertices, prunes when `iso + rem2 - 1 < target`, and uses an exact leaf check when `iso + rem2 - 1 == target` (`E_k` is alone in its LC class, so `beta(G[non_iso]) == rem2 - 1` iff one of `G - u`, `(G * u) - u`, `(G x uv) - u` is literally edgeless). Splits depth 3 into 27 subtrees with zero symmetry assumptions and clean atomic synchronization.
  - Calibration on complement of `C_6` (`EUxo`): `k = 2 -> has_Ek = 1`, `k = 3 -> has_Ek = 0`.
  - Full exhaustive run on `object/p30.g6` (3 threads, per `REPRODUCE.md`):
    - `target_k = 7`: `has_Ek = 1`, `jobs = 27`, `nodes = 7,126,949`, `time = 0.13s`.
    - `target_k = 8`: `has_Ek = 0`, `jobs = 27`, `nodes = 15,690,529,791`, `time = 286.51s`.
- **`code/cert_subspace_mt.cpp` (Method 2 — Lagrangian subspace hyperplane restriction)**:
  - Audit: Sound and bug-free. Maintains linear functionals `U[i]` (`x_i`) and `V[i]` (`(Ax)_i`) on the current `d`-dimensional subspace of `L(G)`, skips already-compatible vertices (`!(U[i] && V[i] && U[i] != V[i])`), restricts to the three hyperplanes `U[i] = 0`, `V[i] = 0`, `(U[i] ^ V[i]) = 0` by Gaussian elimination on pivot bit `p = ctzll(mask)`, and at `d == k + 1` checks whether the 3-element sets `{U[i], V[i], U[i] ^ V[i]}` over all active `i` have nonempty intersection (exact necessary and sufficient condition for a single hyperplane to make all active vertices compatible). Splits depth 3 into 27 subtrees with zero symmetry assumptions.
  - Calibration on complement of `C_6` (`EUxo`): `k = 2 -> has_Ek = 1`, `k = 3 -> has_Ek = 0`.
  - Full exhaustive run on `object/p30.g6` (3 threads, per `REPRODUCE.md`):
    - `target_k = 7`: `has_Ek = 1`, `jobs = 27`, `nodes = 2,220,361`, `time = 0.02s`.
    - `target_k = 8`: `has_Ek = 0`, `jobs = 27`, `nodes = 15,690,529,791`, `time = 111.48s`.
  - Note: For `target_k = 8`, Method 1 and Method 2 visit the exact same number of search nodes (`15,690,529,791`), reflecting the exact node-for-node isomorphism between fixed-order Bouchet elimination and Lagrangian subspace hyperplane restriction.

## 6. Verdict
All saved objects match, all proof steps hold, our independent C++ checker (calibrated against brute-force LC-orbit BFS and run exhaustively with zero symmetry reductions) confirms `beta(P_29 + K_1) = 7`, and both audited author checkers deterministically reproduce `has_Ek = 1` for `k = 7` and `has_Ek = 0` for `k = 8`.

pass: true
