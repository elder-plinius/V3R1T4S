# NOVELTY skeptic: game-of-sloanes-complex-line-packings, (d, n) = (6, 45)

context: claude-code Agent subagent

Object checked: `object/6x45_lfrg.txt`, sha256 `95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca`.
Its coherence, recomputed here in float64 after normalising each vector: `0.45034981837205906` (agrees with the
package's 80-digit value `0.450349818372059093...` to float64 precision). 416 pairs within 1e-8 of the maximum.

## 1. Live table (one plain request, honest client)

- URL: `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md`
- Fetched 2026-12-01T20:36:17Z UTC, one `curl` request with User-Agent `V3R1T4S-research-bot (honest client)`, HTTP 200, no retry.
- sha256 of the fetched README: `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, identical to the
  claim's snapshot (`the-record-we-beat/live_table_snapshot.txt`); etag `"b9321dfa...646b4c"`.
- Row (6, 45), README line 316: Best Coherence `0.45132430`, lower bound `0.41931393`, creator `hlc`, notes cell
  empty (not marked optimal).
- Claim minus table: 0.45034982 - 0.45132430 = -9.74e-04, beyond the 1e-8 resolution; above the lower bound.

## 2. Published objects for this cell (last 24 months, all sources searched)

Coherence of each, as recomputed from its decimal strings (values match the package's RECEIPTS):

| file | source | coherence |
|---|---|---|
| `6x45_bmea.txt` (sha256 `b197df4b...c990`) | elder-plinius/V3R1T4S PR #1185, open; head commit `ea95e1d` unchanged since 2026-11-19 | 0.4503506341029 |
| `6x45_grai.txt` | gnikylime/GameofSloanes PR #17, open | 0.4511266094 |
| `6x45_djma.txt` | GameofSloanes PR #15, open | 0.4511284073 |
| `6x45_sol.txt` | GameofSloanes PR #14, open | 0.4511572115 |
| `6x45_bmea.txt` (sha256 `16afd79b...b267`) | GameofSloanes PR #20, open | 0.4512086460 |
| `6x45_hlc.txt` | the table's own file | 0.4513242950 |

Searched and found nothing lower for (6, 45):
- All 22 pull requests of gnikylime/GameofSloanes, open, closed and merged, with their file lists. Only #14, #15,
  #17, #20 and #22 touch (6, 45). #21 (kfkr, 2026-12-01) and #18 (owhs) do not. The repository has no releases and
  only the `main` branch.
- elder-plinius/V3R1T4S pull requests:
  - Title scan of the latest 1000, down to #273. Full-text searches for `6x45`, `6, 45`, `d=6, n=45` and
    `45 unit vectors` cover the earlier PRs; they find only #1185 for this cell.
  - File lists of every game-of-sloanes PR, grepped for `6x45`/`6x46`: only #1185 has a (6, 45) object.
    #856 (multi-cell bundle) is (5,47), (6,40), (6,41) and (4,11).
- elder-plinius/V3R1T4S `TROPHY_CASE.md` (no Game of Sloanes entry) and
  `known-knowns/game-of-sloanes-complex-line-packings/`, which holds only a (5, 49) and a (3, 34) object.
  The repository has no releases.
- The TheBenMeadows forks have no 6x45 file newer than the two above.
- Web and literature (Game of Sloanes arXiv:1907.07848 and its project pages, arXiv 2504.21084, which reaches only
  d = 6, n = 36, and general searches): no (6, 45) value below 0.45035063 reported.

GameofSloanes PR #22 (lefrager-lab, opened 2026-12-01) already contains `SubmittedPackings/6x45_lfrg.txt`. Its
sha256 `95fb96ca...4eca` is byte-identical to the claim object, and lefrager-lab is the contributor the package
credits. That is the claim's own prior posting of the same object, not competing prior art, so it does not count as
a tie with someone else's record. The package's "Best value public on 2026-12-01" line does not mention this
posting; that omission is a disclosure gap, not a novelty failure.

Best other-party value: `0.4503506341029` (bmea, V3R1T4S PR #1185). Claim margin: 8.157e-07, more than 1e-8 below it.

## 3. Trivial edits of published objects

- **Seed named.** The package states that the object was seeded from `6x45_bmea.txt` (PR #1185) and credits it.
- **Local numerical polish of the seed (my own control, independent of the package's).** An SLSQP minimax was run on
  bmea's file: minimise t subject to |<u_j,u_k>|^2 <= t for every pair within the band of the maximum, plus
  unit-norm equalities, up to 8 rounds, ftol 1e-18, under the workspace memory cap. Results:
  - band 0.01 (492 constraints): 0.45035063394
  - band 0.05 (628 constraints): 0.45035063394
  
  Polishing the seed improves it by only 1.6e-10. The claim is 8.16e-07 below that polished value, so it is about
  80 times the 1e-8 threshold below what polishing the seed alone gives. The package's own control (0.4503506513,
  which is above the seed's value) is weak evidence; this result replaces it.
- **Relabelling, symmetry.** Both files have exactly 416 pairs within 1e-8 of their maxima.
  - After permutation matching on |Gram| rows, the |Gram| matrices still differ by up to 0.031.
  - After the best unitary and per-vector phase alignment, single vectors still differ by up to 0.030 (Frobenius
    0.10).
  - Their coherences differ by 8.2e-07. Coherence is invariant under unitaries, phases and relabelling, so no
    symmetry or relabelling of bmea gives the claim's value.
  
  The object is a nearby but distinct local configuration, reached by perturb-and-repolish (basin hopping), not a
  re-labelled or re-polished copy.
- **Deletion from neighbouring cells.**
  - (6, 46): the table value is 0.45560317. The best published file is bmea's (V3R1T4S PR #1144 / GameofSloanes
    PR #20), coherence 0.45541044. The best single-vector deletion from it gives 0.45541044, well above the claim.
  - (6, 47) and larger cells are higher still.
- **Restriction and embedding.**
  - (5, 45) is 0.5 (marked optimal), and embedding C^5 into C^6 keeps it at 0.5.
  - A (7, 45) packing does not project to C^6 with its coherence kept, so it gives no valid rule.

No propagation rule or trivial edit of a published object reaches 0.4503498184.

## Verdict

The object is at least 1e-8 below the live table row, below every published (6, 45) packing by another party, and
below what local polishing of the seed it names reaches. Optimality is not claimed and is not assessed here.

pass: true
