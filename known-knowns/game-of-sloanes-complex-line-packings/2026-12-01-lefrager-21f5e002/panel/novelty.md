# NOVELTY skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (4, 25)

context: claude-code Agent subagent

Object: `object/4x25_lfrg.txt`, sha256 `21f5e002da2286aedfa3e9c0afe23730e13d58b19800069732da6777aec39026`.
Coherences below were recomputed by me in mpmath at 40 digits from the decimal strings of each file, after
normalising each vector.

## 1. Live table (one honest request, no retry)

- URL: https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md
- Time: 2026-12-01T20:36:12Z, HTTP 200, client `curl` with User-Agent `V3R1T4S-research-bot (honest client)`.
- sha256 of the fetched README: `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (identical to the
  claim's snapshot of 20:08:52Z: the table has not changed since).
- Row (4, 25), verbatim values: Best Coherence `0.56649311`, lower bound `0.53452248`, creator `hlc`, notes column
  empty (not marked optimal).
- Neighbouring rows: (4, 24) `0.55701604` hlc; (4, 26) `0.57142744` jrr; (3, 25) `0.72545783`; (5, 25) `0.40824829`
  (ETF, marked).

## 2. Published objects for this cell and its neighbours

All pull requests of gnikylime/GameofSloanes (22, open and closed) were listed and their changed files scanned for
`4x24_`, `4x25_` and `4x26_`. Coherences computed by me:

| file | where | mu, computed in mpmath at 40 digits working precision from each file's decimal strings (shorter entries rounded) |
|---|---|---|
| `4x25_hlc.txt` | table, CurrentBestPackings | 0.56649310966644066017 |
| `4x25_owhs.txt` | PR #18 (owhs, open), sha256 `2ffe8273...ad7ab` | 0.56646516909356978311 |
| `4x25_lfrg.txt` | PR #22 (lefrager-lab, open, opened 2026-12-01) | 0.56646398320400511802 |
| `4x26_jrr.txt` | table | 0.5714274422773682; best single deletion to 25 vectors: 0.5714274422768866 |
| `4x26_owhs.txt` | PR #18 | 0.5713232538422098; best single deletion: 0.5713232538422098 |
| `4x26_bmea.txt` | PR #20 (open) | 0.5713332967585280; best single deletion: 0.5713332967584966 |
| `4x24_hlc.txt` | table | 0.5570160406274364 |

- `4x25_lfrg.txt` in PR #22 is byte-identical to the claimed object (same sha256): it is the contributor's own public
  submission of this same packing, not a competing prior result.
- 15 forks of gnikylime/GameofSloanes, default-branch trees checked: the only (4, 25) file in any of them is
  `4x25_hlc.txt`; the 4x26 files there (`4x26_hlc`, `4x26_bmem`) are older than the table's `4x26_jrr`. No fork has
  any release (release assets: none).
- elder-plinius/V3R1T4S: 35 pull requests found by searching "sloanes" (open, merged, closed); none concerns (4, 25)
  or (4, 26) (cells claimed there: (3,24), (3,34), (3,38), (3,41), (3,46), (3,49), (4,28), (4,29), (4,42), (4,44),
  (5,32), (5,33), (5,36), (5,38), (5,47), (5,49), (6,*), (7,*)). Searches "25 unit vectors in C^4" and "(4, 25)"
  returned nothing relevant. `known-knowns/game-of-sloanes-complex-line-packings/` upstream holds two packages
  (2026-10-30, 2026-11-17), neither with a 4x25 or 4x26 file. `TROPHY_CASE.md` upstream has no (4, 25) row.
- Upstream main tree of gnikylime/GameofSloanes, listed directly (git tree API, 2026-12-01): the only files for
  n = 24, 25, 26 in d = 4 are `CurrentBestPackings/4x24_hlc.txt`, `4x25_hlc.txt`, `4x26_jrr.txt`; nothing merged
  in `SubmittedPackings/` for these cells.
- Literature, last 24 months: two standard and one extended web search found the Game of Sloanes paper
  (arXiv:1907.07848), a 2025 genetic-algorithm paper on maximally orthogonal complex frames (arXiv:2504.21084,
  which reports values above the best known ones) and older methods papers; no published (4, 25) value below the
  table's.

## 3. Trivial edits of published objects

- Deletion from a 26-vector packing: the best published 4x26 packings give at best 0.57132325 after removing one
  vector (computed over all 26 choices), far above 0.56646398.
- Adding one vector to the table's 4x24 packing: a 200-start smoothed-max search over the added vector gives a
  maximum overlap of at least 0.6735 with the 24 existing vectors, far above.
- Restriction or embedding from d = 3 or d = 5: not a valid way to get a lower 4x25 value (d = 3 rows are much
  higher; projection of the d = 5 ETF does not preserve unit norms or coherence).
- Relabelling, phases and unitary symmetry do not change mu.
- Local numerical polish of the seed `4x25_owhs.txt` (the claim's own starting file, credited), with both programs
  of `how-we-built-it/`, compiled and run here under the memory cap:
  - `slsqp_polish.py` alone (bands 0.02 then 0.05): stays at 0.5664651690935698 (no improvement; 136 near-active
    pairs, a local minimax optimum of that polish).
  - `gos_polish` mode `fine`: 0.5664667419174987; then `slsqp_polish.py`: 0.5664663114994160 (this reproduces the
    claim's own control figure 0.5664663115). Mode `full`: 0.5664668373468201.
  - Note: the claim's control value is above the seed itself (the smoothing stages move the point away), so it is a
    weak control; the relevant comparison is the seed's own value, 0.5664651691, which no polish here improved.
  The claimed value 0.5664639832 is lower than every polish-only result by at least 1.19e-06, so the gain is not a
  re-polish of the seed.
- Distance to the seed: after the best unitary alignment, the claimed vectors are within chordal distance 0.0374 of
  the matching owhs vectors (per-vector overlap at least 0.9993). It is a nearby but distinct local optimum of the
  same basin family, reached by perturb-and-polish steps from the credited seed; the package says so openly
  (`README.md`, "Not claimed"; `HOW_WE_FOUND_IT.md`).

## 4. Verdict

- Below the live table value 0.56649311 by 2.91e-05 (strictly, and by more than the 1e-8 resolution); row not marked
  optimal; above the lower bound 0.53452248.
- Below the best published packing of anyone else for the cell (`4x25_owhs.txt`, 0.5664651691) by 1.19e-06,
  more than 1e-8; not a tie.
- Not obtained by deletion, addition, restriction, relabelling, symmetry or a local polish of any published object;
  seeded from `4x25_owhs.txt`, which it names and credits, and it beats what polishing that seed alone gives.
- Caveat for the record: the margin over the seed is small (1.19e-06) and the object sits in the seed's
  neighbourhood; this is an incremental refinement of owhs's packing, and the claim describes it as such.
  The same object is already public in gnikylime/GameofSloanes PR #22 by the contributor.

pass: true
