# Criterion review: modified-Dzugutov N = 138 (PR 1512)

context: run in a fresh independent subagent session on 2026-12-27 with access only to the isolated claim bundle and the criterion task.
role: criterion
target: ccd-dzugutov-zetterling-polytetrahedral-clusters
cell: modified Dzugutov (mDzugutov), N = 138
object: object/mDzugutov_138.txt (sha256 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1)

## Claim under review

object/mDzugutov_138.txt is a certified local minimum of the modified Dzugutov potential with energy -353.652112900508, 0.121138 below the CCD table value -353.530975 and 0.121137 below the polished posted CCD N = 138 structure; it is not claimed to be a global minimum.

## Success criterion, quoted literally from PROBLEM_SPEC.md

> Success means coordinates for N particles such that E* under the exact pair potential of that table (Dzugutov 1992 form with the published constants, the modified form, or Z1/Z2; calibrated by reproducing ten posted point-file energies to 1e-6) is STRICTLY LOWER (direction: min) by at least 1e-4 than the live table energy for (potential, N) re-fetched immediately before claiming, AND than any value found by an arXiv/Google Scholar search for that potential's clusters; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 in reduced units, then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted point file gives an energy at least 1e-4 higher.

## Partial-win clauses, quoted literally from PROBLEM_SPEC.md

> - **p1:** A certified improvement for the modified-Dzugutov potential at N in 101..250 (the largest, least-revisited range) counts as the primary realistic win; report it with the structural motif (icosahedral network type).
> - **p2:** Audit: any posted point file whose energy is not reproduced to 1e-6 or that polishes lower by > 1e-4.

## Independent checks performed in this session

- Object identity: sha256 of object/mDzugutov_138.txt equals 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1; 138 lines, each with 3 numeric fields.
- Frozen checker hashes match prereg/PREREG.md: verify-it-yourself/check_mdz138.py dfd75611d74424dedca8bc118dd7f0cae86f0584debae3aaed24b2c8edf727b1; verify-it-yourself/run_checks.sh 85116e2d8ece2fefc3d7e198dcabdf9844d2406f1688c9474e2989b8b2b2184e. prereg/PREREG.md sha256 9d35508cb70d0e83fb42a2a0ba26e4cc7a3c30a885ea713b9200e9dd910be07e matches the hash recorded in the replication receipt.
- Ran verify-it-yourself/check_mdz138.py on a copy of the object: energy (40-digit Decimal) -353.652112900508000000; gradient 2-norm 1.0032e-24 (max-norm 2.6198e-25); Hessian 414x414 at step 1e-5: 6 near-zero modes, 0 negative, 7th eigenvalue 6.860908; step 1e-4: 6 near-zero, 0 negative; minimum interatomic distance 1.006270; 1 connected component; table margin 0.121137901; PASS, exit 0.
- Eigenvalue detail: the six rigid-body modes lie between -1.4e-09 and 5.6e-12 at step 1e-5 (between -1.4e-07 and 4.3e-13 at step 1e-4), all inside the criterion's |lambda| < 1e-6 near-zero band; the smallest vibrational eigenvalue is 6.860908, so there is no negative mode.
- Live CCD modified-Dzugutov table re-fetched 2026-12-27 (UTC): HTTP 200, sha256 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f (same as the receipt), row N = 138 energy -353.530975, point group C1.
- Posted CCD point file mDzugutov/points/138 re-fetched: sha256 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29 (matches the preregistered baseline). Checker with this file: posted as published E = -353.530975423400; polished (numpy L-BFGS) E = -353.530975473714, gradient 2-norm 1.878e-09; above the object by 0.121137427; PASS, exit 0.
- Calibration: checker numpy energy vs header energy of ten posted CCD mDzugutov files N = 134, 135, 136, 137, 138, 139, 140, 141, 142, 147; largest difference 4.843e-11, within 1e-6.
- Potential constants: the CCD potential definition page lists modified Dzugutov A = 3.00, B = 2.109, a = 1.65, b = 1.94, c = 0.52, d = 0.55, m = 4, and original Dzugutov A = 5.82, B = 1.280, a = 1.87, b = 1.94, c = 1.10, d = 0.27, m = 16. The checker uses the modified constants, and the calibration confirms the match to the modified table.
- Literature check (criterion clause "than any value found by an arXiv/Google Scholar search"): web and Zenodo searches for later modified-Dzugutov improvements found Zenodo 10.5281/zenodo.23775350 (Olivier, 2026-10-29; mDz 74, 134, 177, 186), Zenodo 10.5281/zenodo.24760235 (Nguyen, 2026-12-02; 42 mDz sizes, including 137 and 142 but no 138 in minima.csv or xyz/), and Zenodo 10.5281/zenodo.25502317 (Faafiti, 2026-12-21; N = 74, 97, 98, 99, 103, 134, 177, 188, 241). None reports an N = 138 modified-Dzugutov structure. The live table is unchanged since 2024-07-25.

