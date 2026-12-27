# PREREG.v2.md: prospectively registered fresh replication (v2) of the Finnis-Sinclair Fe_74 claim

frozen_utc: 2026-12-27T17:33:26Z
version: v2
supersedes_for_negative_controls_only: how-we-built-it/PREREG.md (v1), frozen_utc 2026-12-27T17:29:43Z, sha256 ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a
replication_date: 2026-12-27
original_discovery_and_packaging_date: 2026-12-19
target_id: ccd-finnis-sinclair-mo-fe-clusters
submission: elder-plinius/V3R1T4S PR #1513, package known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/
head: jawfish5-gif/V3R1T4S branch claim/2026-12-19-jawfish5-gif-c2d7fe4c at 3504af355a54c07213a5e797b919bf70244231bd

## Why there is a v2, and what it changes

The v1 replication (receipt verify-it-yourself/REPLICATION_2026-12-27.md, run 2026-12-27T17:30:00Z to
2026-12-27T17:30:02Z) reproduced the physics cleanly: energy -266.726084348285669 eV (-266.726084348286 eV to
12 decimals) and margin 0.027365152 eV over the CCD FS_Fe table N = 74 entry and over the polished posted
structure. Two of its negative-control definitions had flaws, which that receipt records honestly:

- v1 N1 changed the middle ASCII digit of object/Fe_74.txt (byte offset 3140), which is the last decimal digit of a
  coordinate. The change was far below the checker's thresholds, so the energy, gradient and Hessian were unchanged
  and the copy was rejected ONLY by "FAIL reason: object sha256 differs from the claimed object". The preregistered
  requirement of at least one physics rejection was not met, and v1 N1 is recorded as failed on that requirement.
- v1 N4 built the altered table page with Python text-mode writing, which also converted the page's CRLF line
  endings to LF (26975 bytes instead of 27714). The checker did reject it with the expected string, but the control
  copy differed in more bytes than intended.

This v2 supersedes v1's negative-control definitions only. Everything else is carried over unchanged from v1: the
fixed object and its sha256, the frozen checker and its sha256 values, the frozen inputs, the criterion, the claimed
values, the statistic, the thresholds and the pass rule (items 1-10). The changed definitions are:

- N1 (v2): perturb atom 1's x-coordinate (the first number on line 1 of object/Fe_74.txt) by +0.1 Angstrom, keeping
  the same number of decimal digits and the same separators, and regenerate SHA256SUMS in the copy. Because the
  displacement is large, the physics check itself must reject the copy (gradient, Hessian and energy), not only the
  object checksum.
- N4 (v2): build the altered table page by binary-safe byte replacement, so the CRLF line endings are preserved and
  only the bytes of the Fe_74 table value change.

N2 and N3 keep their v1 definitions.

v1 is kept intact as the honest audit record: how-we-built-it/PREREG.md and
verify-it-yourself/REPLICATION_2026-12-27.md are not edited. The v2 receipt is
verify-it-yourself/REPLICATION_2026-12-27_v2.md.

