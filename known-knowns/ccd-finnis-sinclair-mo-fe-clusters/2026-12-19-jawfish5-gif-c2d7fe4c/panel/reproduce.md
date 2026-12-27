# REPRODUCE skeptic report: Finnis-Sinclair Fe (1986 modified parameters), N = 74

context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle and the reproduce task.
role: reproduce
target_id: ccd-finnis-sinclair-mo-fe-clusters
claim: object/Fe_74.txt (sha256 c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74) is a certified local minimum of Finnis-Sinclair Fe (1986 modified parameters) at -266.726084348286 eV, 0.027365 eV below the CCD FS_Fe N = 74 entry (-266.6987191961 eV, Cs) and below the polished posted structure; not claimed to be a global minimum.

Independence: CLAIM.md, PREREG.md, PREREG.v2.md, object/Fe_74.txt and the-record-we-beat/Fe_74_posted_polished_40digit.txt were read first. An independent checker was written from the potential definition and run in a scratch workspace before verify-it-yourself/check_fe74.py, verify-it-yourself/fscore.py and verify-it-yourself/run_checks.sh were opened. No other directory of the repository and no prior panel file was read.

## 1. Potential definition

The recorded CCD page inputs/FS_Fe_iron_fs.html states: "Global minima for iron nanoclusters (3-100 atoms) interacting with the Finnis-Sinclair potential [1] (using modified parameters in [2])", with [1] Finnis and Sinclair, Phil. Mag. A 50, 45-55 (1984) and [2] Finnis and Sinclair, Phil. Mag. A 53, 161 (1986), the erratum.

Definition (Finnis-Sinclair 1984, eqs. for the N-body potential):

    E = sum_i [ (1/2) sum_{j != i} V(r_ij) - A sqrt(rho_i) ],   rho_i = sum_{j != i} phi(r_ij)
    V(r)   = (r - c)^2 (c0 + c1 r + c2 r^2)            for r at most c, else 0
    phi(r) = (r - d)^2 + beta (r - d)^3 / d             for r at most d, else 0

Iron parameters as corrected by the 1986 erratum (table 2 of the erratum), in Angstrom and eV:

    d = 3.569745, c = 3.40, A = 1.828905, beta = 1.8, c0 = 1.2371147, c1 = -0.3592185, c2 = -0.0385607

These are the values used in the independent checker. The calibration in section 4 confirms that they are the parameters behind the CCD FS_Fe table.

## 2. Object identity and geometry

| check | result |
|---|---|
| sha256 of object/Fe_74.txt | c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (matches the claim) |
| atom count | 74 lines, 3 coordinates each |
| finite coordinates | yes |
| minimum interatomic distance | 2.264379 A (no pair below 1.5 A) |
| connected cluster (pairs closer than d) | yes |
| sha256 of the-record-we-beat/Fe_74_posted_polished_40digit.txt | ff6e47f81d184b50e58ddc2f618afb894e6042e5e457a936b5c3cbc165884997 (matches PREREG.v2.md) |
| polished posted structure: atoms, min distance, connected | 74, 2.243111 A, yes |

## 3. Independent energies, gradients and Hessians

Energy and gradient were computed with 50-digit Decimal arithmetic; the Hessian is the analytic 222x222 matrix in double precision, diagonalised with a symmetric eigensolver.

| quantity | object/Fe_74.txt | bundled polished posted structure |
|---|---|---|
| energy (Decimal) | -266.726084348285669417473626859563854926 eV | -266.698719196108373197283540458477871155 eV |
| energy rounded to 12 decimals | -266.726084348286 eV | -266.698719196108 eV |
| gradient 2-norm (Decimal) | 4.043e-23 (below 1e-10) | 3.669e-23 (below 1e-10) |
| Hessian size | 222x222, symmetric | 222x222, symmetric |
| near-zero modes (abs(lambda) below 1e-6) | exactly 6 | exactly 6 |
| negative modes (lambda below -1e-6) | 0 | 0 |
| smallest vibrational eigenvalue | 5.78120805e-01 | 6.76435631e-01 |

The six near-zero eigenvalues of the object lie between -1.8e-14 and 1.6e-14. The subspace they span coincides with the three rigid translations and three rigid rotations (singular values of the overlap all 1.00000000).

Derivative checks on the object: the analytic gradient agrees with central finite differences of the energy to 2.8e-08 (finite-difference roundoff), and the analytic Hessian agrees with central finite differences of the gradient to 1.5e-09. Recomputing the object energy a second time gave an identical Decimal value (deterministic).

The claimed full-precision energy -266.726084348285669 eV differs from the independent value by 4.175e-16 eV, inside the preregistered 1e-15 eV tolerance, and rounds to the claimed -266.726084348286 eV.

## 4. Margins and calibration

| comparison | value |
|---|---|
| CCD table N = 74 entry, recorded page inputs/FS_Fe_iron_fs.html | -266.6987191961 eV, point group Cs |
| table minus object | 0.027365152185669 eV, printed to 9 decimals 0.027365152 eV (needs at least 1e-4) |
| bundled polished posted minus object | 0.027365152177296 eV, printed to 9 decimals 0.027365152 eV (needs at least 1e-4) |
| claimed margin 0.027365 eV | reproduced |

