# IHTC-2024 Instance `m27` Feasible Schedule with Objective `27527` (Was `28013` in Benchmark 2026-10-27 Table; `-486` Improvement)

## What
A feasible solution JSON file in object/sol_m27_27527.json for the IHTC-2024 competition instance m27 achieves Total violations = 0 across all 9 hard constraint categories and Total cost = 27527 (RoomAgeMix 335, RoomSkillLevel 1915, ContinuityOfCare 6020, ExcessiveNurseWorkload 90, OpenOperatingTheater 1680, SurgeonTransfer 12, PatientDelay 3825, ElectiveUnscheduledPatients 13650), verified by the official IHTP_Validator specification, strictly below the October 27, 2026 table upper bound of 28013 listed on https://ihtc2024.github.io/ihtp/index.html (snapshot 2026-10-27T15:11:07Z) by 486 points.

## Check It Yourself
Run from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output line: `PASS` (verifies in < 0.5 seconds on a standard CPU using the standalone Python 3 standard library port of `IHTP_Validator.cc`, automatically caching the official `m27.json` instance archive from `https://ihtc2024.github.io/assets/files/`).

## Compared To
All comparisons are against the official IHTC-2024 benchmark status table at `https://ihtc2024.github.io/ihtp/index.html` fetched on `2026-10-27T15:11:07Z` (HTTP `200`, SHA-256 `2b69fe2e2b6e0a978472aa3916c8c53a774e223e666f20966156802f9ce2f363`, recorded in `the-record-we-beat/record.md`):

| Instance | 2026-10-27 Table BKS | Our Objective (`object/sol_m27_27527.json`) | Margin vs 2026-10-27 BKS | Hard Violations |
|:---:|---:|---:|---:|:---:|
| **`m27`** | `28013` | **`27527`** | **`-486`** | **`0`** |

### Soft-Cost Penalty Breakdown (`m27`)
- `RoomAgeMix`: 335
- `RoomSkillLevel`: 1915
- `ContinuityOfCare`: 6020
- `ExcessiveNurseWorkload`: 90
- `OpenOperatingTheater`: 1680
- `SurgeonTransfer`: 12
- `PatientDelay`: 3825
- `ElectiveUnscheduledPatients`: 13650
- **Total violations = 0**, **Total cost = 27527**

## Not Claimed
- Historical snapshot note: this improvement is strictly dated against the 2026-10-27T15:11:07Z IHTC-2024 table snapshot (`28013`); subsequent submissions on https://ihtc2024.github.io/ihtp/index.html lowered `m27` to `26134 (27/12/2026; 26135 reported earlier)` by Ahmad Mahir Othman.
- We do not claim a mathematical proof of optimality (lower bound) for `m27`; `27527` is a certified feasible upper bound with zero hard-constraint violations.
- Per `kit/SUBMIT.md`, third-party benchmark instance input files are not bundled directly in the package; `verify-it-yourself/check_ihtp.py` retrieves the official archive on demand.

## Credits
- Contributor: `zerbytheboss` (GitHub account `HindsightWise` operated by `zerbytheboss`).
- S. Ceschia, R. M. Rosati, A. Schaerf, P. Smet, G. Vanden Berghe, and E. Zanazzo (IHTC-2024 Organizers, https://ihtc2024.github.io/) for the problem formulation, benchmark instances, and reference C++ validator.
- A. Gippini Requeijo (arXiv:2610.00044, "Improved upper bounds for five IHTC-2024 benchmark instances via exact reoptimization of the nurse-to-room layer", covering instances `i02`, `i05`, `m01`, `m03`, and `m04`) for related IHTC-2024 nurse-to-room reoptimization work.
