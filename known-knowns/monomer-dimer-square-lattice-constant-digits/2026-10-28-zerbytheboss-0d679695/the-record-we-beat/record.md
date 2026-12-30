# Record We Beat — `monomer-dimer-square-lattice-constant-digits`

target_id: monomer-dimer-square-lattice-constant-digits
table_url: https://arxiv.org/abs/cond-mat/0610690
fetch_time: 2026-10-28T22:30:00Z
http_status: 200
page_sha256: 659761126d73677acc5e3438fb259d51c64588da12c172f9f00f202acaf04b7c

## Incumbent Status
- Source: Yong Kong, "Monomer-dimer model in two-dimensional rectangular lattices with fixed dimer density", Phys. Rev. E 74, 061102 (2006), arXiv:cond-mat/0610690.
- Status Source URL: https://arxiv.org/abs/cond-mat/0610690
- Incumbent Published Record:
  - Estimated value: $h_2 = 0.662798972834$ (12 decimals)
  - Estimated bracket: $0.662798972831 < h_2 < 0.662798972845$ ("11 correct digits")
  - Rigorous bounds (Friedland & Peled, Adv. Appl. Math. 2005, arXiv:math/0402009): 8 certified decimals ($0.66279897$).
  - Series expansion (Butera, Federbush, Pernici, 2013, arXiv:1305.7028): $0.662798972(1)$.
  - OEIS status: No entry for the decimal digits of $h_2$.

## Our Advance
- Target Criteria Requirement: $D \ge 20$ decimals (PREREG target $D \ge 24$).
- Claimed Fractional Digits on Frozen Object (`object/h2_monomer_dimer_certified_digits.txt`): $D = 28$ fractional digits:
  $$h_2 = 0.6627989728337459151551962343$$
  $$\kappa = e^{h_2} = 1.9402153514832679617073980181$$
- Dual-Method Converged Verification: Both independent methods converge to 33+ matching fractional digits (`h2 = 0.66279897283374591515519623439772556...`) across at least three consecutive truncation increases:
  1. Gauge-Invariant Symmetric CTMRG on the 4-state vertex tensor ($\chi \in \{20, 24, 28, 32, 36\}$).
  2. Reflection-Symmetric VUMPS / Uniform Boundary-MPS on the infinite row-to-row MPO ($D \in \{16, 20, 24, 28, 32\}$).
- Separate Rigorous Finite-Width Enclosure (NOT `p1`): Width-15 odd (`2192` cyclic orbits) and width-16 even (`4116` cyclic orbits) periodic transfer matrices enclose $h_2$ within $[0.6627989727893191, 0.6627989728449089]$ (width $5.56 \times 10^{-11}$, sharing 9 decimal places). Because 9 shared decimal places is below the 12-decimal `p1` threshold, `p1` is not claimed.
