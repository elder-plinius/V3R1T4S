# Pre-Registration: vertex-minor-ramsey-rvm5

- **Date frozen:** 2026-12-30 (America/Denver)
- **Target:** `known-unknowns/graphs-games-automata/vertex-minor-ramsey-rvm5.md`
- **Operator:** jawfish5-gif, with AI assistance from Grok Bot (Newton)

## 1. Novelty Baseline (Checked 2026-12-30 Before Search)

1. **V3R1T4S PRs:** 0 existing PRs matching `vertex-minor` or `rvm5` in `elder-plinius/V3R1T4S`.
2. **arXiv:2604.13434 (Ji Ho Bae, v1, 15 Apr 2026):** Proves `R_vm(4) = 11` and gives Corollary 6.3 explicit lower bounds: `N = 12 (k=5)`, `16 (k=6)`, `20 (k=7)`, `22 (k=8)`, `26 (k=9)`.
3. **2026 proofs of `R_vm(5) = 15`:** Independently proved by Zixuan He (Zenodo 24807952), Zi-Ning Ye (Zenodo 25206379 / aiXiv:2612.04942, 15 Dec 2026), and Ronak Patel (`github.com/ronak14p/vertex-minor-ramsey-five`, citing Danielsen & Parker 2010 and Project Diderot Nov 2026). Thus `k = 5` (`N = 14`, tight) and `p1` (connected 12-vertex graph with `beta = 4`) are superseded.
4. **Danielsen & Parker (2005, arXiv:cs/0504102; 2009/2010, arXiv:0804.2576v2, DAM 158:636–648):** Identifies `beta(G) = deg(Q(G)) = log_2(PAR_IHN(G))` and publishes explicit circulant graphs in Table 6 up to `n = 25`:
   - `k = 5 (beta <= 4)`: `n = 14` (`00001011101000`, verified `beta = 4`).
   - `k = 6 (beta <= 5)`: `n = 18` (`001001111111110010`, verified `beta = 5`).
   - `k = 7 (beta <= 6)`: `n = 23` (`00000111110110111110000`, Table 6 printed `deg(Q) = 5`, but our explicit LC witness proves `beta = 6`). Table 6 also printed `deg(Q) = 6` for `n = 24` (`001001110100100101110010`) and `n = 25` (`0000011111001100111110000`), but our explicit LC witnesses prove both have `beta >= 7`.

## 2. Success Criterion (Frozen)

A qualifying win is an explicit, connected simple graph `G` (recorded in graph6 and edge-list format) on `N` vertices with exact `beta(G) <= k - 1` strictly beating **all** known published bounds (both Bae 2026 and Danielsen & Parker 2009/2010):
- **`k = 6` (`beta <= 5`):** `N >= 19` (proving `R_vm(6) >= 20`, beating Bae's 16 and Danielsen & Parker's 18).
- **`k = 7` (`beta <= 6`):** `N >= 24` (proving `R_vm(7) >= 25`, beating Bae's 20 and Danielsen & Parker's verified 23; `N >= 26` also beats their unverified Table 6 entry 25).
- **`k = 8` (`beta <= 7`):** `N >= 26` connected (or `>= 28` to beat disjoint unions of `C_25` and `K_2`).
- **`k = 9` (`beta <= 8`):** `N >= 30` connected (or `>= 32` to beat disjoint unions).

Trivial disjoint unions of previously published graphs are **not** counted as a claimable win.

## 3. Verification & Calibration Plan

1. **Calibration (before search):** Cross-check three independent exact methods:
   - **Method 1 (Direct Bouchet elimination):** Recursively eliminate vertices via deletion `G - v`, local complementation + deletion `G*v - v`, and pivot + deletion `G x vw - v` (for an edge `vw`), matching the definition of `deg(Q(G))`.
   - **Method 2 (Compatible-subspace / shifted-principal-nullity branching):** Compute `max_{U compatible} dim(U)` over `F_2^n`.
   - **Method 3 (Full labeled LC orbit BFS):** Exhaustive BFS over all labeled graphs reachable by local complementation, taking `max alpha(H)`.
   All three must agree on `overline{C_6}` (`beta = 2`, labeled orbit size 132), Bae's 10-vertex extremal graph (`beta = 3`, labeled orbit size 8,712), and 30 random 7-vertex graphs.
2. **Certification of any winning graph `G`:** Must be independently certified as `beta(G) <= k - 1` by BOTH Method 1 (Direct Bouchet elimination) and Method 2 (Compatible-subspace branching) in separate programs, with zero budget limits or approximations.
3. **Resource & safety limits:** Hard stop 8:55 AM MT (2026-12-30), `nice -n 10`, at most 4 CPU cores, 1-minute load < 5, RAM < 12 GB.
