# IHTC-2024 Instance `m30` Feasible Schedule with Objective `31102` (Was `31641` in 2026-10-27 Benchmark Table; `-539` Improvement)

## What
A feasible solution JSON file in object/sol_m30_31102.json for the IHTC-2024 competition instance m30 achieves Total violations = 0 across all 9 hard constraint categories and Total cost = 31102 (RoomAgeMix 130, RoomSkillLevel 320, ContinuityOfCare 2830, ExcessiveNurseWorkload 1252, OpenOperatingTheater 6000, SurgeonTransfer 350, PatientDelay 11420, ElectiveUnscheduledPatients 8800), verified by the official IHTP_Validator specification, strictly below the October 27, 2026 table upper bound of 31641 listed on https://ihtc2024.github.io/ihtp/index.html (snapshot 2026-10-27T19:43:31Z) by 539 points (and strictly below initial table baseline 31649 by 547 points).

## Check It Yourself
Run from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output line: `PASS` (verifies in < 0.5 seconds on a standard CPU using the standalone Python 3 standard library port of `IHTP_Validator.cc`, automatically caching the official `m30.json` instance archive from `https://ihtc2024.github.io/assets/files/`).

## Compared To
All comparisons are against the official IHTC-2024 benchmark status table at `https://ihtc2024.github.io/ihtp/index.html` fetched on `2026-10-27T19:43:31Z` (HTTP `200`, SHA-256 `2b69fe2e2b6e0a978472aa3916c8c53a774e223e666f20966156802f9ce2f363`, recorded in `the-record-we-beat/record.md`):

| Instance | Official Table Baseline | 2026-10-27 Table BKS | Our Objective (`object/sol_m30_31102.json`) | Margin vs Baseline | Margin vs 2026-10-27 BKS | Hard Violations |
|:---:|---:|---:|---:|---:|---:|:---:|
| **`m30`** | `31649` | `31641` | **`31102`** | **`-547`** | **`-539`** | **`0`** |

### Soft-Cost Penalty Breakdown (`m30`)
- `RoomAgeMix`: 130
- `RoomSkillLevel`: 320
- `ContinuityOfCare`: 2830
- `ExcessiveNurseWorkload`: 1252
- `OpenOperatingTheater`: 6000
- `SurgeonTransfer`: 350
- `PatientDelay`: 11420
- `ElectiveUnscheduledPatients`: 8800
- **Total violations = 0**, **Total cost = 31102**

## Not Claimed
- Historical snapshot note: this improvement is strictly dated against the 2026-10-27T19:43:31Z IHTC-2024 table snapshot (`31641`); subsequent submissions on https://ihtc2024.github.io/ihtp/index.html lowered `m30` to `30026` (27 December 2026).
- We do not claim a mathematical proof of optimality (lower bound) for `m30`; `31102` is a certified feasible upper bound with zero hard-constraint violations.
- Per `kit/SUBMIT.md`, third-party benchmark instance input files are not bundled directly in the package; `verify-it-yourself/check_ihtp.py` retrieves the official archive on demand.

## Credits
- Contributor: `zerbytheboss` (GitHub account `HindsightWise` operated by `zerbytheboss`).
- S. Ceschia, R. M. Rosati, A. Schaerf, P. Smet, G. Vanden Berghe, and E. Zanazzo (IHTC-2024 Organizers, https://ihtc2024.github.io/ihtp/index.html) for the problem formulation, benchmark instances, and reference C++ validator.
- Alfonso Gippini Requeijo (`https://arxiv.org/abs/2610.00044`, *Improved upper bounds for five IHTC-2024 benchmark instances via exact reoptimization of the nurse-to-room layer*, covering `i02`, `i05`, `m01`, `m03`, and `m04` only; does not cover `m30`).
