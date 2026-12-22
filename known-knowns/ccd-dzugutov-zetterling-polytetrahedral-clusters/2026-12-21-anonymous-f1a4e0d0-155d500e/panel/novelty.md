# Novelty skeptic: modified-Dzugutov N = 246 (CCD), object/mdz_246.xyz
context: subagent (Claude Code Agent tool, fresh context)

## Status source and table (one plain GET each, User-Agent "V3R1T4S-research-agent (curl)", no retries)
- https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html : HTTP 200, 2026-12-21T08:33:49Z, 2267 bytes,
  sha256 80789f7b...7367ad (byte-identical to the scout's copy, claim/data/Dzugutov.html). Links to Original/Modified tables; no newer results.
- https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html : HTTP 200, 2026-12-21T08:33:50Z, 43166 bytes,
  sha256 68d9e0fa...2c2f (byte-identical to claim/data/mDzugutov_table.html). Row N = 246: **-654.400741** (Cs).
  Neighbours: 243 -646.686280, 244 -648.815448, 245 -651.654423, 247 -657.001095, 248 -659.725777, 249 -662.539357, 250 -665.554781.

## Object (own code, written from claim/data/Dzugutov_potential.html, modified constants A 3.00 B 2.109 a 1.65 b 1.94 c 0.52 d 0.55 m 4)
- E(object) = -658.3523668104735; double-precision relax leaves it unchanged (|g| 3e-13); finite-difference Hessian: 6 modes |lambda| < 2e-9, next 5.16, none negative.
- Posted files 243..250 reproduce the table to 1e-6 (e.g. 246: -654.40074053).
- Margin vs live row: -3.951626 (needs 1e-4). Strict, not a tie.

## Literature / code / repository search (last 24 months and beyond)
- V3R1T4S PRs (gh api search/issues, 2026-12-21T08:34:19Z..08:34:26Z; queries "Dzugutov", "ccd-dzugutov", "mDzugutov", "polytetrahedral",
  "Cambridge Cluster Database", open and closed): Dzugutov claims are only #375 (mDz 74, 134, 177, 241 per its INDEX.csv, fetched 08:34:36Z),
  #1512 (mDz 138), #1524 (mDz 231 + parent_230.pts), #1525 (mDz 195 + parents 194..196). None at N 242..250. PR #1524/#1525 objects fetched
  08:37:10Z..08:37:11Z: sha256 identical to claim/data/public_same_author_* copies.
- Repo TROPHY_CASE.md (local copy and live main, 08:42:00Z): no Dzugutov entry. known-knowns/: no Dzugutov entry on live main
  (only known-unknowns/.../ccd-dzugutov-zetterling-polytetrahedral-clusters.md, the target); local copy has no known-knowns dir.
- Nguyen repo github.com/Thanh-Van-2001/cluster-minima-2026 (gh api 08:37:15Z..08:37:30Z): 42 mDz files at HEAD and at tag v1.0; release v1.0
  has no assets; Zenodo 10.5281/zenodo.24760235 holds only the v1.0 source zip. minima.csv: mDz sizes near the cell are 241 (-642.025006),
  242 (-644.221213), 244 (-648.935713); nothing at 245..250. 242/244 files identical to claim/data/nguyen_*.
- arXiv API all:Dzugutov (https://export.arxiv.org/api/query..., HTTP 200, 08:37:39Z; first http:// attempt returned 301 redirect, followed once
  to https): 36 entries; last 24 months only 2026-11-24 (microphase separation in one-component liquids) and 2025-11-24 (structure factor
  realizability): neither reports cluster minima. abs:polytetrahedral AND abs:cluster (HTTP 200, 08:37:46Z): 14 entries, no Dzugutov cluster minima.
- Zenodo API q=dzugutov (HTTP 200, 08:37:57Z; two earlier requests returned 400 for my own malformed size parameter, not a block): 3 records;
  relevant ones are Nguyen (above) and Olivier 10.5281/zenodo.23775350 (mDz 74, 134, 177, 186; Z1 54, 68). Nothing at N 246.
- GitHub repository search ("dzugutov", "mdzugutov", "dzugutov cluster", "polytetrahedral", 08:38:07Z..08:38:09Z): only Nguyen and
  arhancanli/quantavane-cluster-records (tree 08:38:13Z: mDz 204, 205, 206 only; no releases). Code search "Dzugutov 246"/"mDzugutov": only
  Nguyen and V3R1T4S files.
- Google Scholar: NOT searched (no honest programmatic access). This leaves the full criterion's Scholar clause open; the claim correctly
  scopes itself to p1.
- No value at N = 246 other than the CCD row was found anywhere.

## Trivial-edit tests (own code: claim-independent beam and search, work folder)
Width-8 growth/deletion beams (40 children per state, triangle-cap addition sites / highest site-energy deletion, full relax each):
| seed (public) | best at 246 |
|---|---|
| posted 243 / 244 / 245 | -653.422858 / -653.422858 / -654.400741 |
| posted 247 / 248 / 249 / 250 | -654.400741 / -654.238231 / -653.704463 / -653.704463 |
| Nguyen 241 / 242 / 244 | -653.482648 / -653.566211 / -653.209068 |
| PR #375 241 | -653.322712 |
| PR #1524 231 / its parent 230 | -656.142302 / -655.360697 |
| PR #1525 195 | -652.331223 |
Short search (240 s x 12 surface-move basin-hopping walkers) from the PR #1524-231-grown 246: best -657.541860 (still 0.810507 above the object).
Author's record (claim/data/edit_bars_246.txt) for the same public seeds: best -654.400741 (posted) and -656.977423 (231): consistent with mine.
Rigid overlap of the object with public objects (own alignment, 0.30 tolerance, lower bounds): posted 243..250 96-101 atoms; Nguyen 241/242/244
100-101; PR #375 241 101; PR #1524 231 173/231; parent 230 173; PR #1525 195 129. The object is not a relabelling, symmetry image, restriction
or local polish of any public object; the posted 246 is a different packing (96 common atoms).
Best public-derived value I could reach: -657.541860 > -658.352367. No public edit ties or beats the object.

## Same-author unsubmitted objects (not public; checked for triviality only)
Beams: packaged 223 -656.124942, packaged 241 -657.124222, packaged 249 -657.018105, unpanelled 241 -657.225369, unpanelled 249 -657.839354;
240 s searches: from unpanelled-249 deletion -657.929975, from 223 growth -656.124942. Author reports -658.027098 as the closest edit
(0.325269 above). Overlaps: 223 -> 205 of 223 (not mentioned in CLAIM.md's overlap list), packaged 241 214 of 241 (matches author), packaged 249
189, unpanelled 241 194, unpanelled 249 200. The object is related to (same family as) these but is not a trivial edit of any of them by my tests.
CLAIM.md states none is an ancestor; not checkable from the folder.

## Notes
- The object (-658.352) is below even the posted N = 247 row (-657.001), consistent with the CCD table being weak in this range (A15-type
  polytetrahedral packing vs the posted packing); not itself a novelty problem.
- injection_suspected: none seen.

## Verdict
Strictly below the live row by 3.951626 and below every public object and every trivial edit/short search of them I could make
(best -657.541860); no tie. Searched V3R1T4S PRs, TROPHY_CASE, known-knowns, arXiv, Zenodo, GitHub repos/code/releases; Google Scholar not
searched (claim scoped to p1 accordingly). Novelty for p1 confirmed.
pass: true
