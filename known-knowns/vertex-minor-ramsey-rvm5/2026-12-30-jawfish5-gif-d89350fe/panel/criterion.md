context: subagent
date: 2026-12-30

# CRITERION skeptic review: vertex-minor-ramsey-rvm5 (N = 30, k = 8)

## Verdict

The claim in `CLAIM.md` literally meets the full success criterion of `vertex-minor-ramsey-rvm5` (`spec.md`, `target.json`) for `k = 8`, `N = 30`. It is not a partial win (neither `p1` nor `p2` is claimed) and is not subsumed by either partial win or bundled with another cell (such as `k = 9`, `N = 32` via disjoint union with `K_2`).

## Clause-by-clause audit of `success_criterion`

1. **Explicit graph G (graph6 or edge list) on N vertices:**
   - Met. `object/p30.g6` and `object/witness.json` (`graph6` and `edges`) were parsed independently and agree identically: simple, loopless, undirected graph on `N = 30` vertices with `232` edges, exact bordered Paley graph `P_29 + K_1` (degrees `15` on vertices `0..28`, `29` on universal vertex `29`).
2. **Integer k in 5..9:**
   - Met. `k = 8` is in `5..9`.
3. **`beta(G) <= k-1` (equivalently `E_8` is not a vertex-minor of `G`):**
   - Lower bound `beta(G) >= 7`: directly verified from the definition by applying the 14-vertex `lc_sequence` in `object/witness.json` (`explicit_E7_witness`) to `object/p30.g6` and confirming `{22, 24, 25, 26, 27, 28, 29}` is an independent set of size 7. Both supplied checkers also return `has_Ek=1` at `target_k=7` (`1.48s` for `code/cert_bouchet_mt.cpp`, `0.17s` for `code/cert_subspace_mt.cpp`, 1 thread, `nice -n 10`), confirming non-vacuity.
   - Upper bound `beta(G) <= 7` (`has_Ek=0` at `target_k=8`): full execution on `object/p30.g6` (~5 min + ~2 min) is left to the REPRODUCE skeptic per panel division of labour; both supplied checkers were audited line-by-line for mathematical exactness and calibrated on small instances (below).
4. **`N` strictly greater (direction: max) than the largest order known at verification time, and status re-check:**
   - Re-fetched `https://arxiv.org/abs/2604.13434` once honestly on 2026-12-30 (HTTP 200): still `v1` (15 Apr 2026), Corollary 6.3 gives `N = 22` for `k = 8`.
   - `CLAIM.md` also notes Danielsen & Parker (`arXiv:0804.2576v2` Table 6: `N = 25` with `deg(Q) = beta = 6`, giving `N = 27` with `beta <= 7` via disjoint union with `K_2`). `N = 30` is strictly greater than both `22` and `27`.
   - Full literature novelty across equivalent names (`deg(Q(G))`, self-dual additive `GF(4)` / graph-state codes) is the NOVELTY skeptic's remit.
5. **`beta(G) <= k-1` must be certified by two independent exact methods (see `verification_method`):**
   - Met on the merits, kit rules, and repository precedent (detailed analysis below).
6. **Sanity clause (`N >= 15` for `k = 5`):**
   - Not applicable (`k = 8`).

## Audit of deviations from `verification_method`

The supplied checkers deviate from the literal text of `verification_method` in two ways:

1. **Method 1 (`code/cert_bouchet_mt.cpp`) vs. spec's Method 1:**
   - *Deviation:* `verification_method` describes iterating over every `k`-set `S` and trying all neighbours `w` for the pivot. `code/cert_bouchet_mt.cpp` eliminates non-isolated vertices in fixed index order (`u = ctzll(non_iso)`) and pivots on one neighbour (`v = ctzll(adj[u] & non_iso)`), branching three ways (`G - u`, `G*u - u`, `(G*u*v*u) - u`) with isolated-vertex peeling and an exact leaf edgelessness check when `iso + rem2 - 1 == target`.
   - *Exactness:* Provably exact by Bouchet's theorem on vertex-minors / isotropic systems and the Aigner-van der Holst (2004) recurrence for the interlace polynomial `Q(G)` (`deg(Q(G)) = beta(G)`). Note that `do_pivot` applies `G*u*v*u` without swapping vertex labels before deleting `u`; since `G*u*v*u = G*v*u*v` and LC at `v != u` commutes with deleting `u`, `(G*u*v*u) - u = ((G*v*u) - u)*v` is locally equivalent to the third elementary vertex-minor `(G*v*u) - u`, preserving `beta` exactly. No symmetry assumptions, heuristics, or caps are used (`expand_jobs` enumerates all 27 depth-3 subtrees).

