# Record We Beat — `kings-hard-core-entropy-a247413-digits`

target_id: kings-hard-core-entropy-a247413-digits
table_url: https://oeis.org/A247413
fetch_time: 2026-10-28T22:26:00Z
http_status: 200
page_sha256: c1abba56516d1f3abdc2bddffcda5a2a7a1d7bf49942a953aed124ad861bcdf5

## Incumbent Status
- Source: OEIS Foundation Inc., Online Encyclopedia of Integer Sequences, sequence A247413: "Decimal expansion of the entropy constant for the lattice gas on the square lattice with nearest and diagonal neighbor exclusion."
- Status Source URL: https://oeis.org/A247413
- Published Record in Literature: 18 digits (Kai Liang, "Independent Set Enumeration in King Graphs by Tensor Network Contractions", arXiv:2505.12776v2 [cond-mat.stat-mech], published 2025-06-23, added to OEIS 2025-10-24):
  `1.34264395112460129`
- Live OEIS Record: 26 digits (extended by Anzal Abidi on October 18, 2026):
  `1, 3, 4, 2, 6, 4, 3, 9, 5, 1, 1, 2, 4, 6, 0, 1, 2, 9, 7, 8, 5, 1, 7, 3, 0, 1`
  (`1.3426439511246012978517301`)

## Our Advance
- Target Criteria Requirement: $D \ge 26 + 4 = 30$ decimal digits.
- Claimed Numerical Precision: 36 fractional digits (`1.342643951124601297851730161875740395`, stored to 37 fractional digits `1.3426439511246012978517301618757403957` in `object/a247413_certified_digits.txt`).
- Independent Dual-Method Corroboration:
  1. Baxter's block-sparse IRF Corner Transfer Matrix Renormalization Group (CTMRG) in 192-bit MPFR (`chi = 16..64`), stable across 36+ fractional digits over $\chi = 52 \to 56 \to 60 \to 64$.
  2. Reflection-symmetric row-to-row MPO VUMPS in 192-bit MPFR (`D = 16..68`), stable across 36 fractional digits over $D = 56 \to 60 \to 64 \to 68$ (and confirming the 37th fractional digit `7` at $D = 60, 64, 68$).
- Finite-Width Collatz-Wielandt Enclosure (Not `p1`): Complete ordered cyclic-orbit vectors for $W = 16$ (143 orbits), $W = 20$ (766 orbits), and $W = 24$ (4,341 orbits) establish $\kappa \in [1.3426438426051860068438247, 1.3426439524786839214392354]$ (span $1.10 \times 10^{-7}$, 6 shared decimal places). This does not reach the 12-decimal `p1` threshold, so `p1` is not claimed.
