# REPRODUCE skeptic report: modified-Dzugutov N = 138

context: fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle and the reproduce task.

Target: ccd-dzugutov-zetterling-polytetrahedral-clusters, modified Dzugutov potential, cell N = 138.

Claim checked: object/mDzugutov_138.txt is a certified local minimum of the modified Dzugutov potential with energy -353.652112900508, 0.121138 below the CCD table value -353.530975 and 0.121137 below the polished posted CCD N = 138 structure. It is not claimed to be a global minimum.

The author's checker was not opened until the independent checker below had been written and run.

## Definition used

PROBLEM_SPEC.md names the modified form and points to the CCD potential definition page, but does not print the formula. The formula and constants were taken from the live CCD page https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov/potential.html (HTTP 200), whose image alternative text is:

V(r) = A(r^{-m} - B) exp(c/(r-a)) Theta(a-r) + B exp(d/(r-b)) Theta(b-r)

Theta(x) is 0 for x below 0 and 1 otherwise. Modified constants on that page: A = 3.00, B = 2.109, a = 1.65, b = 1.94, c = 0.52, d = 0.55, m = 4. The same formula and constants are stated in prereg/PREREG.md. The cluster energy is the sum of V(r) over unordered pairs. Both cutoffs are smooth: each exponential tends to 0 as r approaches its cutoff from below.

prereg/PREREG.md is the isolated-bundle copy of the preregistration that the replication receipt calls how-we-built-it/PREREG.md. Its sha256 is 9d35508cb70d0e83fb42a2a0ba26e4cc7a3c30a885ea713b9200e9dd910be07e, matching the receipt.

## Independent checker

An independent checker was written from the definition above in a scratch workspace, using numpy float64, numpy longdouble, and 50-digit Decimal. It did not import or copy verify-it-yourself/check_mdz138.py.

### Object identity and geometry

- object/mDzugutov_138.txt sha256 = 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1, equal to the hash frozen in prereg/PREREG.md and repeated in verify-it-yourself/REPLICATION_RECEIPT_2026-12-27.md.
- 138 coordinate lines, three finite numbers each. Atom count = 138.
- Minimum interatomic distance = 1.006270078325, so no overlapping atoms.
- One connected component when pairs closer than b = 1.94 are joined.

### Energy

- float64 pair sum: -353.6521129005078592
- longdouble: -353.652112900508
- 50-digit Decimal: -353.65211290050796697904625885071907997370240093719
- Decimal rounded to 12 decimal places: -353.652112900508
- Absolute difference from the claimed -353.652112900508: 3.302e-14, within the preregistered 1e-9.
- A second Decimal evaluation returned the same energy.

### Stationarity

- Decimal gradient 2-norm: 1.003233153133396e-24 (max-norm 2.619753345421e-25), below 1e-10.
- float64 gradient 2-norm: 1.972325e-13, also below 1e-10; the larger float64 value is rounding noise, not a disagreement about stationarity.
- A short independent polish of the object moved atoms by at most 5.6e-11 and did not change the energy at the claimed precision.

### Hessian

Analytic 414 x 414 Hessian in float64, plus central finite differences of the analytic gradient at steps 1e-5 and 1e-4.

| method | near-zero modes, abs(lambda) below 1e-6 | negative modes, lambda below -1e-6 | 7th eigenvalue |
|---|---|---|---|
| analytic | 6 | 0 | 6.860908156918 |
| finite difference, step 1e-5 | 6 | 0 | 6.860908149425 |
| finite difference, step 1e-4 | 6 | 0 | 6.860907406132 |

The six smallest analytic eigenvalues are between -3.26e-13 and 2.51e-13. The six rigid-body modes (three translations and three rotations about the centre of mass) have Rayleigh quotients of order 1e-15 and Hessian residual norms of order 2e-14, so the near-zero modes are the translational and rotational modes. The 7th eigenvalue is positive and agrees with the preregistered 6.860908 to 1e-6. Eigenvalues were identical on a repeat diagonalisation.

### CCD table and posted structure

- Live table https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html fetched 2026-12-27T17:33:17Z, HTTP 200, sha256 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f. Row N = 138 lists energy -353.530975, point group C1.
- Table minus object = 0.121137900507966979, which is at least 1e-4 and rounds to 0.121138 at six decimal places. This matches the claimed 0.121138 below the table value.
- The URL https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/138 returned HTTP 404. The posted point file is at https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/points/138, HTTP 200, sha256 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29, matching the preregistered posted-file hash. Header energy -353.5309754234. Computed energy -353.530975423400. Published gradient 2-norm 1.296e-03, so the posted file is not itself polished to 1e-10.
- Independent Newton polish of that posted file, finished in Decimal: energy -353.530975473714292540001789702008, gradient 2-norm 2.320e-13. Its Hessian has exactly 6 near-zero modes and 0 negative modes; 7th eigenvalue 3.63777145. Polished posted energy minus object energy = 0.121137426793674439, at least 1e-4, and rounds to 0.121137 at six decimal places. This matches the claimed 0.121137 below the polished posted structure.
- The object and the polished posted structure are different geometries: the L2 distance between their sorted pair-distance lists is 20.43.