The recorded table page has sha256 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6. A fresh download of the live CCD FS_Fe table page and of points.tgz on 2026-12-27 gave byte-identical files (same sha256 values, points.tgz d95407e5ee2e55fc4149531f2e5a2d65c39c53f633c5fb839f0f3dc834665624), and the live N = 74 row is still -266.6987191961 (Cs).

Calibration against inputs/FS_Fe_points.tgz, comparing the independent double-precision energy of each posted point file with the energy printed on the recorded table page:

- The 10 preregistered sizes (Fe_23, 25, 29, 50, 61, 63, 66, 74, 80, 82): largest absolute difference 5.26e-11 eV (Fe_80), all below 1e-7 eV.
- Exhaustive check of every posted size N = 3..100 (98 structures, all 98 table rows parsed): largest absolute difference 9.42e-11 eV, no failure.
- Posted point file points/74: sha256 f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521 (matches PREREG.v2.md), 74 atoms, energy -266.698719196069 eV as published.

Posted structure polished independently: the raw points/74 (gradient 2-norm 1.1e-05) was minimised with an L-BFGS run written for this review, then refined with Newton steps using the analytic Hessian. The result has gradient 2-norm 2.3e-14, energy -266.698719196108373197 eV, which differs from the bundled polish by 2.7e-29 eV, and a pair-distance spectrum identical to the bundled polish within 3.6e-15 A. Its Hessian has exactly 6 near-zero modes and 0 negative modes. It lies 0.027365152177296 eV above the object.

## 5. Distinct basin

Largest absolute difference between the sorted pair-distance spectra (2701 pairs each) of object/Fe_74.txt and the-record-we-beat/Fe_74_posted_polished_40digit.txt: 1.083108 A, far above 0.01 A. The two structures are in distinct basins, and the polished posted structure is a certified local minimum of higher energy.

## 6. Preregistration timing and hashes

- PREREG.v2.md: frozen_utc 2026-12-27T17:33:26Z; file sha256 1fadcea9a89ffe46ab4b34f9a62e9cf921f90d7241bbf4429d5aef7c4fae912f, matching the hash quoted in the receipt; file mode read-only.
- PREREG.md (v1): frozen_utc 2026-12-27T17:29:43Z; sha256 ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a, matching the hash quoted in PREREG.v2.md.
- verify-it-yourself/REPLICATION_2026-12-27_v2.md: v2 replication start 2026-12-27T17:34:04Z, end 2026-12-27T17:34:06Z. The freeze precedes the start by 38 s, and both start and end are after the freeze, as the timing rule requires.
- The receipt's object hash and its reported numbers (energy, gradient, Hessian counts, smallest vibrational eigenvalue, margins, calibration, spectrum difference) agree with the independent results above.

## 7. Author checker inspection (after the independent run)

- verify-it-yourself/fscore.py uses the same definition and the same 1986 modified parameters listed in section 1, with 40-digit Decimal energy and gradient and an analytic double Hessian. Its derivative formulas match the ones derived independently. No hard-coded energy for the object was found.
- verify-it-yourself/check_fe74.py checks the object hash, 74 atoms, gradient below 1e-10, exactly 6 near-zero and 0 negative Hessian modes, minimum distance above 1.5 A and connectivity, energy within 1e-15 of the claimed value, both margins at least 1e-4, the bundled polish hash and its own minimum certificate, the spectrum difference above 0.01 A, and, when the CCD inputs are supplied, the table row, the 10-file calibration and the polish of the posted points/74. Every threshold matches PREREG.v2.md. The calibration reference values are hard-coded, but they equal the values parsed from the recorded table page.
- verify-it-yourself/run_checks.sh first verifies SHA256SUMS, then runs the checker and prints PASS only if the checker exits 0 with PASS as its last line.
- Run on a scratch copy of the bundle: check_fe74.py with the CCD points and table exited 0 and printed PASS, and without optional inputs it also exited 0 and printed PASS. Its printed values match the independent ones.
- run_checks.sh on that copy printed "SHA256SUMS mismatch" and FAIL, because SHA256SUMS is not part of the isolated claim bundle (CLAIM.md says so). This is a limit of the bundle, not a defect of the claim; the integrity list could not be checked here.
- Note, not a failure: PREREG.v2.md item 10 says "SHA256SUMS verifies 18/18 OK", while the v2 receipt lists 20 files OK. The receipt's list includes how-we-built-it/PREREG.md and verify-it-yourself/REPLICATION_2026-12-27.md, which accounts for the two extra entries. All listed files are reported OK.

## Verdict

Every property and claimed value was reproduced from the saved files with an independent checker: object identity, geometry, energy -266.726084348286 eV, stationarity, the certified-local-minimum Hessian conditions, both margins of 0.027365152 eV, calibration, the independent polish of the posted structure, and the distinct-basin test. The preregistration timing and hashes check out. No mismatch, missing object or non-determinism was found.

pass: true
