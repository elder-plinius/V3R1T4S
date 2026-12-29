# Skeptic: CRITERION
context: fresh isolated subagent launched by the coordinator with no prior conversation; criterion checked directly against the target file
date: 2026-12-28

## Exact criteria from known-unknowns/packings-physics/ccd-kob-andersen-crystal-ground-states.md

Partial win:

> - **p1:** A periodic cell with any N from 321 to 5,000 and exactly N_A = 4 N_B whose relaxed E/N, under the same potential and relaxation rules, is below -7.501546 (the lowest value hosted for any size) by at least 1e-3, reported with its N. Phase-separated fcc-A/CsCl-AB arrangements approach about -7.585 as N grows, so this locates the cell size at which coexistence first wins.

Full solution:

> Success means a periodic cell (lattice vectors and Cartesian coordinates to at least 12 significant digits, with A/B labels) containing exactly N = 60 atoms (48 A + 12 B) or N = 320 atoms (256 A + 64 B). The checker computes its potential energy per atom E/N as a full lattice sum (all periodic images within the cutoff, never minimum-image) of phi_ab(r) = 4 eps_ab [(sigma_ab/r)^12 - (sigma_ab/r)^6] + 4 eps_ab [6 (sigma_ab/rc)^12 - 3 (sigma_ab/rc)^6] (r/rc)^2 - 4 eps_ab [7 (sigma_ab/rc)^12 - 4 (sigma_ab/rc)^6] for r < rc = 2.5 sigma_ab, and zero beyond, with the KA parameters. After the checker's variable-cell relaxation to residual forces below 1e-8 and stress below 1e-7 (reduced units), E/N must be STRICTLY LOWER (direction: min) by at least 1e-4 than the checker's re-evaluation of the CCD-hosted structure for that N, re-fetched immediately before claiming (-7.490330 for N = 60 and -7.501546 for N = 320 on 2026-10-28). The target pressure is zero, so enthalpy equals energy and cell shape and volume are free. A literature search must find no lower published value for the same N, potential and truncation, and the search is reported with the claim.

The supplied summary (321 <= N <= 5000, exact N_A = 4 N_B, E/N <= -7.502546) is consistent with p1, but omits the inherited periodic-cell, precision, potential, full-lattice-sum and relaxation requirements, which are checked below. The target's checking procedure is: parse the cell, assert the composition, compute E/N by a float64 lattice sum (re-checked in mpmath at 30 digits for the final value), compute forces and the virial stress, and re-run a variable-cell FIRE/BFGS relaxation; calibrate on the three hosted files to within 1e-5.

## Condition-by-condition check

Independent measurements were made with a separately written NumPy/Decimal script (not derived from the package verifiers). NUMERICAL.

| Condition | Requirement | Measured on the witness | Result |
|---|---|---|---|
| Witness identity | SHA-256 3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349 | 3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349 | pass |
| File format | Periodic cell with lattice vectors, Cartesian coordinates and A/B labels; no mandatory filename or extension beyond this | ASCII, 724 lines: N, two lines encoding the lower-triangular lattice in the CCD convention (dxx dyx dyy; dzx dzy dzz), one energy comment, then 720 lines of x y z and A or B; all values finite | pass |
| Precision | At least 12 significant digits | All 6 lattice entries have 17 significant digits; all 2160 Cartesian coordinates have 14 to 17 | pass |
| Periodic box | Three linearly independent lattice vectors; free shape and volume | Lattice lengths 3.12370955, 3.12370955 and 58.85004754; volume 574.23295000 > 0; number density 1.25384654 | pass |
| Size | 321 <= N <= 5000, reported with its N | N = 720; reported in README.md and INDEX.csv | pass |
| Composition | Exactly N_A = 4 N_B | 576 A + 144 B; 4 x 144 = 576 | pass |
| Potential and cutoff | KA parameters; Stoddard-Ford quadratic smoothing; rc = 2.5 sigma_ab | Recomputed from the target formula with sigma_AA = 1, sigma_AB = 0.8, sigma_BB = 0.88, eps_AA = 1, eps_AB = 1.5, eps_BB = 0.5; minimum distance 0.833694 | pass |
| Full lattice sum | All periodic images within the cutoff, never minimum-image | Enumerated every image offset in [-2, 2]^3 after wrapping, a provably sufficient range for this cell; 55054 ordered interacting pairs (27527 unordered) | pass |
| Calibration | Reproduce -7.490330, -7.428094 and -7.501546 within 1e-5 | -7.490329824909371, -7.428094489521273 and -7.501545990872271; largest difference 4.895e-7 | pass |
| Energy | float64, rechecked at 30 digits | float64 E/N = -7.515428084742739; 30-digit Decimal E/N = -7.51542808474273973256550588458; difference 7.33e-16 | pass |
| Energy threshold | Below -7.501546 by at least 1e-3, i.e. E/N <= -7.502546 | Margin 0.013882084742739 below -7.501546; 0.013882093870468 below the re-evaluated BLJ320; 0.012882084742739 below the p1 threshold | pass |
| Residual forces | Below 1e-8 | Maximum force norm 7.4025e-12 in float64; 3.446192e-12 in 30-digit Decimal | pass |
| Stress and zero pressure | Stress below 1e-7; zero pressure | Maximum absolute virial stress 1.8020e-14 in float64; 7.463968e-15 in 30-digit Decimal | pass |

