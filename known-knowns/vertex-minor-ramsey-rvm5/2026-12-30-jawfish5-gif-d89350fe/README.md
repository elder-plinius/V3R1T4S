# Vertex-minor Ramsey numbers: a 30-vertex graph with beta = 7, so R_vm(8) >= 31 (full win, k = 8)

- Target: `vertex-minor-ramsey-rvm5` (`known-unknowns/graphs-games-automata/vertex-minor-ramsey-rvm5.md`)
- Submission id: `2026-12-30-jawfish5-gif-d89350fe`
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton)
- Status: **CONFIRMED_SOLUTION**. Three fresh isolated skeptics (reproduce, novelty, criterion) passed this full win; see `panel/`.

## What
> confirmed_scope: The 30-vertex bordered Paley graph P_29 + K_1 in object/p30.g6 (232 edges, matching object/witness.json) meets the full success criterion of vertex-minor-ramsey-rvm5 for k = 8 (N = 30, strictly above the N = 22 bound of arXiv:2604.13434v1 Corollary 6.3 and the N = 27 bound from arXiv:0804.2576v2 Table 6 plus K_2), with beta(G) >= 7 directly verified from object/witness.json and two calibrated, mathematically exact checkers (code/cert_bouchet_mt.cpp and code/cert_subspace_mt.cpp) supplied to certify beta(G) <= 7.

The graph is the bordered Paley graph `P_29 + K_1`: vertices 0..28 carry the Paley graph of order 29 (i adjacent to j iff (j - i) mod 29 is a nonzero quadratic residue mod 29), and vertex 29 is joined to all of them. graph6: `]hfNNdxnI{dxDxa{gnHDxcVdGnHGnGcVeHDxPGnLCa{yHDxyHDx|Ca{nPGnHyHDxfgcVf~~~~w`. It has 232 edges. `beta(G)` is the largest independence number of any graph locally equivalent to G, so `beta(G) <= 7` means that the edgeless graph `E_8` is not a vertex-minor of G, and `R_vm(8) >= 31`.

The lower bound `beta(G) >= 7` comes from the explicit witness in `object/witness.json`: 14 local complementations produce an independent set of size 7. The upper bound `beta(G) <= 7` comes from the two exhaustive checkers `code/cert_bouchet_mt.cpp` and `code/cert_subspace_mt.cpp`, which both report `has_Ek=0` at k = 8 and `has_Ek=1` at k = 7.

### Provenance of the graph
The graph itself is classical, and no new graph construction is claimed. What is claimed is the value `beta(P_29 + K_1) = 7` and the resulting bound. Sources for the graph:
- R. E. A. C. Paley, "On orthogonal matrices", Journal of Mathematics and Physics 12 (1933), 311-320, for the Paley (quadratic residue) graphs.
- A. R. Calderbank, E. M. Rains, P. W. Shor and N. J. A. Sloane, "Quantum error correction via codes over GF(4)", IEEE Transactions on Information Theory 44 (1998), 1369-1387, arXiv:quant-ph/9608006, for self-dual additive codes over GF(4) and their graphs, including bordered constructions.
- L. E. Danielsen and M. G. Parker, "On the classification of all self-dual additive codes over GF(4) of length up to 12", Journal of Combinatorial Theory Series A 113 (2006), and L. E. Danielsen, "On Self-Dual Quantum Codes, Graphs, and Boolean Functions", arXiv:quant-ph/0503236, which discuss the bordered quadratic residue (extended Paley) graph on 30 vertices as the [[30,0,12]] code.
- L. E. Danielsen and M. G. Parker, "Edge local complementation and equivalence of binary linear codes", arXiv:0804.2576v2, Designs, Codes and Cryptography / Discrete Applied Mathematics, for `deg(Q(G))`, which equals `beta(G)`.

### Prior bounds for k = 8
- The status source, J. H. Bae, arXiv:2604.13434v1, Corollary 6.3, gives N = 22 (re-fetched 2026-12-30, still v1).
- The novelty skeptic found that Danielsen & Parker, arXiv:0804.2576v2, Table 6, lists circulants up to n = 25. Read at face value and propagated by disjoint union, that table gives a bar of N = 29 for k = 8 (the printed n = 23 circulant with deg(Q) = 5, disjoint union with the complement of C_6). On the Table 6 circulants as spot-checked by the novelty skeptic with `code/cert_subspace_mt.cpp`, the verified bar is N = 25.
- N = 30 is strictly above 22, 25, 27 and 29. This package states only what was checked about those table entries and does not claim anything further about them.

