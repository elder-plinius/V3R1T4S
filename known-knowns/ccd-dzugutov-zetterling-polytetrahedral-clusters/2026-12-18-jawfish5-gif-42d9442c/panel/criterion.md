# CRITERION skeptic review: modified-Dzugutov N = 138

context: fresh independent Grok Bot (Newton) skeptic subagent session launched separately from discovery and packaging on 2026-12-18 (read-only audit of the bundle)

# Skeptic 2 (criterion) review: modified-Dzugutov N = 138

Bundle: known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c
Reviewed: 2026-12-18, about 12:53-13:00 MST. The bundle was only read, never edited; run_checks was run on a clean copy in /tmp.

## Verdict: CONFIRMED (criterion axis only)

Novelty and literature priority belong to the novelty skeptic. This review checks only the spec's win criteria.

## 1. Live CCD record
- Fetched 2026-12-18 12:53:27 MST (19:53:27Z).
- Table https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html: HTTP 200, sha256 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f. This matches TABLE.md and README.
- Row N = 138: **-353.530975**, symmetry C1. This matches the claim.
- Point file mDzugutov/points/138: HTTP 200, sha256 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29. This matches TABLE.md. Header energy -353.5309754234.
- Potential page (Dzugutov/potential.html): V(r) = A(r^-m - B) exp(c/(r-a)) H(a-r) + B exp(d/(r-b)) H(b-r). Modified constants: A=3.00, B=2.109, a=1.65, b=1.94, c=0.52, d=0.55, m=4.

## 2. Bundle checks (clean copy)
- sha256sum -c SHA256SUMS: 16/16 OK in the copy and in the original bundle. Object sha256 42d9442c...3df1.
- V3R1T4S_POSTED_138=a clean temporary copy sh verify-it-yourself/run_checks.sh took 2.8 s and printed:
  - energy (40-digit Decimal) -353.652112900508, |E - claimed| = 0
  - gradient 2-norm 1.0032e-24, max-norm 2.6198e-25 (needs < 1e-10)
  - Hessian 414x414, step 1e-5: 6 near-zero modes, 0 negative, 7th eigenvalue 6.860908; step 1e-4: 6 near-zero, 0 negative
  - min interatomic distance 1.006270; connected components 1
  - margin table - object = 0.121137901 (needs >= 1e-4)
  - posted 138 as published -353.530975423400; polished -353.530975473714; 0.121137427 above the object
  - PASS (exit 0)
- Without the posted file, the polish check is skipped and the run still prints PASS. This is a minor gap, but the documented invocation passes the file.

## 3. Independent recomputation (my own code, not the bundle's)
- Calibration: my own implementation of the modified potential reproduced the header energies of 10 posted CCD point files (N = 134-142, 147). The largest difference was 4.86e-11, well within the 1e-6 requirement.
- Object energy with my code: -353.652112900508.
- Analytic gradient checked against central finite differences: max error 1.13e-14.
- Analytic Hessian (closed form, not finite differences): exactly 6 eigenvalues with |lambda| < 1e-6 (about 0) and 0 negative; lambda_7 = 6.860908, lambda_8 = 6.974829.
- Posted file polished with the bundle's L-BFGS: -353.530975473714, which is 0.121137427 above the object.
- Largest difference between the sorted pair-distance spectra of the object and the posted file: 1.1467. README says "about 1.15".

## 4. Checker code inspection (check_mdz138.py)
- It implements the exact modified-Dzugutov form and constants, including both cutoffs.
- The gradient is analytic and correct. The Hessian is a central finite difference of the analytic gradient at two step sizes.
- It enforces the atom count, the gradient bound, exactly 6 near-zero modes and 0 negative modes, no overlap, connectedness, the table margin, and the polished-posted margin.
- Minor notes, none affecting the verdict:
  - (a) The 40-digit Decimal pair terms are summed with math.fsum, so the result is float64. This is accurate to about 1e-13, far below 1e-9 and 1e-4, and my independent value agrees.
  - (b) The table value -353.530975 is hard-coded, not parsed from a live fetch. I confirmed the live value is the same today.
  - (c) run_checks.sh strips the checker's own PASS/FAIL line, but it still requires exit code 0 and that line to be PASS.
  - (d) A posted-file hash mismatch is only reported, not failed. My live fetch matches.

## 5. Documentation accuracy
- README.md, INDEX.csv and HOW_WE_FOUND_IT.md agree with the observed numbers: -353.652112900508, table -353.530975, margins 0.121138 and 0.121137, object hash, table and point-file hashes, fetched 2026-12-18T19:12:49Z.
- README credits "jawfish5-gif, with AI assistance: Grok Bot (Newton)".
- The claims are appropriately limited: it says this is not a global minimum, makes no claim about other sizes or materials, says the prior-art search was not exhaustive, and says the earlier panel checks were automated. panel/gate.md says PENDING_PANEL.
- HOW_WE_FOUND_IT.md honestly reports the seed dependence of the rediscovery.

## Kill-condition review
- Wrong potential or constants: ruled out by the 10-file calibration.
- Cross-potential comparison: not present; this is modified vs modified.
- Margin below 1e-4: not the case; the margin is about 0.12114 against both references.
- Saddle point: ruled out; the analytic Hessian has 0 negative modes.

pass: true