The witness already satisfies both relaxation tolerances by a wide margin, so it is already a relaxed zero-pressure cell. I did not rerun a separate FIRE/BFGS relaxation; the package verifiers likewise evaluate the supplied cell's residuals rather than rerunning a relaxation. This does not affect the result because the measured residuals meet the target tolerances directly. The literature-novelty condition is left to the NOVELTY skeptic; this review used the baseline copies stored in the package and did not re-fetch the live table.

## Package checker

Ran `sh verify-it-yourself/run_checks.sh` once. It exited 0 after 49.769 s and ended with `PASS`. All 27 listed checksums matched, all three baselines calibrated in both verifiers, both verifiers accepted the witness, and negative controls NC1 through NC6 were rejected. NUMERICAL.

## RULES.md compliance

- One claim per object: INDEX.csv has one data row, and object/ contains only BLJ_720_p1_record.ascii. The pre-polished structure under how-we-built-it/src/ is documented as an intermediate, and baselines/ holds comparison data.
- Witness location: the claimed witness is object/BLJ_720_p1_record.ascii.
- Preregistration: how-we-built-it/PREREG.md is titled prospective and dated 2026-12-28; it freezes the potential, full and partial criteria, and stationarity thresholds. Its SHA-256 is 67ea218acbc25b57da5dba6cee9492d23291f061cc13d885aa1c333cc718b326. The packaged copies share the same modification time from packaging, and the preregistration itself gives only a date. For chronology only, I checked the original run files: the byte-identical original PREREG.md was written on 2026-12-28 at 15:40:15 MST, before the first candidate object at 15:42:48 MST and the final witness at 15:52:49 MST.
- Disclosure: README.md states "Author: jawfish5-gif, with AI assistance from Grok Bot (Newton)" at the top and in Credits. The target is an open target, not commit-only.
- Scope: README.md labels the claim partial win p1 and explicitly disclaims a full win, any improvement at N = 60 or N = 320, global minimality, and any statement about the size at which phase coexistence first wins. No prohibited upgrade wording was found. N = 720 is neither 60 nor 320, so this is not the full solution.
- Credits: the README names and links the sources of the model, the earlier crystals and the Cambridge Cluster Database.
- Minor packaging notes, none affecting the p1 criterion: how-we-built-it/PREREG.md and how-we-built-it/src/fd_test.c contain absolute workspace paths (no username); PREREG.md has no null_test declaration, which kit/check_run.py requires for a run-directory preregistration; SUBMIT.md asks how-we-built-it/ to include exact commands, and that folder gives only one polish command; SUBMIT.md says no third-party datasets should be copied in, while the package includes three small CCD baseline files for offline calibration; README.md labels its main numerical claim NUMERICAL but does not separately label every other claim.
- Pre-panel state: README.md still contains a proposed scope and must be updated to the final confirmed_scope after the gate; SHA256SUMS will need to include the panel files. I changed neither.

status: CONFIRMED_PARTIAL
confirmed_scope: The periodic cell in object/BLJ_720_p1_record.ascii contains N = 720 atoms (576 A + 144 B) and is a zero-pressure stationary state of the Kob-Andersen potential with Stoddard-Ford smoothing at 2.5 sigma_ab, with full-lattice-sum energy E/N = -7.515428084743 eps_AA per atom, which is 0.013882 eps_AA per atom below the lowest Cambridge Cluster Database value of -7.501546 (BLJ320), constituting partial win p1.
pass: true
