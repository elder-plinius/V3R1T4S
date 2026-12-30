# IHTC-2024 Instance `m29` Feasible Schedule with Objective `47253` (Was `48079` in 2026-10-27 Benchmark Table; `-826` Improvement)

## What
A feasible solution JSON file in object/sol_m29_47253.json for the IHTC-2024 competition instance m29 achieves Total violations = 0 across all 9 hard constraint categories and Total cost = 47253 (RoomAgeMix 55, RoomSkillLevel 1090, ContinuityOfCare 2453, ExcessiveNurseWorkload 80, OpenOperatingTheater 3600, SurgeonTransfer 120, PatientDelay 7305, ElectiveUnscheduledPatients 32550), verified by the official IHTP_Validator specification, strictly below the October 27, 2026 table upper bound of 48079 listed on https://ihtc2024.github.io/ihtp/index.html (snapshot 2026-10-27T19:43:31Z) by 826 points (and strictly below initial table baseline 48082 by 829 points).

## Check It Yourself
Run from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output line: `PASS` (verifies in < 0.5 seconds on a standard CPU using the standalone Python 3 standard library port of `IHTP_Validator.cc`, automatically caching the official `m29.json` instance archive from `https://ihtc2024.github.io/assets/files/`).

## Compared To
All comparisons are against the official IHTC-2024 benchmark status table at `https://ihtc2024.github.io/ihtp/index.html` fetched on `2026-10-27T19:43:31Z` (HTTP `200`, SHA-256 `2b69fe2e2b6e0a978472aa3916c8c53a774e223e666f20966156802f9ce2f363`, recorded in `the-record-we-beat/record.md`):

| Instance | Official Table Baseline | 2026-10-27 Table BKS | Our Objective (`object/sol_m29_47253.json`) | Margin vs Baseline | Margin vs 2026-10-27 BKS | Hard Violations |
|:---:|---:|---:|---:|---:|---:|:---:|
| **`m29`** | `48082` | `48079` | **`47253`** | **`-829`** | **`-826`** | **`0`** |

### Soft-Cost Penalty Breakdown (`m29`)
- `RoomAgeMix`: 55
- `RoomSkillLevel`: 1090
- `ContinuityOfCare`: 2453
- `ExcessiveNurseWorkload`: 80
- `OpenOperatingTheater`: 3600
- `SurgeonTransfer`: 120
- `PatientDelay`: 7305
- `ElectiveUnscheduledPatients`: 32550
- **Total violations = 0**, **Total cost = 47253**

## Not Claimed
- Historical snapshot note: this improvement is strictly dated against the 2026-10-27T19:43:31Z IHTC-2024 table snapshot (`48079`); subsequent submissions on https://ihtc2024.github.io/ihtp/index.html lowered `m29` to `46131` (27 December 2026).
- We do not claim a mathematical proof of optimality (lower bound) for `m29`; `47253` is a certified feasible upper bound with zero hard-constraint violations.
- Per `kit/SUBMIT.md`, third-party benchmark instance input files are not bundled directly in the package; `verify-it-yourself/check_ihtp.py` retrieves the official archive on demand.

## Credits
- Contributor: `zerbytheboss` (GitHub account `HindsightWise` operated by `zerbytheboss`).
- S. Ceschia, R. M. Rosati, A. Schaerf, P. Smet, G. Vanden Berghe, and E. Zanazzo (IHTC-2024 Organizers, https://ihtc2024.github.io/ihtp/index.html) for the problem formulation, benchmark instances, and reference C++ validator.
- Alfonso Gippini Requeijo (`https://arxiv.org/abs/2610.00044`, *Improved upper bounds for five IHTC-2024 benchmark instances via exact reoptimization of the nurse-to-room layer*, covering `i02`, `i05`, `m01`, `m03`, and `m04` only; does not cover `m29`).