Disclosure of prior knowledge: v2 was written after the v1 results and the v1 post-hoc diagnostic were known. That
diagnostic (2026-12-27T17:30:27Z, not preregistered) changed the first digit of the first coordinate and was rejected
on physics. The v2 N1 perturbation (+0.1 Angstrom on atom 1's x-coordinate) is a different, larger displacement, and
its outcome under the frozen checker was not measured before this file was frozen. No v2 run, and no checker run on
any v2 negative-control copy, was executed before this file was written and made read-only.

## What this registration is

This is a prospectively registered fresh replication, on 2026-12-27, of the fixed object
`object/Fe_74.txt` that was discovered and packaged on 2026-12-19. It is not a preregistration of the
original search. The original build notes say: "No PREREG.md was frozen before this search, so none is
included." That statement stays in `how-we-built-it/README.md` as history. The original discovery date
(2026-12-19) and this replication date (2026-12-27) are distinct and are kept distinct.

The maintainer review on PR #1513 (2026-12-27) asked for "a fresh replication with the criterion, checker
and thresholds frozen before rescoring". This file freezes them. No verification, rescoring or checker run
on the fixed object was executed in this replication workspace before this file was written and hashed.
(The package files and the problem statement were read, and files were hashed with sha256sum; hashing is
not a measurement of the claim.)

## Fixed object and frozen inputs (sha256, recorded before rescoring)

| file | sha256 |
|---|---|
| object/Fe_74.txt (the fixed object, Fe, N = 74) | c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 |
| the-record-we-beat/Fe_74_posted_polished_40digit.txt (bundled polished posted structure) | ff6e47f81d184b50e58ddc2f618afb894e6042e5e457a936b5c3cbc165884997 |
| verify-it-yourself/run_checks.sh (frozen checker entry point) | 6fa14e4efcd14bcbd421d90dd752dad1b0eb89d42ff5632225249958576dfe16 |
| verify-it-yourself/check_fe74.py (frozen checker) | 3853a3f34fbd04cb77b069f2c130ba9ad4dc3c46b1100f89aaced1d2d1d8fdc9 |
| verify-it-yourself/fscore.py (frozen potential core) | bf31122bf20cc55701ea39451e66425a577383453b7546514a2865e53c7c71d2 |
| known-unknowns/packings-physics/ccd-finnis-sinclair-mo-fe-clusters.md (problem statement, repo main f74d96a) | c49366b8d58aad583e7d4b2acec42e2d61f03fbb40c318f87f4dcd6052d7fc92 |
| CCD FS_Fe points.tgz (local copy of the 2026-12-19 fetch) | d95407e5ee2e55fc4149531f2e5a2d65c39c53f633c5fb839f0f3dc834665624 |
| CCD FS_Fe iron_fs.html (local copy of the 2026-12-19T16:36:11Z fetch) | 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6 |
| posted CCD FS_Fe point file 74 (member points/74 of points.tgz) | f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521 |

The checker is frozen as shipped in the PR head: run_checks.sh, check_fe74.py and fscore.py will be run
unchanged. If any of their sha256 values differs at run time, the replication is reported as not run under
this registration.

## Criterion (verbatim, "What counts as a win" of the problem statement)

> Success means Cartesian coordinates for N atoms (N in 3..100) for Mo or Fe such that E* under the exact Finnis-Sinclair parameters of that table (calibrated first: reproduce the posted energies of ten randomly chosen point files of that metal to 1e-7 eV) is STRICTLY LOWER (direction: min) by at least 1e-4 eV than the table energy for (metal, N) re-fetched live immediately before claiming, AND than any published value for the same potential and N found by an arXiv / Google Scholar search for 'Finnis-Sinclair clusters global minima' plus the metal; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 (reduced units of the table), then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted structure for that N with the same routine gives an energy at least 1e-4 eV higher (distinct basin).

Scope of this replication: the numerical and certificate parts of the criterion for Fe, N = 74, judged by the
frozen checker. The literature part ("any published value") belongs to the NOVELTY skeptic of the fresh panel
and is not rescored here. The table comparison uses the recorded CCD FS_Fe page of 2026-12-19T16:36:11Z
(sha256 0f1edac7...79e6) and the table value hard-coded in the checker; a fresh live re-fetch is left to the
NOVELTY skeptic.

## Claimed values to be reproduced

- Energy of object/Fe_74.txt: -266.726084348286 eV (full checker output -266.726084348285669 eV).
- Margin over the CCD FS_Fe table N = 74 entry (-266.6987191961 eV): 0.027365152 eV.
- Margin over the polished posted N = 74 structure (-266.698719196108373 eV): 0.027365152 eV (0.027365 eV).

## Frozen statistic, thresholds and pass rule

The statistic is the output of `sh verify-it-yourself/run_checks.sh` run from the package folder, once
without optional inputs and once with V3R1T4S_FS_FE_POINTS and V3R1T4S_FS_FE_TABLE set to the two CCD copies
above. The replication PASSES only if every item below holds:

1. object sha256 equals c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74, and the object has 74 atoms.
2. Energy tolerance: |E - (-266.726084348285669)| < 1e-15 eV, with E from 40-digit Decimal arithmetic; E rounded to 12 decimals equals -266.726084348286.
3. Gradient norm: 40-digit gradient 2-norm < 1e-10.
4. Hessian: the 222x222 analytic Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and 0 negative eigenvalues (lambda < -1e-6).
5. Geometry: minimum interatomic distance > 1.5 A and one connected cluster.
6. Margin over the table: table (-266.6987191961) minus E >= 1e-4 eV; the printed margin equals 0.027365152 eV.
7. Margin over the polished posted structure: bundled polished posted energy minus E >= 1e-4 eV; the printed margin equals 0.027365152 eV. The bundled polished posted structure is itself a certified local minimum under items 3-5 and its sha256 equals ff6e47f8...4997.
8. Distinct basin: largest difference of the sorted pair-distance spectra, object vs polished posted, > 0.01 A.
9. With the CCD inputs: the supplied table page sha256 equals 0f1edac7...79e6 and its Fe_74 row equals -266.6987191961; the 10 calibration files (Fe_23, 25, 29, 50, 61, 63, 66, 74, 80, 82) are each reproduced within < 1e-7 eV; posted point file 74 sha256 equals f4ba5633...6521; the posted structure polished by the checker converges (gradient < 1e-10) and stays >= 1e-4 eV above the object and within 1e-9 eV of the bundled polish.
10. Both runs exit 0 and print PASS as the last line; the package SHA256SUMS verifies 18/18 OK before the run.

## Negative controls (null design) and rationale

null_test: not needed because the claim is an explicit object (fixed coordinates) checked by a deterministic checker against a table value, not a search, key, period, language or beats-chance claim

Negative controls are still run, to show the frozen checker rejects wrong objects rather than passing anything.
Each control is made on a separate copy of the package outside the package folder; the package itself is not
modified. For each control, the copy is compared with the untouched package (cmp / diff) to confirm that only
the intended bytes changed, and SHA256SUMS in the copy is regenerated so that the integrity check cannot be
what rejects it (except control N3, which tests integrity on purpose). A control passes only if the checker
exits 1, the last line is exactly FAIL, and the listed rejection strings appear.

- N1 (v2), displaced atom: on a copy of the package, replace atom 1's x-coordinate (the first whitespace-separated number on line 1 of object/Fe_74.txt, 1.731033888493712550439042) by that value plus exactly 0.1 Angstrom, computed with decimal arithmetic and written with the same number of decimal digits (1.831033888493712550439042), leaving every other byte of the object, including separators and line endings, unchanged; then regenerate SHA256SUMS in the copy. Byte comparison with the untouched package must show that only bytes within that x-coordinate token changed (plus SHA256SUMS). Expected: exit 1, last line FAIL, "FAIL reason: object sha256 differs from the claimed object", and physics rejections from the checker itself: "FAIL reason: object Fe_74 gradient norm too large", "FAIL reason: object Fe_74 is not a certified local minimum" and "FAIL reason: energy does not match the claimed value". Rationale: v1's middle-digit tamper was rejected only by the object checksum; this control requires the physics checks to reject a displaced atom even though the copy's SHA256SUMS is regenerated.
- N2, incumbent substituted: replace object/Fe_74.txt with the bundled polished posted structure the-record-we-beat/Fe_74_posted_polished_40digit.txt, regenerate SHA256SUMS. Expected: exit 1, last line FAIL, "FAIL reason: object sha256 differs from the claimed object" and "FAIL reason: energy does not match the claimed value". Rationale: the previous record is a genuine local minimum, so only the claimed-value and hash checks can reject it; this shows the checker is tied to the claimed energy.
- N3, integrity: change one digit of object/Fe_74.txt and do not regenerate SHA256SUMS. Expected: exit 1, "SHA256SUMS mismatch", last line FAIL.
- N4 (v2), wrong table, binary-safe: on a byte copy of the recorded CCD table page (inputs/FS_Fe_iron_fs.html), locate the Fe_74 row value -266.6987191961 (the <td> immediately after the points/74 link and its point-group cell) and replace its last digit by byte replacement, so the value becomes -266.6987191962; the file is read and written as bytes, never decoded or re-encoded as text, so every CRLF line ending is preserved. Supply the altered page with the CCD points. Byte comparison with the original page must show exactly one differing byte, the same file size (27714 bytes) and the same CRLF count (739). The N4 package copy itself is not modified. Expected: exit 1, last line FAIL, "FAIL reason: supplied table page Fe_74 row differs from the recorded table value".

## Timing

The v2 replication starts at least 2 seconds after this file's frozen_utc. The receipt records UTC start and end times,
both strictly after frozen_utc, the sha256 of this file, and the full output of every command.

## After the run

This file is never edited after results are seen. Any further change of plan would be a new, timestamped PREREG.v3.md.
