# PREREG (frozen 2026-12-22T12:05:00Z)

criterion (verbatim):
Success means coordinates for N particles such that E* under the exact pair potential of that table (Dzugutov 1992 form with the published constants, the modified form, or Z1/Z2; calibrated by reproducing ten posted point-file energies to 1e-6) is STRICTLY LOWER (direction: min) by at least 1e-4 than the live table energy for (potential, N) re-fetched immediately before claiming, AND than any value found by an arXiv/Google Scholar search for that potential's clusters; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 in reduced units, then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted point file gives an energy at least 1e-4 higher.

partial wins (verbatim):
- p1: A certified improvement for the modified-Dzugutov potential at N in 101..250 (the largest, least-revisited range) counts as the primary realistic win; report it with the structural motif (icosahedral network type).
- p2: Audit: any posted point file whose energy is not reproduced to 1e-6 or that polishes lower by > 1e-4.

aim: the main criterion / p1 for one cell N.
eligible: N in 101..250, EXCEPT cells equal to or within 1 atom of our submitted public PRs (194..196 from PR #1525, 230..232 from PR #1524, 245..247 from PR #1530) and cells within 1 atom (excluding the exact size itself) of our unsubmitted packaged objects (211, 213, 222, 224, 240, 242, 248, 250). Unsubmitted packaged sizes (212, 223, 241, 249) are eligible only if they additionally satisfy E*(N) <= E_unsubmitted_pkg(N) - 0.1.

statistic / checker: E*(X) by lib/certify.py after a 30-digit mpmath polish to gradient 2-norm < 1e-10; double Hessian with exactly 6 eigenvalues |lambda| < 1e-6 and 0 negative eigenvalues.

bars for a cell N:
1. public(N) = min over the live CCD table row and every public object listed in scout.md (data/bar_public.json, including CCD table, PR #375, PR #1512, PR #1524, PR #1525, PR #1530, T. V. Nguyen, quantavane, A. Olivier, and L. Faafiti Zenodo 25502317).
2. beam(N) = the lowest energy reached by width-20 growth and deletion beams (every deletion; >= 400 addition sites per state) started from:
   (a) every posted CCD file at 0 < |N' - N| <= 3,
   (b) every public non-table object (PR #375, PR #1512, Nguyen, quantavane, Olivier, Zenodo 25502317) at 0 < |N' - N| <= 12, and our public PRs (#1524 N=231, #1525 N=195, #1530 N=246) at 0 < |N' - N| <= 25 (plus 195 growth beam at any N in 196..233),
   (c) every unsubmitted packaged object of ours (212, 223, 241, 249) at 0 < |N' - N| <= 25,
   (d) every CCD aluminium glue minimum, rescaled and relaxed here, at |N' - N| <= 3 (N' <= 190) and at N itself,
   (e) our own best unpanelled states at other sizes (212_s92, 223_m401, 241_s92, 249_s91) at 0 < |N' - N| <= 25 (strictly N' != N).
3. subset-edit bar(N): for every object O named in 2(c), 2(e), or public PRs (#1524, #1525, #1530) with N < N' <= N + 25, and every other public object with N < N' <= N + 3: align the candidate into O (subset_edit.py), keep the N atoms of O nearest to it (one-to-one), relax, then run lib/dls.c from that subset alone for 60 s with seeds 1 and 2. The bar is the lowest energy of the relaxed subset and of both runs.
4. unsubmitted-package bar(N): for N in {212, 223, 241, 249}, E*(N) <= E_unsubmitted_pkg(N) - 0.1.

thresholds (all must hold):
- E*(N) <= min(public, beam, subset-edit bar) - 1e-4;
- if N in {212, 223, 241, 249}, E*(N) <= E_unsubmitted_pkg(N) - 0.1;
- polishing the posted CCD point file gives >= E*(N) + 1e-4;
- certified as above (30-digit polish |g| < 1e-10, 6 zero modes, 0 negative modes).
Cells without all bars computed are not eligible.

pick rule: among eligible cells that pass all thresholds, pick the cell with the largest margin min(bars) - E*(N) (where bars excludes unsubmitted-package bar when computing margin, or wait: for N in {212, 223, 241, 249}, margin is min(public, beam, subset-edit bar) - E*(N), provided E_unsubmitted_pkg(N) - E*(N) >= 0.1). One N.
Provenance, seed agreement, and overlap with public/packaged objects are reported.

null_test: not needed because the claim is an explicit object checked by a deterministic energy checker against a table value.
baseline: not applicable (no empirical benchmark score).
