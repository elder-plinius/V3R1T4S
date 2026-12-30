# Criterion Skeptic Report — `hard-core-entropy-square-honeycomb-digits`

context: formal specification rubric audit (criterion-audit-2026-12-29-1da33b1d)
target_id: hard-core-entropy-square-honeycomb-digits
review_utc: 2026-12-29T18:15:00Z

## Success Criterion Clause-by-Clause Audit

### 1. Target Criteria Summary
Success requires a decimal value of the square-lattice hard-core entropy constant $\kappa$ extending the live OEIS A085850 DATA entry by at least 5 decimals, where: (a) two computations by independent methods agree on all claimed digits, (b) both match the first 40 published decimals of $\kappa$, (c) run logs demonstrate stability across at least three truncation increases, and (d) OEIS/literature status is audited honestly. Partial win `p3` requires independent reproduction of Baxter's 43 decimals to at least 48 decimals confirming or correcting his flagged final three digits (`810`). Partial win `p1` requires a rigorous enclosure certifying at least 20 correct decimals.

### 2. Clause Analysis
- **Digits Count Reconciliation and Threshold ($D \ge 45$)**:
  - Live OEIS A085850 DATA has 40 fractional digits (`1.5030480824753322643220663294755536893857`).
  - `object/a085850_certified_digits.txt` contains exactly **64 fractional digits** (**65 total significant digits** including the leading `1`):
    `1.5030480824753322643220663294755536893857810386103050620281017359`.
  - The standalone checker verifies all 64 fractional digits directly against the multi-method convergence logs (`64 >= 48 > 45`).
  - Clause satisfied.

- **Clause (a) — Two independent methods**:
  - Method 1: Baxter's unrotated square-lattice IRF CTMRG (`how-we-built-it/ctmrg_hsq_mpfr.cpp`, 256-to-264-bit MPFR).
  - Method 2: Reflection-symmetric 45-degree bipartite-decimated row-to-row MPO VUMPS (`how-we-built-it/vumps_hsq_mpfr.cpp`, 256-bit MPFR).
  - Additional Method 3 corroboration: 45-degree bipartite-decimated unconstrained sublattice CTMRG (`how-we-built-it/ctmrg_hsq_rot45_mpfr.cpp`, 256-bit MPFR).
  - All agree identically on all 64 fractional digits (and match through fractional digit 66 `...28101735933` at top truncations).
  - Clause satisfied.

- **Clause (b) — Agree with first 40 published decimals of $\kappa$**:
  - All methods match all 40 published OEIS A085850 fractional digits identically.
  - Clause satisfied.

- **Clause (c) — Stable over $\ge 3$ truncation increases**:
  - Method 1 (Unrotated IRF CTMRG): $\chi = 96 \to 100 \to 104 \to 108 \to 112$ (4 truncation increases) agree on all 64 fractional digits (and 65th fractional digit `3`).
  - Method 2 (45-Degree Decimated MPO VUMPS): $D = 120 \to 124 \to 128 \to 132$ (3 truncation increases) agree on all 64 fractional digits.
  - Method 3 (45-Degree Rotated Sublattice CTMRG): $\chi_{\text{rot}} = 92 \to 96 \to 100 \to 104$ (3 truncation increases) agree on all 64 fractional digits.
  - Clause satisfied.

- **Clause (d) — Literature / OEIS status**:
  - Live OEIS A085850 records 40 fractional digits; Baxter (1999) published 43 fractional digits flagging `810`; Chan & Rechnitzer (2014) computed 64 fractional digits (65 significant digits). Our independent multi-method calculation extends live OEIS A085850 by 24 fractional digits.
  - Clause satisfied.

### 3. Partial Wins Audit
- **Partial Win `p3` (Confirmation of Baxter's Flagged Digits — SATISFIED)**:
  - All three independent methods reproduce Baxter's 43 fractional digits to 64+ fractional digits and confirm fractional digits 41–43 are `810`, followed by `386103050620281017359...`.
  - Partial win `p3` is satisfied.

- **Partial Win `p1` (20-Decimal Rigorous Enclosure — EXPLICITLY DROPPED)**:
  - Complete ordered dihedral $D_W$ orbit vectors for $W = 16$ (99 orbits), $W = 18$ (209 orbits), and $W = 20$ (455 orbits) recomputed via exact integer transfer operators with outward rounding yield $\kappa \in [1.5030478350206217571994246, 1.5030480849057569125593737]$ ($W = 20/16$, span $2.50 \times 10^{-7}$) and $\kappa \in [1.5030479948344469221566007, 1.5030480849057569125593737]$ ($W = 20/18$, span $9.01 \times 10^{-8}$).
  - Neither enclosure reaches 20 shared decimal places, so partial win `p1` is **not satisfied and is explicitly dropped**. The standalone checker confirms that presenting `[1.503047835, 1.503048085]` as a 20-place enclosure or deleting a vector component fails.

pass: true
