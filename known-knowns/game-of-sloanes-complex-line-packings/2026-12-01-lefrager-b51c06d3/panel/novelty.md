# Novelty skeptic: game-of-sloanes-complex-line-packings, cell (7, 31)

context: claude-code Agent subagent

Object: `object/7x31_lfrg.txt`, sha256 `b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f`.
The coherence from its decimal strings, with each vector normalised and computed by the package checker
(`decimal`, 80 digits), is `0.348508968851422212342135746680`. 325 pairs are within 1e-8 of mu.

## 1. Live table (one plain request, no retry)

- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md
- Time: 2026-12-01T20:36:10Z, HTTP 200, client User-Agent `V3R1T4S-research-bot (honest client)`.
- sha256 of the saved copy: `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`. This is identical to
  the claim's snapshot taken at 20:08:52Z, so the table has not changed since.
- Row (7, 31): Best Coherence `0.34941560`, lower bound `0.33806170`, creator jrr. The notes column is empty, so the
  row is not marked optimal.
- Neighbouring rows: (7, 30) `0.34639121` (hlc), (7, 32) `0.35229897` (jrr), (6, 31) `0.37267800` (etf, optimal).
- The object is 9.07e-04 below the table value and above the lower bound.

## 2. Published packings for (7, 31) and how far apart they are

I downloaded each file myself and computed its coherence with the package checker on that file:

| file | where | sha256 (prefix) | coherence |
|---|---|---|---|
| 7x31_bmea.txt | elder-plinius/V3R1T4S PR #1184 (open, last commit 2026-11-19) | accf82a6 | 0.348509313852159918932 |
| 7x31_owhs.txt | gnikylime/GameofSloanes PR #18 (open) | 9722fdc2 | 0.349359418702982094374 |
| 7x31_jrr.txt | table file | 7d0e57f1 | 0.349415604066667732770 |
| 7x31.txt | V3R1T4S PR #1149 working file (claim's figure, not refetched) | e532fbd8 | 0.34942023 |

- The best prior file is 7x31_bmea. The object beats it by 3.450e-07, which is more than the 1e-8 resolution, so
  this is not a tie.
- gnikylime/GameofSloanes PR #22 (opened 2026-12-01T20:12Z by lefrager-lab) contains `SubmittedPackings/7x31_lfrg.txt`.
  That file is byte-identical to the object (same sha256 b51c06d3...) and comes from the same contributor, so it is
  the claimant's own submission and not prior art against this claim.
- I listed the files of every other pull request of gnikylime/GameofSloanes (#11 to #21, open and closed). None of
  them contains a 7x31 file, except #18 (owhs, above).
  - #20 (bmea) has only 7x30 and 7x32 files.
  - The repository has no releases.
  - The upstream main branch has had no commit since 2026-04-28.
- Forks pushed after 2026-11-19:
  - kelvinfkr: only the table's 7x31_jrr.
  - lefrager-lab: the claimant.
- A GitHub code search for files named `7x31` found no other Game of Sloanes packing.
- I checked the branches of TheBenMeadows/V3R1T4S created after 2026-11-19 (2026-11-20 to 2026-12-01). None of them
  adds a game-of-sloanes known-knowns folder.

## 3. This repository

- Pull requests of elder-plinius/V3R1T4S with "sloanes" in the title (35, open/closed/merged): the only (7, 31)
  claim is #1184 (bmea, 0.3485093139). A search for `7x31` in titles and bodies returns only #1184.
- `known-knowns/game-of-sloanes-complex-line-packings/` on main holds only (5, 49) and (3, 34).
- `TROPHY_CASE.md` on main has no (7, 31) entry.

## 4. Literature (last 24 months)

- Web searches for (7, 31) complex line packings and for Game of Sloanes improvements in 2025-2026 found nothing
  newer than the table and the pull requests above. The only general reference is arXiv:1907.07848.
- I did not find a published (7, 31) value below the object's.

## 5. Trivial edits of published objects

**Relabelling, symmetry, phases and unitary changes.** These leave coherence unchanged, so none of them gives
anything below 0.348509313852.

**Deletion from (7, 32).** Best coherence after deleting any single vector from the published files:

| file | best coherence after one deletion |
|---|---|
| 7x32_jrr (table, f3a44359) | 0.352298965 |
| 7x32_owhs (PR #18, ba658cab) | 0.352296264 |
| 7x32_bmea (PR #20, 11bda036) | 0.352200381 |

All three are far above the object.

**Restriction from d = 8.** This does not preserve unit norms, and the n = 31 rows of the table with d >= 8 have
much larger coherence. It is not a competitor.

**Local numerical polish of the seed (the edit that matters here).** The object was seeded from 7x31_bmea, and the
package names that seed and credits it. My own control:

- I ran the package's active-set SLSQP polish (`how-we-built-it/slsqp_polish.py`, run under the memory cap) on
  7x31_bmea alone, with no random step, using bands 0.02 and 0.1.
- In both cases the result was 0.34850931384046. That gains 1.2e-11, the seed is at a local minimum of the minimax
  problem, and the result is 3.45e-07 above the object.
- The package's own control (0.34852687) points the same way, but it is weaker, because its polish ends above the
  seed.

**Is the object a re-polished copy of the seed?** I checked whether the object sits in the seed's local minimum:

- The |Gram| matrices differ by up to 6.3e-03.
- After the best unitary and phase alignment, the vectors differ by up to 4.0e-03.
- Under the identity labelling the two active sets (325 pairs each) share 316 pairs. The object is at a different
  vertex nearby, not the seed re-polished.

The perturb-and-repolish search therefore beats what trivial edits of the seed give, by more than 1e-8.

## Limits

- The search for unpublished files covered public GitHub: the pull requests of the two repositories, forks pushed
  after 2026-11-19, and a filename code search. It also covered web search. It did not cover private channels.
- The 7x31.txt figure from V3R1T4S PR #1149 is taken from the claim and was not refetched. It is far above the
  object either way.

## Verdict

- The object is strictly below the live table value (by 9.07e-04).
- It is strictly below every published (7, 31) packing I found. The best is 7x31_bmea, which it beats by 3.45e-07.
- It is below what deletion from published (7, 32) packings gives.
- It is below what local polishing of the seed it names gives (0.34850931384).
- The seed is named and credited.

pass: true
