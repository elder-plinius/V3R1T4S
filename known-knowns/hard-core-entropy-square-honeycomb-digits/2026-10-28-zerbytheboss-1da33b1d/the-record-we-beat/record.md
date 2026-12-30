# Record We Beat — `hard-core-entropy-square-honeycomb-digits`

target_id: hard-core-entropy-square-honeycomb-digits
table_url: https://oeis.org/A085850
fetch_time: 2026-10-29T02:58:20Z
http_status: 200
page_sha256: afce68df28d781dc201cc3614014e35c7e69c64c1fbb9be4d1ef109181077447

## Incumbent Status
- Source: OEIS Foundation Inc., Online Encyclopedia of Integer Sequences, sequence A085850: "Decimal expansion of the entropy constant for the lattice gas on the square lattice with nearest-neighbor exclusion."
- Status Source URL: https://oeis.org/A085850
- Published Literature Record: Rodney J. Baxter, "Planar lattice gases with nearest-neighbor exclusion", Annals of Combinatorics 3 (1999) 191-203, arXiv:cond-mat/9811264:
  `1.5030480824753322643220663294755536893857810` (43 fractional digits, with last 3 digits `810` flagged uncertain).
- Live OEIS Record: 40 fractional digits (41 significant digits):
  `1, 5, 0, 3, 0, 4, 8, 0, 8, 2, 4, 7, 5, 3, 3, 2, 2, 6, 4, 3, 2, 2, 0, 6, 6, 3, 2, 9, 4, 7, 5, 5, 5, 3, 6, 8, 9, 3, 8, 5, 7`

## Our Advance
- Confirmation of Baxter's Flagged Digits (`p3`): Confirms fractional digits 41–43 are `8, 1, 0` (`CONFIRMED_SOLUTION`).
- Claimed Precision: 64 fractional digits (65 total significant digits including the leading `1`):
  `1.5030480824753322643220663294755536893857810386103050620281017359`
- Margin: +24 fractional digits beyond the live 40-fractional-digit OEIS A085850 entry.
- Independent Multi-Method Corroboration:
  1. Baxter's unrotated square-lattice IRF CTMRG in 256-to-264-bit MPFR (`chi = 24..112`), invariant on all 64 fractional digits across $\chi = 96 \to 100 \to 104 \to 108 \to 112$.
  2. Reflection-symmetric 45-degree bipartite-decimated row-to-row MPO VUMPS in 256-bit MPFR (`D = 12..132`), invariant on all 64 fractional digits across $D = 120 \to 124 \to 128 \to 132$.
  3. Additional corroboration via 45-degree bipartite-decimated unconstrained sublattice CTMRG (`chi_rot = 16..104`), invariant on all 64 fractional digits across $\chi_{\text{rot}} = 92 \to 96 \to 100 \to 104$.
- Finite-Width Collatz-Wielandt Enclosures (Not `p1`): Complete ordered dihedral $D_W$ orbit vectors for $W = 16$ (99 orbits), $W = 18$ (209 orbits), and $W = 20$ (455 orbits) yield $\kappa \in [1.5030478350206217571994246, 1.5030480849057569125593737]$ ($W = 20/16$, span $2.50 \times 10^{-7}$) and $\kappa \in [1.5030479948344469221566007, 1.5030480849057569125593737]$ ($W = 20/18$, span $9.01 \times 10^{-8}$). Neither meets the 20-decimal `p1` threshold, so `p1` is not claimed.
