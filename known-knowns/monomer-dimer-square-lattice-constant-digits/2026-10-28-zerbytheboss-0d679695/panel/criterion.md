# Criterion Skeptic Report — `monomer-dimer-square-lattice-constant-digits`

context: fresh-criterion-audit-pr818-2026-12-30
target_id: monomer-dimer-square-lattice-constant-digits
review_utc: 2026-12-30T01:05:00Z

## Success Criterion Clause-by-Clause Audit

### 1. Verbatim Criterion:
> "Success means a decimal value of h2 (natural log, per site) with at least 20 decimals such that (a) two independent methods agree on all claimed decimals (for example CTM or VUMPS on the monomer-dimer transfer operator, and exact strip transfer matrices of width up to about 24 with extrapolation), (b) the value lies inside Kong's bracket [0.662798972831, 0.662798972845] and agrees with 0.662798972834 to its 12 decimals up to final-digit rounding, (c) the digits are stable over at least three truncation increases, and (d) an arXiv/Google Scholar/OEIS search, re-run immediately before claiming, finds no published value with as many decimals. Direction: more digits."

### 2. Clause Analysis:
- **Threshold $D \ge 20$ (PREREG bar $D \ge 24$):**
  - Frozen `object/h2_monomer_dimer_certified_digits.txt` is claimed strictly to $D = 28$ fractional digits (`0.6627989728337459151551962343`), where it agrees identically with both converged independent methods (`0.66279897283374591515519623439772556...`). Decimal place 29 (`8` vs converged `9`) is explicitly excluded from the claim on the frozen object.
  - Clause satisfied: $28 \ge 24 \ge 20$.

- **Clause (a) — Two independent methods:**
  - Method 1: Gauge-Invariant Symmetric CTMRG on the rank-4 monomer-dimer vertex tensor in 332-bit MPFR arithmetic (`chi = 8, 12, 16, 20, 24, 28, 32, 36`).
  - Method 2: Reflection-Symmetric VUMPS (uniform boundary-MPS on the infinite row-to-row MPO, no corner matrices) in 192-bit MPFR arithmetic (`D = 12, 16, 20, 24, 28, 32`).
  - Both methods independently agree on 33+ fractional digits across their last three truncation increases, confirming all 28 claimed digits of `object/h2_monomer_dimer_certified_digits.txt`.
  - Clause satisfied.

- **Clause (b) — Kong's bracket and 12-decimal agreement:**
  - $h_2 = 0.6627989728337459151551962343$ lies strictly inside $[0.662798972831, 0.662798972845]$ and rounds to `0.662798972834` at 12 decimal places.
  - Clause satisfied.

- **Clause (c) — Stable over $\ge 3$ truncation increases:**
  - Method 1 CTMRG is stable across $\chi = 20 \to 24 \to 28 \to 32 \to 36$ (4 increases) to 33+ fractional digits.
  - Method 2 VUMPS is stable across $D = 20 \to 24 \to 28 \to 32$ (3 increases) to 33+ fractional digits.
  - Clause satisfied.

- **Clause (d) — Literature/OEIS search:**
  - No published value or OEIS sequence reaches 28 fractional digits of $h_2$ (Kong 2006 gives 11-12 decimals; Friedland & Peled 2005 certify 8 decimals; Butera-Federbush-Pernici 2013 give 9-10 decimals).
  - Clause satisfied.

### 3. Partial Win `p1` Audit (DROPPED):
- Partial win `p1` requires a rigorous enclosure certifying at least 12 decimal places.
- Independently applying the periodic transfer matrix to the complete ordered orbit vectors for $W=15$ (odd, 2192 orbits) and $W=16$ (even, 4116 orbits) with exact outward rounding yields $[0.6627989727893191, 0.6627989728449089]$ (width $5.56 \times 10^{-11}$, sharing 9 decimal places).
- Because $9 < 12$, partial win `p1` is **not satisfied and is explicitly not claimed**.

pass: true
