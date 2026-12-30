# Reproduce Skeptic Report — `monomer-dimer-square-lattice-constant-digits`

context: fresh-reproduce-audit-pr818-2026-12-30
target_id: monomer-dimer-square-lattice-constant-digits
review_utc: 2026-12-30T01:05:00Z

## Verification Audit

1. **Independent Execution of Standalone Checker**:
   - Command: `sh verify-it-yourself/run_checks.sh` (pure Python 3 standard library, ~2.5s runtime).
   - Verified all 14 terms of OEIS A028420 for $n = 1..14$ match the published counts from scratch.
   - Verified complete ordered cyclic orbit vectors in `verify-it-yourself/full_vec_W{12,13,14,15,16}.json` (`352, 632, 1182, 2192, 4116` orbits) by independently applying the periodic monomer-dimer transfer matrix from exact vertex definition in exact integer arithmetic with outward rounding, and cross-checking all `vector_sample` and eigenvalue entries in `object/certificate_vectors.json`.
   - Recomputed outward-rounded width-15/16 enclosure:
     $$0.66279897278931919786\dots \le h_2 \le 0.66279897284490895360\dots$$
     (width $5.56 \times 10^{-11}$, sharing 9 decimal places; explicitly below the 12-decimal `p1` threshold).
   - Verified built-in and on-disk regression checks: deleting any orbit vector component fails; presenting the 9-place enclosure as a 12-place `p1` enclosure fails; disagreement or mutation at decimal place 29 against dual-method convergence outputs is detected and fails.

2. **Method 1 Audit (Gauge-Invariant Symmetric CTMRG)**:
   - Converged fixed-point runs in 332-bit MPFR arithmetic (`tolerance = 1e-75`, stored in `verify-it-yourself/dual_method_convergence.json`):
     - $\chi = 16$: `h2 = 0.662798972833745915155196234397310340516387843`
     - $\chi = 20$: `h2 = 0.662798972833745915155196234397725148728539713`
     - $\chi = 24$: `h2 = 0.662798972833745915155196234397725566058251853`
     - $\chi = 28$: `h2 = 0.662798972833745915155196234397725566093069688`
     - $\chi = 32$: `h2 = 0.662798972833745915155196234397725566093292507`
     - $\chi = 36$: `h2 = 0.662798972833745915155196234397725566093293128`

3. **Method 2 Audit (Reflection-Symmetric VUMPS / Uniform Boundary-MPS)**:
   - Independent row-to-row MPO fixed-point runs in 192-bit MPFR arithmetic (no corner matrices, gradient norm $\le 10^{-23}$):
     - $D = 12$: `h2 = 0.662798972833745915155196233912265072221618459`
     - $D = 16$: `h2 = 0.662798972833745915155196234397310340516385883`
     - $D = 20$: `h2 = 0.662798972833745915155196234397725148728197411`
     - $D = 24$: `h2 = 0.662798972833745915155196234397725566058251851`
     - $D = 28$: `h2 = 0.662798972833745915155196234397725566093069688`
     - $D = 32$: `h2 = 0.662798972833745915155196234397725566093292507`
   - Both independent methods agree on 33+ fractional digits across three consecutive truncation increases (`chi = 24..36`, `D = 20..32`).
   - Reconciled frozen `object/h2_monomer_dimer_certified_digits.txt`: matches both converged methods on fractional digits 1..28 (`0.6627989728337459151551962343`) and diverges at decimal place 29 (`8` vs converged `9`), so the claim on the frozen object is narrowed to 28 fractional digits.

4. **Verdict**:
   - All numerical claims (28 fractional digits on the frozen object; 33+ fractional digits across converged dual methods) and the separate 9-place finite-width enclosure reproduce cleanly.

pass: true
