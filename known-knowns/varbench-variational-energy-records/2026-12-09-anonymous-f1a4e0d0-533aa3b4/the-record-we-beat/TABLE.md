# The record we compared against

- URL: https://raw.githubusercontent.com/varbench/varbench/main/Heisenberg/triangular_144_O.md
- fetched: 2026-12-09T07:07:02Z (run scout), HTTP 200; NOVELTY skeptics 2026-12-09T07:58:20Z and 08:19:30Z, HTTP 200;
  re-fetched before claiming 2026-12-09T08:36:51Z, HTTP 200
- sha256 of the page: 231ddfa238fcd7009902a96b1d14f0505c02576cf1372e9c1ab0ebe4f109b126 (all fetches identical)
- latest VarBench commit at fetch time: 390a21eab7eb (2024-10-22T08:50:50Z)
- extracted rows (Energy | Sigma | Variance | DOF | Einf | Method):

| -294.896 | 0.060 | 37.824 | 144 | 0 | 2D Gated RNN (arXiv:2207.14314) |
| -296.677327164 |  | 37.53968 | 144 | 0 | DMRG (bond dimension 3000), ITensor C++ code in varbench/methods |
| -294.6224149903317 |  | 56.34376540512312 | 144 | 0 | DMRG (bond dimension 1024) |
| -278.5075 | 0.0094 | 89.67089 | 144 | 0 | RBM (alpha = 1) |
| -274.157 | 0.011 | 127.347 | 144 | 0 | Jastrow baseline |

- Literature (not a table row): arXiv:2505.20406v3 Fig. 14(a), RNN with the 120-degree transformation (U_tri, L = 6n
  series), open L = 12: E/N = -0.51748122 (spin-1/2) = -298.0692 Pauli, decoded from the vector SVG
  https://arxiv.org/html/2505.20406v3/energies_open_ab.svg (fetched 2026-12-09T07:59:59Z and again by the second NOVELTY
  skeptic, HTTP 200); sigma about 0.054 (estimated; see panel/novelty.md).
