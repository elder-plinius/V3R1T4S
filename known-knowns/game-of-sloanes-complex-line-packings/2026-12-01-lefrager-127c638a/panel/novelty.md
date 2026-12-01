# NOVELTY skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (4, 42)

context: claude-code Agent subagent

Object: `object/4x42_lfrg.txt`, sha256 `127c638a752916abbbaa102bd1ade3ae4875d72afc7e407d4421c43f45020f1d`.
I recomputed its coherence in mpmath at 40 digits, after normalising each vector:
mu = `0.6240956396608683511132`, with 231 pairs within 1e-8 of mu. This matches the claim.

## 1. Live table (one honest request, no retry)

- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md
- Fetched 2026-12-01T20:12:15Z, one `curl` with the User-Agent `V3R1T4S-research-bot (honest client)`. HTTP 200,
  etag `"b9321dfa9e4462fe5abf2a811a1689caa9c40fb08a3d8c6fc4edcc8a09646b4c"`. The sha256 of the body is
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, identical to the claim's snapshot.
- Row (4, 42): Best Coherence `0.62416041`, lower bound `0.58038100`, creator hlc, notes cell empty (not marked
  optimal). mu is below the table value by 6.48e-5 and above the lower bound.
- Neighbouring rows: (4, 41) `0.62179172` and (4, 43) `0.62689046`. Neither is marked optimal.

## 2. Published objects for this cell and its neighbours

I downloaded each file below once (HTTP 200, 2026-12-01T20:13Z) and recomputed it at 40 digits:

| file | source | mu (40-digit computation, shown to 22) | near-max pairs |
|---|---|---|---|
| 4x42_hlc.txt | table, CurrentBestPackings | 0.6241604137357320262481 | 243 |
| 4x42_owhs.txt | gnikylime/GameofSloanes PR #18 (open), head b0f64bcc | 0.6241372717195669192894 | 244 |
| 4x42_bmea.txt | PR #20 (open), head cd4bf5ea | 0.6241372717197142700968 | 244 |
| 4x43_hlc.txt, best single deletion | table | 0.6268904589039168296186 | - |
| 4x43_owhs.txt, best single deletion | PR #18 | 0.6268900357376558847651 | - |
| 4x43_bmea.txt, best single deletion | PR #20 | 0.6268901026977300162643 | - |

The sha256 of the owhs, bmea and hlc (4, 42) files match the values stated in `the-record-we-beat/README.md`.

The best published object for this cell is `4x42_owhs.txt` at 0.62413727172. The object is below it by 4.163e-5,
far more than the 1e-8 resolution.

Trivial edits of published objects:
- **Deletion from (4, 43).** Removing the best single vector from any published (4, 43) packing gives at least
  0.626890, which is higher than mu.
- **Restriction or embedding from d = 3.** (3, 42) packings have much larger coherence, so this gives nothing
  better.
- **Relabelling and unitary or phase symmetry.** These preserve coherence, so they cannot produce a new value.
  The object's coherence differs from every published value, so it is not a symmetric copy of any of them.
- **Local numerical polish of the seed.** The claim names its seed (`4x42_owhs.txt`, PR #18, credited to owhs).
  I ran the package's own `how-we-built-it/slsqp_polish.py` on that seed with band 0.02 and band 0.05. In both
  runs it returned 0.6241372717195669, unchanged: the seed is already a local stationary point for this polish.
  The object's 4.16e-5 gain therefore comes from the repeated perturbation and basin search, not from a polish of
  the published file. Its active set also differs from the seed's (231 near-max pairs against 244).

## 3. Pull requests, releases, forks

- **gnikylime/GameofSloanes pull requests.** I checked all 22, open, merged and closed, file by file. Files for
  (4, 42) appear only in #1, #2 and #6 (hlc), #18 (owhs), #20 (bmea) and #22. #22 is
  `SubmittedPackings/4x42_lfrg.txt` by lefrager-lab, opened 2026-12-01T20:12:20Z. Its file is byte-identical to the
  object (same sha256): it is the contributor's own submission of this object, not prior art by anyone else.
  #21 (kelvinfkr, 2026-12-01) has only 6x49, 7x24 and 7x25.
- **Releases.** The repository has 0 releases. Last push 2026-04-28.
- **Forks.** None of the 15 forks has a (4, 42) file on its default branch other than `4x42_hlc.txt`.
- **GitHub code search for `filename:4x42`.** It finds nothing relevant beyond the table file.

## 4. This repository (elder-plinius/V3R1T4S, main at 72374f3c, 2026-12-01T20:07:54Z)

- **TROPHY_CASE.md** (sha256 `83af764f…6113`): no Game of Sloanes entry for (4, 42).
- **known-knowns/game-of-sloanes-complex-line-packings/**: only the (5, 49) and (3, 34) packages.
- **Pull requests, open and closed.** The 34 PRs that mention sloanes cover other cells: (4, 44) in #1307, plus
  (3, x), (4, 11), (4, 28), (4, 29), (5, x), (6, x) and (7, x). The files of #856 and #1307 contain no (4, 42)
  file. Searches for `4x42`, `"(4, 42)"` and `d4_n42` return no Game of Sloanes PR.

## 5. Literature, last 24 months

Web searches (extended) turned up no paper with a (4, 42) complex packing below 0.62416. Roca-Jerat and
Román-Roche, arXiv:2504.21084 (MLST 2025), cover configurations up to d = 6, n = 36, and their results already
feed the table (PRs #7 and #8). Nothing else after the original Jasper–King–Mixon paper (arXiv:1907.07848)
addresses this cell.

## Verdict

The object strictly beats everything known for (4, 42):
- the live table value 0.62416041, by 6.5e-5;
- the best published file, 4x42_owhs (PR #18), by 4.16e-5;
- 4x42_bmea (PR #20);
- every deletion from a published (4, 43) packing.

It names its seed. The improvement is not reachable by the trivial edits listed in the brief: a local polish of
the seed gives no improvement at all. It is not a tie. The only identical public object is the contributor's own
PR #22, opened 3.5 minutes after the claim's table snapshot. That PR is a self-submission of this object, not an
earlier result by someone else.

Optimality is not claimed and not assessed here. Reproduction of mu and criterion wording belong to the other
skeptics.

pass: true
