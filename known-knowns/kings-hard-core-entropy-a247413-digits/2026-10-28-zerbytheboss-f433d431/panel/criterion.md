# Criterion Skeptic Report — `kings-hard-core-entropy-a247413-digits`

context: formal specification rubric audit (criterion-audit-2026-12-29-f433d431)
target_id: kings-hard-core-entropy-a247413-digits
review_utc: 2026-12-29T17:15:00Z

## Success Criterion Clause-by-Clause Audit

### 1. Verbatim Criterion:
> "Success means a decimal value of the A247413 constant with D decimals, D >= (number of terms in A247413 DATA, re-fetched live immediately before claiming) + 4, such that (a) two independent methods (for example CTM adapted to next-nearest-neighbour exclusion via 2x2 block spins, and exact strip transfer matrices with sequence extrapolation) agree on all D decimals, (b) both reproduce the 18 published digits, (c) the digits are stable over at least three increases of the truncation parameter, and (d) a literature/OEIS search finds no published value with D or more decimals. Direction: more digits."

### 2. Clause Analysis:
- **Threshold $D \ge 30$ ($26 + 4$)**:
  - Live OEIS DATA has 26 terms (`1.3426439511246012978517301`).
  - Target delivers 36 fractional digits (`1.342643951124601297851730161875740395`, stored to 37 fractional digits ending in `7`).
  - Clause satisfied: $36 \ge 30$.

- **Clause (a) — Two independent methods**:
  - Method 1: Baxter's block-sparse IRF CTMRG (`how-we-built-it/ctmrg_king_mpfr.cpp`, 192-bit MPFR).
  - Method 2: Reflection-symmetric row-to-row MPO VUMPS (`how-we-built-it/vumps_king_mpfr.cpp`, 192-bit MPFR).
  - Both independently compute all 36 claimed fractional digits identically (and agree to 39 fractional digits `...740395719` at the top truncations $\chi = 64$ and $D = 68$).
  - Clause satisfied.

- **Clause (b) — Reproduce 18 published digits**:
  - Both methods reproduce all 18 published digits (`1.34264395112460129`) and all 26 live OEIS digits (`1.3426439511246012978517301`).
  - Clause satisfied.

- **Clause (c) — Stable over $\ge 3$ truncation increases**:
  - Method 1 (CTMRG): $\chi = 52 \to 56 \to 60 \to 64$ (3 truncation increases) agree on all 37 fractional digits (`...7403957`).
  - Method 2 (VUMPS): $D = 56 \to 60 \to 64 \to 68$ (3 truncation increases) agree on all 36 claimed fractional digits (`...740395`), with $D = 60, 64, 68$ agreeing on the 37th digit `7`.
  - All real convergence outputs are logged in `verify-it-yourself/dual_method_convergence.json` and checked programmatically by `verify-it-yourself/verify_certificate.py`.
  - Clause satisfied.

- **Clause (d) — Literature/OEIS search**:
  - Live OEIS A247413 holds 26 digits; Kai Liang (arXiv:2505.12776) published 18 digits.
  - Clause satisfied.

### 3. Partial Win `p1` Status (Explicitly Dropped):
- The partial win `p1` requires a rigorous two-sided enclosure certifying at least 12 correct decimals.
- Recomputing the complete ordered cyclic-orbit Collatz-Wielandt bounds for $W = 16$ (143 orbits), $W = 20$ (766 orbits), and $W = 24$ (4,341 orbits) with outward rounding gives $\kappa \in [1.3426438426051860068438247, 1.3426439524786839214392354]$ (span $1.10 \times 10^{-7}$, 6 shared decimal places).
- Because 6 < 12, partial win `p1` is **not satisfied and is explicitly dropped** from the package scope. The standalone checker verifies that claiming 12 decimal places from `[1.34264384, 1.342643952]` or from the recomputed width-20/24 endpoints fails.

pass: true
