# Reproduce Skeptic Report — `hard-core-entropy-square-honeycomb-digits`

context: fresh isolated verification shell (reproduce-audit-2026-12-29-1da33b1d)
target_id: hard-core-entropy-square-honeycomb-digits
review_utc: 2026-12-29T18:15:00Z

## Verification Audit

1. **Independent Execution of Standalone Checker**:
   - Command: `sh verify-it-yourself/run_checks.sh`
   - Exit code: `0`, final line: `PASS`
   - Verified OEIS A006506 for $n = 1..12$ through $a(12) = 162481813349792588536582997$ and the exact Kramers-Wannier algebraic benchmark $\kappa_{\text{KW}} = 1.50292840712146769...$.
   - Verified `object/a085850_certified_digits.txt` (SHA-256 `1da33b1d8917cde3d420c86b88927dd32e87ea37458e4a7bf81c0ec3914c4a38`, byte-identical) holds exactly **64 fractional digits** (**65 total significant digits**), starts with the 40 published OEIS A085850 fractional digits, confirms Baxter's flagged fractional digits 41–43 = `810` (`p3`), and matches all 64 fractional digits against the real multi-method convergence outputs (not merely 50).

2. **Full-Vector Transfer Operator Recomputation (Outward Rounding)**:
   - Independently enumerated all dihedral $D_W$ orbits of $C_W$ for $W = 16$ (99 orbits), $W = 18$ (209 orbits), and $W = 20$ (455 orbits).
   - Cross-checked all 25 sample components and eigenvalues in `object/cert_vec_W{16,18,20}.json` against the complete ordered vectors in `verify-it-yourself/full_vec_W{16,18,20}.json`.
   - Applied the periodic hard-square transfer operator $T_W$ directly from definition using exact integer arithmetic with outward-rounded Collatz-Wielandt bounds:
     - $W = 16$: $\lambda_0(16) \in [678.5256693463314967782756777455376209394803130306, 678.5256693463314967782756777455376209394803130307]$ (gap $\le 4 \times 10^{-49}$)
     - $W = 18$: $\lambda_0(18) \in [1532.8928359745780825782182464540074889464802903926, 1532.8928359745780825782182464540074889464802903927]$ (gap $\le 2 \times 10^{-48}$)
     - $W = 20$: $\lambda_0(20) \in [3463.0398702724103872243989192528108166462281042788, 3463.0398702724103872243989192528108166462281042789]$ (gap $\le 4 \times 10^{-48}$)
   - Exact outward-rounded Calkin-Wilf enclosures:
     - $W = 20/16$: $[1.5030478350206217571994246, 1.5030480849057569125593737]$ (span $2.50 \times 10^{-7}$)
     - $W = 20/18$: $[1.5030479948344469221566007, 1.5030480849057569125593737]$ (span $9.01 \times 10^{-8}$)
   - Confirmed NOT meeting `p1`.

3. **Method 1 Audit — Baxter Unrotated IRF CTMRG (`how-we-built-it/ctmrg_hsq_mpfr.cpp`)**:
   - $\chi =  96$: `1.503048082475332264322066329475553689385781038610305062028101735931948112`
   - $\chi = 100$: `1.503048082475332264322066329475553689385781038610305062028101735933492623`
   - $\chi = 104$: `1.503048082475332264322066329475553689385781038610305062028101735933787310`
   - $\chi = 108$: `1.503048082475332264322066329475553689385781038610305062028101735933842435`
   - $\chi = 112$: `1.503048082475332264322066329475553689385781038610305062028101735933849018`

4. **Method 2 Audit — Reflection-Symmetric 45-Degree Decimated MPO VUMPS (`how-we-built-it/vumps_hsq_mpfr.cpp`)**:
   - $D = 120$: `1.503048082475332264322066329475553689385781038610305062028101735926777819`
   - $D = 124$: `1.503048082475332264322066329475553689385781038610305062028101735932432793`
   - $D = 128$: `1.503048082475332264322066329475553689385781038610305062028101735933387325`
   - $D = 132$: `1.503048082475332264322066329475553689385781038610305062028101735933706126`

5. **Method 3 Corroboration — 45-Degree Rotated Sublattice CTMRG (`how-we-built-it/ctmrg_hsq_rot45_mpfr.cpp`)**:
   - $\chi_{\text{rot}} = 92..104$: all 4 consecutive truncations agree identically on all 64 fractional digits (`...28101735933818...` at $\chi_{\text{rot}} = 104$).

6. **Negative Regression Tests**:
   - Deleting one component from the 99-orbit `W=16` vector fails immediately.
   - Presenting `[1.503047835, 1.503048085]` or the recomputed width-20/16 enclosure as a 20-place enclosure fails immediately.
   - Mutating fractional digit 64 of `object/a085850_certified_digits.txt` fails immediately.

pass: true
