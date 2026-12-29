# IHTC-2024 Instance `m21` Feasible Schedule with Objective `24934` (Was `25157` in Benchmark 2026-10-27 Table; `-223` Improvement)

## What
A feasible solution JSON file in object/sol_m21_24934.json for the IHTC-2024 competition instance m21 achieves Total violations = 0 across all 9 hard constraint categories and Total cost = 24934 (RoomAgeMix 49, RoomSkillLevel 1930, ContinuityOfCare 1375, ExcessiveNurseWorkload 385, OpenOperatingTheater 2200, SurgeonTransfer 40, PatientDelay 11955, ElectiveUnscheduledPatients 7000), verified by the official IHTP_Validator specification, strictly below the October 27, 2026 table upper bound of 25157 listed on https://ihtc2024.github.io/ihtp/index.html (snapshot 2026-10-27T15:11:07Z) by 223 points.

## Check It Yourself
Run from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output line: `PASS` (verifies in < 0.5 seconds on a standard CPU using the standalone Python 3 standard library port of `IHTP_Validator.cc`, automatically caching the official `m21.json` instance archive from `https://ihtc2024.github.io/assets/files/`).

## Compared To
All comparisons are against the official IHTC-2024 benchmark status table at `https://ihtc2024.github.io/ihtp/index.html` fetched on `2026-10-27T15:11:07Z` (HTTP `200`, SHA-256 `2b69fe2e2b6e0a978472aa3916c8c53a774e223e666f20966156802f9ce2f363`, recorded in `the-record-we-beat/record.md`):

| Instance | 2026-10-27 Table BKS | Our Objective (`object/sol_m21_24934.json`) | Margin vs 2026-10-27 BKS | Hard Violations |
|:---:|---:|---:|---:|:---:|
| **`m21`** | `25157` | **`24934`** | **`-223`** | **`0`** |

### Soft-Cost Penalty Breakdown (`m21`)
- `RoomAgeMix`: 49
- `RoomSkillLevel`: 1930
- `ContinuityOfCare`: 1375
- `ExcessiveNurseWorkload`: 385
- `OpenOperatingTheater`: 2200
- `SurgeonTransfer`: 40
- `PatientDelay`: 11955
- `ElectiveUnscheduledPatients`: 7000
- **Total violations = 0**, **Total cost = 24934**

## Not Claimed
- Historical snapshot note: this improvement is strictly dated against the 2026-10-27T15:11:07Z IHTC-2024 table snapshot (`25157`); subsequent submissions on https://ihtc2024.github.io/ihtp/index.html lowered `m21` to `24184 (27/12/2026; 24189 reported earlier)` by Ahmad Mahir Othman.
- We do not claim a mathematical proof of optimality (lower bound) for `m21`; `24934` is a certified feasible upper bound with zero hard-constraint violations.
- Per `kit/SUBMIT.md`, third-party benchmark instance input files are not bundled directly in the package; `verify-it-yourself/check_ihtp.py` retrieves the official archive on demand.

## Credits
- Contributor: `zerbytheboss` (GitHub account `HindsightWise` operated by `zerbytheboss`).
- S. Ceschia, R. M. Rosati, A. Schaerf, P. Smet, G. Vanden Berghe, and E. Zanazzo (IHTC-2024 Organizers, https://ihtc2024.github.io/) for the problem formulation, benchmark instances, and reference C++ validator.
- A. Gippini Requeijo (arXiv:2610.00044, "Improved upper bounds for five IHTC-2024 benchmark instances via exact reoptimization of the nurse-to-room layer", covering instances `i02`, `i05`, `m01`, `m03`, and `m04`) for related IHTC-2024 nurse-to-room reoptimization work.
