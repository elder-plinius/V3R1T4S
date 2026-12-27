# Criterion skeptic review: Finnis-Sinclair Fe_74 (PR #1513)

context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle (claim/) and the criterion task; no other directory of the repository and no prior panel files were read.
role: criterion
target_id: ccd-finnis-sinclair-mo-fe-clusters
object: object/Fe_74.txt
object_sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (verified in this session)

## Success criterion (quoted literally from CLAIM.md)

> Success means Cartesian coordinates for N atoms (N in 3..100) for Mo or Fe such that E* under the exact Finnis-Sinclair parameters of that table (calibrated first: reproduce the posted energies of ten randomly chosen point files of that metal to 1e-7 eV) is STRICTLY LOWER (direction: min) by at least 1e-4 eV than the table energy for (metal, N) re-fetched live immediately before claiming, AND than any published value for the same potential and N found by an arXiv / Google Scholar search for 'Finnis-Sinclair clusters global minima' plus the metal; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 (reduced units of the table), then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted structure for that N with the same routine gives an energy at least 1e-4 eV higher (distinct basin).

Partial-win clauses: none. CLAIM.md, PREREG.md and PREREG.v2.md contain no enumerated partial win, so the only outcomes available are the full success criterion or failure.

## Checks performed in this session

- Object hash: object/Fe_74.txt sha256 equals c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74; 74 lines of x y z.
- Frozen checker hashes match PREREG.v2.md: verify-it-yourself/run_checks.sh 6fa14e4e...e16, verify-it-yourself/check_fe74.py 3853a3f3...dc9, verify-it-yourself/fscore.py bf31122b...1d2; bundled polished posted structure ff6e47f8...4997; inputs/FS_Fe_iron_fs.html 0f1edac7...79e6; inputs/FS_Fe_points.tgz d95407e5...624. PREREG.md sha256 ff2ea79a...be8a and PREREG.v2.md sha256 1fadcea9...912f match the values recorded in the v2 receipt.
- The frozen checker verify-it-yourself/check_fe74.py was rerun on a scratch copy of the bundle with the recorded CCD points and table page: exit 0, PASS. Energy (40-digit Decimal) -266.726084348285669417 eV; gradient 2-norm 4.043e-23; 222x222 Hessian with 6 near-zero modes and 0 negative eigenvalues (smallest vibrational eigenvalue 5.7812e-01); margin 0.027365152 eV below the table value -266.6987191961 eV and 0.027365152 eV below the bundled polished posted structure (-266.698719196108373197 eV); pair-distance spectrum difference 1.0831 A; 10-file calibration largest difference 5.26e-11 eV; posted Fe_74 polished by the checker -266.698719196108 eV, 0.027365152 eV above the object. (verify-it-yourself/run_checks.sh itself could not be run inside the bundle because the bundle has no SHA256SUMS; the Python checker it wraps was run directly.)
- Independent recomputation, written separately from the checker (50-digit Decimal): object energy -266.72608434828566941747 eV; polished posted energy -266.69871919610837319728 eV; margins 0.027365152185669 eV and 0.027365152177296 eV.
- Calibration widened: all 98 posted FS_Fe point files (N = 3..100) in inputs/FS_Fe_points.tgz were recomputed against the 98 table rows parsed from inputs/FS_Fe_iron_fs.html; largest difference 9.42e-11 eV, none above 1e-7 eV. This removes any concern that the ten calibration sizes (Fe_23, 25, 29, 50, 61, 63, 66, 74, 80, 82) were favourably chosen.
- Hessian cross-check: a central finite-difference Hessian of the object (step 1e-5) agrees with the analytic Hessian to 8.3e-10 and has 6 near-zero modes, 0 negative eigenvalues, smallest vibrational eigenvalue 0.57812. A Newton polish of the object takes 0 steps (already stationary).
- Live re-fetch: on 2026-12-27T17:37:15Z the CCD FS_Fe table page https://www-wales.ch.cam.ac.uk/~wales/CCD/FS_Fe/iron_fs.html was fetched live; HTTP 200, 27714 bytes, sha256 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6, byte-identical to inputs/FS_Fe_iron_fs.html; N = 74 row is Cs, -266.6987191961 eV. The live points.tgz is also byte-identical (d95407e5...624). The "re-fetched live" clause holds today.
- Parameter convention: the live and recorded CCD page states "the Finnis-Sinclair potential [1] (using modified parameters in [2])", with [2] Finnis and Sinclair, Phil. Mag. A 53 161 (1986). The checker core uses d=3.569745, A=1.828905, beta=1.8, c=3.40, c0=1.2371147, c1=-0.3592185, c2=-0.0385607, and reproduces every posted energy, so the 1986 modified Fe parameters, not the 1984 original ones, are the ones in use. No convention mismatch.
- Literature clause: web and arXiv searches for Finnis-Sinclair iron cluster global minima returned the CCD FS_Fe page and Elliott, Shibuta and Wales, Phil. Mag. 89, 3311 (2009), the paper the CCD page says partially reports these results. No published value lower than the table entry for Fe, N = 74 was found. This search was limited, and the literature clause is assigned to the novelty skeptic; the confirmed scope below therefore does not assert anything about published values beyond the CCD table.

