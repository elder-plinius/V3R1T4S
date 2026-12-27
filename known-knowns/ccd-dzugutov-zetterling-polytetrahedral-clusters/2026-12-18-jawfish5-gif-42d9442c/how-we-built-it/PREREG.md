# PREREG.md: prospective preregistration of a fresh replication (modified-Dzugutov N = 138)

frozen_utc: 2026-12-27T17:29:43Z
replication_date: 2026-12-27 (UTC)
original_discovery_date: 2026-12-18 (UTC)
target_id: ccd-dzugutov-zetterling-polytetrahedral-clusters
submission: known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c (PR #1512, head ed02d18c0c75155351bb299e25055bc05156425a)
cell: modified Dzugutov (mDzugutov), N = 138

## What this is

This is a prospectively registered fresh replication, run on 2026-12-27, of the fixed object
object/mDzugutov_138.txt, which was discovered on 2026-12-18. It is not the discovery run.
The original discovery run of 2026-12-18 had no preregistration; how-we-built-it/README.md keeps that
original disclosure verbatim ("No PREREG.md was frozen before this search, so none is included.").
This PREREG.md applies only to the 2026-12-27 replication. The discovery date 2026-12-18 and the
replication date 2026-12-27 are distinct, and this file does not apply retroactively to the discovery.

At freeze time (2026-12-27T17:29:43Z), no verification, measurement, scoring or checker script had been run on the
fixed object in this replication session. The object, checker and posted-file hashes below were computed
with sha256sum only (file identity, no energy or geometry evaluation).

## Fixed object and frozen checkers (sha256 at freeze)

| file | sha256 |
|---|---|
| object/mDzugutov_138.txt (the fixed object) | 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1 |
| verify-it-yourself/check_mdz138.py (frozen checker) | dfd75611d74424dedca8bc118dd7f0cae86f0584debae3aaed24b2c8edf727b1 |
| verify-it-yourself/run_checks.sh (frozen entrypoint) | 85116e2d8ece2fefc3d7e198dcabdf9844d2406f1688c9474e2989b8b2b2184e |
| CCD posted mDzugutov point file 138 (baseline input, local copy of the 2026-12-18 fetch) | 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29 |

The checker and entrypoint are used exactly as committed at ed02d18c; they will not be edited.
Potential: modified Dzugutov, V(r) = A (r^-m - B) exp(c/(r-a)) H(a-r) + B exp(d/(r-b)) H(b-r),
A = 3.00, m = 4, c = 0.52, a = 1.65, B = 2.109, d = 0.55, b = 1.94 (CCD constants, reduced units).

## Criterion (verbatim from bank/targets.json, id ccd-dzugutov-zetterling-polytetrahedral-clusters)

> Success means coordinates for N particles such that E* under the exact pair potential of that table (Dzugutov 1992 form with the published constants, the modified form, or Z1/Z2; calibrated by reproducing ten posted point-file energies to 1e-6) is STRICTLY LOWER (direction: min) by at least 1e-4 than the live table energy for (potential, N) re-fetched immediately before claiming, AND than any value found by an arXiv/Google Scholar search for that potential's clusters; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 in reduced units, then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted point file gives an energy at least 1e-4 higher.

Partial win p1 (verbatim): "A certified improvement for the modified-Dzugutov potential at N in 101..250 (the largest, least-revisited range) counts as the primary realistic win; report it with the structural motif (icosahedral network type)."

## Frozen statistic and thresholds

Statistic: the frozen checker verify-it-yourself/check_mdz138.py applied to the fixed object, via
`sh verify-it-yourself/run_checks.sh` from the package folder, once without and once with
V3R1T4S_POSTED_138 pointing at the CCD posted point file 138.

The replication passes only if every item holds:

1. Integrity: `sha256sum -c SHA256SUMS` reports every listed file OK; object sha256 equals 42d9442c...3df1.
2. Atom count: exactly 138.
3. Energy: 40-digit Decimal energy equals -353.652112900508 when rounded to 12 decimals, and |E - claimed| <= 1e-9.
4. Stationarity: 40-digit gradient 2-norm < 1e-10.
5. Certified local minimum: the 414 x 414 Hessian has exactly 6 near-zero modes (|lambda| < 1e-6) and 0 negative
   modes (lambda < -1e-6), at both finite-difference steps 1e-5 and 1e-4; the 7th eigenvalue is positive
   (expected 6.860908 to 1e-6).
6. Structure: minimum interatomic distance >= 0.8 and exactly 1 connected component (pairs closer than b = 1.94).
7. Table margin: table value -353.530975 minus object energy >= 1e-4 (expected 0.121137901).
8. Polished-posted margin: the posted CCD file 138, polished by the checker's numpy L-BFGS, has energy at least
   1e-4 above the object (expected polished energy -353.530975473714, margin 0.121137427, i.e. the 0.121137
   improvement over the polished CCD coordinates). The posted file's sha256 must equal 81ff778f...bd29.
9. Calibration (criterion clause): the checker's numpy energy reproduces the header energy of ten posted CCD
   mDzugutov point files (N = 134, 135, 136, 137, 138, 139, 140, 141, 142, 147) to within 1e-6 each.
10. Live table: the CCD modified-Dzugutov table, fetched once during the replication, still lists -353.530975
    for N = 138 (recorded with URL, UTC time, HTTP status and sha256). If the fetch fails, it is recorded as
    failed and the 2026-12-18 snapshot (sha256 68d9e0fa...2c2f) is cited as such; no retries beyond one attempt.
11. Both runs of run_checks.sh end with the line PASS and exit code 0.

Expected reproduced values (from the 2026-12-18 claim, to be compared after measuring): energy
-353.652112900508; gradient 2-norm 1.0032e-24; 6 near-zero modes and 0 negative; 7th eigenvalue 6.860908;
table margin 0.121137901; polished-posted margin 0.121137427.

## Null-test rationale

null_test: not needed because this replication checks one explicit, fixed object with a deterministic checker against a table value; it is not a search, key, period, language or "beats chance" claim, so a 400-control statistical null test does not apply.

Negative controls (deterministic, run on throwaway copies outside the package; each must be rejected):

- NC1 tamper, integrity: on a copy, change line 1 x of object/mDzugutov_138.txt by +0.01. Expected:
  `sha256sum -c SHA256SUMS` reports the object FAILED, and run_checks.sh prints "SHA256SUMS mismatch", last line FAIL, exit code 1.
- NC2 tamper, physics: same perturbed copy, with the object's SHA256SUMS line recomputed so integrity passes.
  Expected: run_checks.sh prints "FAIL reason: energy does not match the claimed value" and
  "FAIL reason: gradient norm too large", last line FAIL, exit code 1.
- NC3 wrong structure: on a copy, replace the object with the posted CCD point file 138 and recompute its
  SHA256SUMS line. Expected: run_checks.sh prints "FAIL reason: energy does not match the claimed value", last line FAIL, exit code 1.
- NC4 truncated object: on a copy, delete the last line of the object and recompute its SHA256SUMS line.
  Expected: the checker prints "FAIL reason: atom count is not 138", last line FAIL, exit code 1.
- After the controls, the untouched package copy must still pass `sha256sum -c SHA256SUMS` and print PASS.

## Procedure and receipts

1. Freeze this file; record its UTC freeze time and sha256 in a freeze record outside the package.
2. Wait at least 2 seconds.
3. Run the replication on a clean copy of the package, recording UTC start and end times.
4. Save the fresh run receipt as verify-it-yourself/REPLICATION_RECEIPT_2026-12-27.md.
5. Run `python3 kit/check_run.py --package <package>` and record its output.
6. This file is never edited after results are seen; any changed plan would be a new timestamped PREREG.v2.md.

The fresh three-skeptic panel (reproduce, novelty, criterion) is run afterwards in three separate fresh contexts
and is not part of this preregistration step.
