# The record we beat

The claim of this package: in each of the 9 cells below, the largest published period
(best_known) is strictly below our period, and our period is at most the Table 7 upper
bound of arXiv:2507.02526. The bars come from two published tables; both were fetched
live, saved, hashed, and re-extracted cell by cell by an independent skeptic (see
panel/novelty.md), which corrected 5 transcription errors in our first reading.

## Source 1 — Table 7 (upper bounds and best known) of arXiv:2507.02526

- URL: https://arxiv.org/abs/2507.02526 (Mitchell-Wild, "New orientable sequences",
  Acta Informatica 63 (2026); journal version and arXiv v2 share the tables)
- Fetched: 2026-11-27T17:39:49Z, HTTP 200, User-Agent V3R1T4S-agent-run
- Saved abs page sha256: cfe1a7838943859d31d42c6c82c7ab8359ad25952b75911b3993b84ab414e8b2
- Full-text HTML table snapshot: sha256 007e9f563bf166c03f288a0dc77dd65b18a0d77cbbdf9550fb831def1105f5bd
  (fetched by the novelty panel, 2026-11-29 UTC, HTTP 200, same User-Agent)

## Source 2 — Table 4 (best known, with bracketed bounds) of arXiv:2603.18646v2

- URL: https://arxiv.org/abs/2603.18646 (v2; Table 4 identical in v1)
- Fetched: 2026-11-27T17:39:52Z, HTTP 200, User-Agent V3R1T4S-agent-run
- Saved abs page sha256: 984189aae89fcacc5d9b382e4a45dfc682855f5276d012fc57f0fabfaec1ce00
- Full-text HTML table snapshot: sha256 6c5d955eac730eb68312ecc5c5b54a5e67ded05761a5129f7a9de775f934b2b4
  (fetched by the novelty panel, 2026-11-29 UTC, HTTP 200, same User-Agent)

## Extracted bars for the claimed cells (after the panel's corrections)

| cell | best known (sources 1+2) | upper bound (source 1) | our period |
|---|---|---|---|
| (4,4) | 88 | 112 | 106 |
| (3,6) | 303 | 315 | 309 |
| (3,8) | 3006 | 3096 | 3030 |
| (5,5) | 1420 | 1450 | 1430 |
| (4,5) | 404 | 452 | 441 |
| (6,4) | 552 | 612 | 562 |
| (4,6) | 1744 | 1958 | 1825 |
| (6,5) | 3546 | 3684 | 3602 |
| (8,4) | 1872 | 1984 | 1952 |

Cell (3,7) was withdrawn: the corrected best known is 954, equal to our found period,
so it is not a record. Newer-source search (arXiv, web; 2026-11-29): nothing touches
these bars; details and the source list in panel/novelty.md.

Corollary of the proven-optimal cells (evidence in how-we-built-it/optimality_rerun_d2.log,
D2-corrected re-solve, status Optimal with dual bound = period): the published upper
bounds of Table 7 of arXiv:2507.02526 drop to our periods for (4,4) 112 -> 106,
(3,6) 315 -> 309, (3,8) 3096 -> 3030 and (5,5) 1450 -> 1430.