2. **Method 2 (`code/cert_subspace_mt.cpp`) vs. spec's Method 2:**
   - *Deviation:* `verification_method` specifies BFS over the full labeled LC orbit of `G`. `REPRODUCE.md` replaces this with an exhaustive search over `F_2^n` for a `k`-dimensional compatible subspace (`max_{S, D} nullity_{F_2}(A[S] + D)`).
   - *Necessity and exactness:* Full labeled LC orbit BFS is computationally infeasible for every `k = 8` (`N > 22`) and `k = 9` (`N > 26`) target explicitly permitted by `success_criterion` (even at `N = 10`, Bae's extremal graphs have orbit `8,712` and Petersen has `26,520`). Treating `verification_method`'s Method 2 as forbidding an exact substitute at `N = 30` would make the `k = 8..9` branches of `success_criterion` impossible. The operative requirement in `success_criterion` is "two independent exact methods". `code/cert_subspace_mt.cpp` is mathematically exact by Aigner-van der Holst (2004, Theorem 2): `beta(G) = deg(Q(G)) = max_{S, D} nullity_{F_2}(A[S] + D)`. Every branch (`U[i]`, `V[i]`, `U[i] ^ V[i]`) is guaranteed nonzero whenever `U[i] && V[i] && U[i] != V[i]`, Gaussian bit-elimination preserves functional restrictions to `ker(mask)`, and the `d == k + 1` codimension-1 check (nonempty intersection of `{u_i, v_i, u_i + v_i}` over rank-2 pairs) is exact.

3. **Independence assessment and precedent:**
   - *What differs:* Distinct mathematical formulations and state representations — graph adjacency matrices with local complementation/pivot and induced-subgraph edgelessness checks (`code/cert_bouchet_mt.cpp`) versus `F_2` linear functional pairs `(U[i], V[i])` with Gaussian bit-elimination and 3-set functional intersection (`code/cert_subspace_mt.cpp`).
   - *What is shared:* Both rely on the same underlying 3-way isotropic-system decomposition at the lowest-index active vertex (explaining why both visit `351` DFS nodes on Bae's `C_5 join C_5` at `k = 4`, though branch ordering differs on positive instances) and share `parse_graph6` and the depth-3 `expand_jobs` thread-pool harness.
   - *Precedent:* Repository precedent (e.g., `regular-graph-counts-next-order` in `known-knowns/`) passes two methods that share an underlying mathematical decomposition when their representations, algorithms, and core code differ and small-case calibration rules out common-mode theoretical error.

4. **Calibration check (not shipped in `claim/`, run directly here):**
   - Complement of `C_6`: full labeled LC orbit BFS gives `beta = 2`, `orbit = 132`. Both `code/cert_bouchet_mt.cpp` and `code/cert_subspace_mt.cpp` return `has_Ek=1` at `k = 2` and `has_Ek=0` at `k = 3`.
   - Bae's 10-vertex extremal graph `G_6 = C_5 join C_5` (from `arXiv:2604.13434v1` Section 5.2, HTTP 200): full labeled LC orbit BFS gives `beta = 3`, `orbit = 8712`. Both checkers return `has_Ek=1` at `k = 3` and `has_Ek=0` at `k = 4`.
   - Additional controls: Petersen graph (`beta = 5`, `orbit = 26520`), `P_9 + K_1` (`beta = 5`, `orbit = 26696`), and 30 random 7-vertex graphs (`p in {0.3, 0.5, 0.7}`): `0` mismatches between full labeled LC orbit BFS, Method 1, and Method 2.

## Hidden quantifiers, stretched definitions, and null models

- No hidden quantifiers or stretched definitions found: `beta(G)` is the exact maximum independence number over the full LC orbit (not `alpha(G)`), `E_8` is checked literally (alone in its LC class), and no automorphism/symmetry reduction is assumed in either checker.
- Null models: not applicable to an exact deterministic graph-invariant certification; non-vacuity and calibration controls (above) all pass.

## Scope boundaries

- Full `k = 8` execution of `code/cert_bouchet_mt.cpp` and `code/cert_subspace_mt.cpp` on `object/p30.g6` is verified by the REPRODUCE skeptic.
- Full literature novelty (whether `beta(P_29 + K_1) = 7`, equivalently `deg(Q) = 7`, or a larger graph with `beta <= 7` is already published) is verified by the NOVELTY skeptic.
- Minor packaging note (non-blocking): `claim/` does not ship a calibration log for `C_6` complement, Bae's 10-vertex graphs, and random 7-vertex graphs; this skeptic ran and verified those calibrations directly.

confirmed_scope: The 30-vertex bordered Paley graph P_29 + K_1 in object/p30.g6 (232 edges, matching object/witness.json) meets the full success criterion of vertex-minor-ramsey-rvm5 for k = 8 (N = 30, strictly above the N = 22 bound of arXiv:2604.13434v1 Corollary 6.3 and the N = 27 bound from arXiv:0804.2576v2 Table 6 plus K_2), with beta(G) >= 7 directly verified from object/witness.json and two calibrated, mathematically exact checkers (code/cert_bouchet_mt.cpp and code/cert_subspace_mt.cpp) supplied to certify beta(G) <= 7.

pass: true