## Hidden quantifiers, stretched definitions, conventions

- Global optimality: the criterion asks for a certified local minimum below the table and literature values; it does not require a proof of global optimality. The claim explicitly disclaims global optimality, so no quantifier is stretched.
- "0.121138" below the table is 0.121137901 rounded to six decimals; "0.121137" below the polished posted structure is 0.121137427 rounded to six decimals. Both are far above the 1e-4 threshold.
- "polish in float128 or mpmath (30 digits)": the object is evaluated directly at 40-digit Decimal precision and is already stationary (gradient 2-norm 1.0032e-24), which is stronger than the stated polishing requirement.
- Potential convention: modified, not original, Dzugutov constants are used, and the comparison is against the modified-Dzugutov table, so the trap of comparing across the two potentials is avoided.
- Distinct basin: the polished posted structure stays at about -353.530975, so the object is not the posted minimum polished further.
- p2 does not apply: the posted N = 138 file is reproduced to 2.8e-13 and polishes lower by only about 5e-11.

## Null models and negative controls

The preregistration states: "null_test: not needed because this replication checks one explicit, fixed object with a deterministic checker against a table value; it is not a search, key, period, language or 'beats chance' claim, so a 400-control statistical null test does not apply." This rationale is adequate for a deterministic certificate of one fixed object. The preregistered deterministic negative controls NC1 (integrity tamper), NC2 (physics tamper), NC3 (posted CCD structure substituted) and NC4 (truncated object) are each recorded in verify-it-yourself/REPLICATION_RECEIPT_2026-12-27.md as rejected with exit code 1 and the expected FAIL reasons, and the untouched copy still passed afterwards. NC3 in particular shows the checker rejects the baseline structure.

## Prospective preregistration compliance

prereg/PREREG.md records frozen_utc 2026-12-27T17:29:43Z, and its file time is 2026-12-27 10:29:43 MT, which is 17:29:43 UTC. The replication receipt records replication_start_utc 2026-12-27T17:30:08Z and end 2026-12-27T17:30:23Z, so the freeze precedes the run by 25 s. The preregistration fixes the object, checker and baseline hashes, exact thresholds (energy within 1e-9, gradient < 1e-10, exactly 6 near-zero and 0 negative Hessian modes, margins >= 1e-4, calibration within 1e-6), and the null-test rationale. It states that the 2026-12-18 discovery had no preregistration, keeps that disclosure, and keeps the discovery date 2026-12-18 distinct from the replication date 2026-12-27. The receipt refers to the preregistration as how-we-built-it/PREREG.md while the bundle stores it as prereg/PREREG.md; the sha256 is identical, so this is a path label difference only. All preregistered items are recorded as met, and this session's independent reruns agree.

## Decision

Every clause of the full success criterion is met for the modified-Dzugutov N = 138 cell: exact modified potential with ten-file calibration, energy lower than the live table by 0.121137901 and lower than any later public value found (none found for N = 138), certified local minimum at 40-digit precision with exactly 6 near-zero Hessian modes and no negative mode, and the polished posted structure higher by 0.121137427. p1 describes the same certified improvement for N in 101..250 and is subsumed by the full criterion here; the isolated bundle does not contain a structural-motif report, which p1 asks for, but the full criterion does not require one. Recommended status: CONFIRMED_SOLUTION.

confirmed_scope: object/mDzugutov_138.txt is a certified local minimum of the modified Dzugutov potential with 40-digit energy -353.652112900508, 40-digit gradient 2-norm 1.0032e-24 and exactly 6 near-zero Hessian modes with no negative mode, lying 0.121137901 below the live CCD modified-Dzugutov table value -353.530975 for N = 138 and 0.121137427 below the polished posted CCD N = 138 structure, with no claim of global optimality.

recommended_status: CONFIRMED_SOLUTION

pass: true