### Calibration

Independent float64 energies of ten live posted CCD modified-Dzugutov point files, compared with the header energies:

| N | header | computed | absolute difference |
|---|---|---|---|
| 134 | -343.3860669009 | -343.386066900894 | 6.310e-12 |
| 135 | -345.7254115256 | -345.725411525560 | 4.036e-11 |
| 136 | -347.9975836326 | -347.997583632615 | 1.489e-11 |
| 137 | -350.7664552889 | -350.766455288948 | 4.769e-11 |
| 138 | -353.5309754234 | -353.530975423400 | 2.274e-13 |
| 139 | -356.2861286341 | -356.286128634098 | 1.592e-12 |
| 140 | -359.3147985241 | -359.314798524141 | 4.081e-11 |
| 141 | -362.3617549139 | -362.361754913911 | 1.069e-11 |
| 142 | -365.3791927446 | -365.379192744593 | 6.992e-12 |
| 147 | -379.5635515744 | -379.563551574449 | 4.866e-11 |

Largest difference 4.866e-11, within 1e-6.

## Preregistration timing

- prereg/PREREG.md frozen_utc: 2026-12-27T17:29:43Z
- verify-it-yourself/REPLICATION_RECEIPT_2026-12-27.md replication_start_utc: 2026-12-27T17:30:08Z
- replication_end_utc: 2026-12-27T17:30:23Z

The freeze precedes the replication start by 25 seconds. The receipt's prereg sha256 matches the file in the isolated bundle. The receipt's object sha256 matches object/mDzugutov_138.txt.

## Author checker, inspected only after the independent run

verify-it-yourself/check_mdz138.py sha256 dfd75611d74424dedca8bc118dd7f0cae86f0584debae3aaed24b2c8edf727b1 and verify-it-yourself/run_checks.sh sha256 85116e2d8ece2fefc3d7e198dcabdf9844d2406f1688c9474e2989b8b2b2184e match the hashes frozen in prereg/PREREG.md.

The checker implements the same modified-Dzugutov formula and constants. Running it on object/mDzugutov_138.txt with the live posted file points/138 printed energy -353.652112900508000000, gradient 2-norm 1.0032e-24, 6 near-zero and 0 negative modes at both Hessian steps, 7th eigenvalue 6.860908, table margin 0.121137901, polished posted energy -353.530975473714, polished-posted margin 0.121137427, and PASS, exit code 0. Those figures agree with the independent results.

Discrepancies that do not change the claim:

- The line labelled "energy (40-digit Decimal)" sums the Decimal pair terms with math.fsum and converts the result back through repr. math.fsum accumulates in float64, so that printed energy is not a true 40-digit sum. The independent 50-digit sum is -353.652112900507966979, which still rounds to the claimed -353.652112900508 and differs from it by 3.3e-14.
- A posted-file sha256 mismatch is printed but does not fail the checker. The live posted file used here does match the frozen hash, so this does not affect the comparison.
- An object sha256 mismatch is printed but does not by itself fail the checker; the physics tests still decide. The object hash matches.
- If no posted file is supplied, the posted-polish check is skipped and the checker can still print PASS. The independent polish above supplies that comparison.
- The isolated claim bundle does not contain SHA256SUMS, so verify-it-yourself/run_checks.sh cannot be executed inside this bundle. The checker itself was run directly. This is a bundle-contents limitation, not a mismatch in the object or the claimed values.
- The receipt records that the committed package SHA256SUMS reported how-we-built-it/README.md FAILED because the replication added preregistration files and regenerated the sums on a clean copy. That packaging note is outside the numerical claim and is not contradicted by the isolated files.

No hidden substitution of the potential, constants, object, or claimed energy was found.

## Scope note

The claim under review is a certified local minimum and the two stated margins. It does not claim a global minimum. A brief literature search did not surface a lower modified-Dzugutov N = 138 energy, but this reproduce review did not exhaustively audit the literature clause of the full success criterion.

## Verdict

Every numerical property of the stated claim was re-derived from the saved object and the live CCD definition and files, and matched. The preregistration freeze precedes the replication run, and the object hash matches.

pass: true
