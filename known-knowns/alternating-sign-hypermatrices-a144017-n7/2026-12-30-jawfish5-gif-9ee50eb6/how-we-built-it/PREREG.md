# Pre-Registration: alternating-sign-hypermatrices-a144017-n7

- **Date:** 2026-12-30 (America/Denver, MST)
- **Target:** `alternating-sign-hypermatrices-a144017-n7`
- **Owner / Author:** jawfish5-gif, with AI assistance from Grok Bot (Newton)
- **Spec:** `known-unknowns/recreational-math/alternating-sign-hypermatrices-a144017-n7.md`

## Live Novelty Status (checked 2026-12-30 ~09:47 MST)
- **OEIS A144017** (https://oeis.org/A144017): `a(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360`. Last modified 2026-02-11 (Ludovic Schwob). `b144017.txt` ends at `n=6`. No pending drafts at `https://oeis.org/draft/A144017`. `a(7)` is open.
- **OEIS A389236** (https://oeis.org/A389236): `a(1..5) = 1, 2, 14, 920, 848320`. Last modified 2025-10-01 (Ludovic Schwob). `b389236.txt` ends at `n=5`. No pending drafts at `https://oeis.org/draft/A389236`. `a(6)` is open.
- **V3R1T4S PRs:** 0 open or closed PRs matching `144017`, `389236`, or `hypermatrices`.
- **Literature (arXiv / GitHub / Zenodo):** No published values found for `A144017(7)` or `A389236(6)`.

## Priority and Scope
1. **Partial win p1 (priority):** Exact integer **A389236(6)** — number of alternating sign hypermatrix (ASHM) Latin-like squares of order 6.
   - Note: The delegation prompt listed A144017(6) as p1, but A144017(6) = 27729279360 is already published on OEIS (Feb 11, 2026) and the spec defines **p1 = A389236(6)** and **main = A144017(7)**.
2. **Main win (secondary if p1 completes or is infeasible):** Exact integer **A144017(7)** — number of 7×7×7 ASHMs.

## Acceptance Criteria
- **Calibration:** Every counting program must reproduce all known OEIS terms exactly before trusting a new term:
  - For A389236: `a(1..5) = 1, 2, 14, 920, 848320`.
  - For A144017: `a(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360`.
- **Independent reproduction:** Any claimed new term must be produced identically by at least **two independent implementations** using distinct algorithms or structural decompositions (e.g., direct enumeration/collision decomposition vs. independent solver/symmetry-orbit verification or distinct layer ordering/CRT primes).
- **Live re-check:** Re-fetch OEIS DATA immediately before finalizing any claim.

## Resource & Stop Rules
- Hard stop: 10:50 AM MST (2026-12-30).
- Compute limits: at most 3 threads, `nice -n 10`, under 8 GB RAM, on the box only.
- Feasibility gate: Calibrate on known terms and estimate full runtime and memory before committing to an n=6 (A389236) or n=7 (A144017) full run. If projected cost exceeds the time or memory budget, report the exact measured scaling and blocker cleanly.
