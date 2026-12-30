# Reproduce Skeptic Report — `kings-hard-core-entropy-a247413-digits`

context: fresh isolated verification shell (reproduce-audit-2026-12-29-f433d431)
target_id: kings-hard-core-entropy-a247413-digits
review_utc: 2026-12-29T17:15:00Z

## Verification Audit

1. **Independent Execution of Standalone Checker**:
   - Command executed: `sh verify-it-yourself/run_checks.sh`
   - Exit code: `0`, final line: `PASS`
   - Verified OEIS A063443 for $n = 1..12$ matches exact king-graph counts through $a(12) = 60711713670028729$.
   - Verified `object/a247413_certified_digits.txt` (SHA-256 `f433d431f194dc3885e9309d8994e70c2241b50b4ee5fbb8ffb8430948f4ee42`, byte-identical) starts with all 18 published digits (`1.34264395112460129`) and all 26 live OEIS digits (`1.3426439511246012978517301`), and matches the dual-method consensus across all 36 claimed fractional digits (with the 37th stored fractional digit `7` confirmed by CTMRG $\chi = 52..64$ and VUMPS $D = 60..68$).

2. **Full-Vector Transfer Operator Recomputation (Outward Rounding)**:
   - Independently enumerated all cyclic orbits of $C_W$ for $W = 16$ (143 orbits), $W = 20$ (766 orbits), and $W = 24$ (4,341 orbits).
   - Cross-checked all 20 sample components and reported eigenvalues in `object/cert_vec_W{16,20,24}.json` against the complete ordered vectors in `verify-it-yourself/full_vec_W{16,20,24}.json`.
   - Applied the periodic king transfer operator $T_W$ directly from definition using exact integer arithmetic and outward-rounded Collatz-Wielandt ratios:
     - $W = 16$: $\lambda_0(16) \in [111.525958707219986717546402943087529271, 111.525958707219986717546402943087529272]$ (gap $\le 2 \times 10^{-38}$)
     - $W = 20$: $\lambda_0(20) \in [362.424328605072150056708773034884674945, 362.424328605072150056708773034884674946]$ (gap $\le 8 \times 10^{-38}$)
     - $W = 24$: $\lambda_0(24) \in [1177.770415544885733661307339831734707780, 1177.770415544885733661307339831734707782]$ (gap $\le 6 \times 10^{-37}$)
   - Exact outward-rounded Calkin-Wilf enclosure: $\kappa \in [1.3426438426051860068438247, 1.3426439524786839214392354]$ (span $1.10 \times 10^{-7}$, 6 shared decimal places). Confirmed NOT meeting `p1`.

3. **Method 1 Audit — Baxter IRF CTMRG (`how-we-built-it/ctmrg_king_mpfr.cpp`, 192-bit MPFR)**:
   - $\chi = 44$: `1.342643951124601297851730161875740395529847174`
   - $\chi = 48$: `1.342643951124601297851730161875740395691159133`
   - $\chi = 52$: `1.342643951124601297851730161875740395717717331`
   - $\chi = 56$: `1.342643951124601297851730161875740395719330198`
   - $\chi = 60$: `1.342643951124601297851730161875740395719416454`
   - $\chi = 64$: `1.342643951124601297851730161875740395719437166`

4. **Method 2 Audit — Reflection-Symmetric MPO VUMPS (`how-we-built-it/vumps_king_mpfr.cpp`, 192-bit MPFR)**:
   - $D = 48$: `1.342643951124601297851730161875740378340168495`
   - $D = 52$: `1.342643951124601297851730161875740393231778728`
   - $D = 56$: `1.342643951124601297851730161875740395584803510`
   - $D = 60$: `1.342643951124601297851730161875740395707407188`
   - $D = 64$: `1.342643951124601297851730161875740395717464993`
   - $D = 68$: `1.342643951124601297851730161875740395719168816`

5. **Negative Regression Tests**:
   - Deleting a component from the 143-orbit `W=16` vector fails immediately (both inside checker and on a temporary disk copy).
   - Presenting `[1.34264384, 1.342643952]` or the recomputed 6-place enclosure as a 12-place enclosure fails immediately.

pass: true