## Hidden quantifiers and stretched definitions

- "certified local minimum" is used exactly as the criterion defines it (gradient norm below 1e-10, exactly 6 near-zero Hessian modes, no negative eigenvalue). Met.
- "polish in float128 or mpmath (30 digits)": the object is evaluated, not re-optimised, but its 40-digit gradient norm is 4.043e-23, so it is already stationary far below the threshold; a polish cannot change the verdict. The posted-structure polish in the checker is double-precision Newton, but its result agrees within 1e-9 eV with the bundled 40-digit polish, whose own 40-digit gradient is 3.669e-23. Not a stretch.
- "reduced units of the table": the gradient is in eV per Angstrom; the norm 4.043e-23 is many orders below 1e-10 under any fixed unit rescaling the table could use.
- Global optimality is not claimed, and the criterion does not require it; the claim is a lower certified local minimum, which is what the criterion asks for.
- The margin 0.027365 eV is the 6-decimal rounding of 0.027365152 eV; both are about 274 times the 1e-4 eV threshold.

## Null models and negative controls

- null_test: not needed because the claim is an explicit object (fixed coordinates) checked by a deterministic checker against a table value, not a search, key, period, language or beats-chance claim. This rationale is present in both PREREG.md and PREREG.v2.md and is appropriate.
- Disclosed v1 to v2 fix: v1 N1 (middle-digit tamper) was rejected only by the object checksum, failing v1's own requirement of a physics rejection, and v1 N4 changed CRLF line endings as well as the table value. PREREG.v2.md discloses both flaws and that it was written after the v1 results were known. v2 N1 displaces atom 1 by +0.1 A; the v2 receipt shows exactly 1 object byte changed, SHA256SUMS regenerated, exit 1, last line FAIL, and rejection by the physics checks themselves (gradient 8.326e-01, 3 near-zero modes and 2 negative eigenvalues, energy mismatch 3.492e-02). v2 N4 changes exactly 1 byte of the table page at the same size (27714 bytes); the recorded page has 739 CRLF line endings, consistent with the receipt's post-run recount (the driver's own CRLF count printed 0 and was correctly disregarded). N2 (incumbent substituted) and N3 (integrity) were rejected as preregistered. The negative controls are adequate for a deterministic object check.

## Prospective preregistration

- PREREG.v2.md frozen_utc 2026-12-27T17:33:26Z (file time 10:33:26 MT, read-only); v2 replication start 2026-12-27T17:34:04Z and end 17:34:06Z, 38 s after the freeze, satisfying the "at least 2 seconds after" rule. Exact thresholds (items 1-10) and the null_test rationale are frozen in PREREG.v2.md and unchanged from v1.
- Caveat, not disqualifying: the section "What this registration is" in PREREG.v2.md repeats v1's sentence that no checker run on the fixed object was executed before the file was written, which cannot be literally true for v2 because v1 had already rescored the object. The disclosure section of PREREG.v2.md states this openly, and the object, checker, thresholds and claimed values were fixed before v1, so the v2 rescoring could not be tuned. The original 2026-12-19 search itself was not preregistered, which is disclosed and kept as history; the criterion does not require the original search to be preregistered.
- Minor receipt inconsistency: the closing git status in the v2 receipt lists SHA256SUMS and how-we-built-it/README.md as modified and the v1 replication receipt as untracked, while the summary says the package was unchanged; the 20 listed files verified OK. This concerns packaging bookkeeping, not the criterion.

## Verdict

The result meets the full success criterion for Fe, N = 74: Fe with N in 3..100, calibrated potential, strictly lower than the live table value by more than 1e-4 eV, certified local minimum, and polished posted structure higher by more than 1e-4 eV in a distinct basin. No enumerated partial win exists, and the win is genuine and not subsumed by the posted record.

recommended_status: CONFIRMED_SOLUTION

confirmed_scope: object/Fe_74.txt is a certified local minimum of the Finnis-Sinclair Fe potential with the 1986 modified parameters, with energy -266.726084348286 eV, which is 0.027365 eV below the CCD FS_Fe N = 74 table entry -266.6987191961 eV and below the polished posted structure, and it is not claimed to be a global minimum.

pass: true