### Deviation from the spec's verification_method
The spec's verification_method asks for Method 1 (Bouchet elimination over every k-set, trying every pivot neighbour) and Method 2 (BFS over the full labelled LC orbit of G), which must agree.
- Method 1 here, `code/cert_bouchet_mt.cpp`, eliminates the lowest-index non-isolated vertex and pivots on one neighbour, using the three-way Bouchet / Aigner-van der Holst recurrence. The criterion skeptic checked that this computes the same invariant exactly.
- Method 2 here, `code/cert_subspace_mt.cpp`, is an exhaustive search for a compatible subspace of dimension k over F_2, equivalently the maximum of nullity(A[S] + D) over subsets S and diagonals D. It replaces the full labelled LC-orbit BFS, which is infeasible at N = 30 (the labelled orbit already has 8,712 graphs at N = 10). The criterion skeptic accepted this substitute: the success criterion requires two independent exact methods, and the orbit BFS cannot be run for any k = 8 graph above the N = 22 bar. The substitute is exact by the Aigner-van der Holst characterisation of beta.
- Both checkers were calibrated against brute-force labelled LC-orbit BFS on the complement of C_6, Bae's six 10-vertex extremal graphs, and 30 random 7-vertex graphs (`verify-it-yourself/calibrate.py`).
- The reproduce skeptic also wrote its own checker, calibrated it against brute-force LC-orbit BFS, and confirmed `beta = 7` by an exhaustive run with no symmetry reduction.

## Check it yourself
From this folder, in a fresh shell (needs `sh`, coreutils, `python3` with only the standard library, and `g++`):
```sh
sh verify-it-yourself/run_checks.sh
```
Expected last line: `PASS`. Rough laptop time: about 7 to 8 minutes, mostly the two exhaustive k = 8 searches (about 5 minutes and about 2 minutes with 3 threads). The script checks `SHA256SUMS` and pinned hashes, checks the graph structure and the E_7 witness, compiles both checkers, runs the calibration, runs both checkers at k = 7 (expect `has_Ek=1`) and k = 8 (expect `has_Ek=0`), and requires six negative controls to be rejected, including mutated objects after `SHA256SUMS` is refreshed. Real output is in `verify-it-yourself/RECEIPTS.md`.

## Compared to
| source | cell | largest N with beta <= 7 | URL |
|---|---|---|---|
| Bae, arXiv:2604.13434v1, Corollary 6.3 (status source) | k = 8 | 22 | https://arxiv.org/abs/2604.13434 |
| Danielsen & Parker, arXiv:0804.2576v2, Table 6, face-value propagation (novelty skeptic) | k = 8 | 29 | https://arxiv.org/abs/0804.2576 |
| Danielsen & Parker, arXiv:0804.2576v2, Table 6, circulants as spot-checked (novelty skeptic) | k = 8 | 25 | https://arxiv.org/abs/0804.2576 |
| this package | k = 8 | 30 | object/p30.g6 |

The status page was fetched once on 2026-12-30T17:42:41Z (HTTP 200). Fetch details and the page sha256 are in `the-record-we-beat/record.md`. The page itself is not included.

## Not claimed
- No new graph construction: `P_29 + K_1` is a classical graph (see above).
- No claim about k = 5, 6, 7 or 9. The disjoint union of this graph with K_2 would give N = 32 with beta <= 8 for k = 9, but that is a trivial propagation and is not claimed.
- No upper bound on `R_vm(8)`, and no claim that 30 is optimal.
- The unbordered Paley graph P_29 (29 vertices, also beta = 7 in the run) is not the object of this package.
- Nothing beyond the spot checks recorded by the novelty skeptic is claimed about the entries of Danielsen & Parker, Table 6.

## Credits
- R. E. A. C. Paley (1933), for the Paley graphs.
- A. R. Calderbank, E. M. Rains, P. W. Shor and N. J. A. Sloane (1998), for graph states and self-dual additive codes over GF(4).
- L. E. Danielsen and M. G. Parker, for the interlace-polynomial formulation `deg(Q(G)) = beta(G)` and the circulant tables.
- M. Aigner and H. van der Holst, "Interlace polynomials", Linear Algebra and its Applications 377 (2004), for the recurrence and the nullity characterisation used by the checkers.
- A. Bouchet, for the theory of isotropic systems and vertex-minors.
- J. H. Bae, arXiv:2604.13434, for the vertex-minor Ramsey numbers and the explicit lower bounds.
- B. Ascoli, B. Frederickson, S. Frederickson, A. McFarland and L. Post, arXiv:2602.09049, for introducing `R_vm(k)`.
- Protocol: V3R1T4S, https://github.com/elder-plinius/V3R1T4S.
- Author: jawfish5-gif, with AI assistance from Grok Bot (Newton).
