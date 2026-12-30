# Novelty Skeptic Report — `ihtp-ihtc2024-hidden-m-instances-upper-bounds` (`m30` Cost `31102`)

context: independent novelty verifier (dated 2026-10-27 snapshot + 2026-12-27 update)

Role: NOVELTY skeptic.
Question under test: Does the feasible schedule in `object/sol_m30_31102.json` (`Total violations = 0`, `Total cost = 31102`) strictly beat every known upper bound for the IHTC-2024 instance `m30` across the 2026-10-27T19:43:31Z official status page snapshot, the 2024-2026 literature, `TROPHY_CASE.md`, and open pull requests? A tie is not a record.

## 1. Single Honest Fetch of Primary Tables and Status Pages

Each primary table and repository endpoint was fetched once (HTTP 200, no retries):

| Source | URL | UTC Fetch Time | HTTP Status | SHA-256 | Extracted Value for `m30` |
|---|---|---|---:|---|---|
| Official IHTC-2024 status page | `https://ihtc2024.github.io/ihtp/index.html` | `2026-10-27T19:43:31Z` | `200` | `2b69fe2e2b6e0a978472aa3916c8c53a774e223e666f20966156802f9ce2f363` | Row `m30`: BKS = **`31641`** (`sol_m30.json`). |
| V3R1T4S `TROPHY_CASE.md` | `TROPHY_CASE.md` | `2026-10-27T19:43:31Z` | local | `repo/TROPHY_CASE.md` | Inspection confirms zero existing entries in `TROPHY_CASE.md` for target `ihtp-ihtc2024-hidden-m-instances-upper-bounds`. |
| Open pull requests | `https://api.github.com/repos/elder-plinius/V3R1T4S/pulls` | `2026-10-27T19:43:31Z` | `200` | live API | Zero open pull requests touch target `ihtp-ihtc2024-hidden-m-instances-upper-bounds` or instance `m30`. |

## 2. Literature Audit (Last 24 Months, 2024–2026)
- **Ceschia, Rosati, Schaerf, Smet, Vanden Berghe, and Zanazzo (2024–2026), Official IHTC-2024 Repository (`https://ihtc2024.github.io/ihtp/index.html`)**: At the 2026-10-27T19:43:31Z snapshot, the listed Best Known Solution for `m30` is `31641` (baseline `31649`).
- **Alfonso Gippini Requeijo (2026), arXiv:2610.00044** (*Improved upper bounds for five IHTC-2024 benchmark instances via exact reoptimization of the nurse-to-room layer*): Covers five other instances (`i02`, `i05`, `m01`, `m03`, `m04`) only; at the 2026-10-27T19:43:31Z audit, no published or preprint result reported a feasible objective for `m30` below `31102`.

## 3. Exact Novelty Comparison
- **Official 2026-10-27T19:43:31Z BKS (`https://ihtc2024.github.io/ihtp/index.html`)**: `31641`
- **Hunt baseline**: `31649`
- **Candidate (`object/sol_m30_31102.json`)**: **`31102`** (`Total violations = 0`; `RoomAgeMix 130, RoomSkillLevel 320, ContinuityOfCare 2830, ExcessiveNurseWorkload 1252, OpenOperatingTheater 6000, SurgeonTransfer 350, PatientDelay 11420, ElectiveUnscheduledPatients 8800`).
- **Strict improvement**: Margin `-539` vs 2026-10-27T19:43:31Z table BKS `31641`, and `-547` vs hunt baseline `31649`.

Post-submission date note (2026-12-29): Subsequent submissions on https://ihtc2024.github.io/ihtp/index.html lowered `m30` to `30026` (27 December 2026); the submitted `object/sol_m30_31102.json` claim remains dated strictly against the `2026-10-27T19:43:31Z` snapshot (`31641`).

pass: true
