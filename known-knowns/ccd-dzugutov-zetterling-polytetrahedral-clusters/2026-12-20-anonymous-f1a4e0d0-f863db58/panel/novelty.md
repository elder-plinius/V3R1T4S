# Novelty skeptic: modified Dzugutov, N = 231

context: subagent (Claude Code Agent tool, fresh context)

## Status source
- https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html : 2026-12-20T08:22:27Z, HTTP 200, still invites improvements.
- https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html : 2026-12-20T08:22:29Z, HTTP 200, row N = 231: -613.502734 (C1). sha256 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f, same bytes as data/mDzugutov_table.html.
- object/mdz_231.xyz re-evaluated with my own C code: -616.77145602, so 3.268722 below the row. code/check_independent.py gives 6 zero modes, 0 negative. The posted 231 file states -613.5027335570.

## Literature and code
- Repo PRs (open and closed, GitHub issue search "dzugutov", "mDz", "ccd", "Cambridge Cluster"): only #375 (mDz 74, 134, 177, 241) and #1512 (138) concern this table. Neither has N 231. Search for "616.77": 0 hits.
- TROPHY_CASE.md (local and live): no Dzugutov or CCD entry. known-knowns/ is absent from the local checkout, so I read the live repository tree by file name: no path contains "dzug" or "mdz".
- T. V. Nguyen (repository tree, release v1.0, overlap.csv listing that author's own and earlier reports): nearest sizes 222, 223, 241, 242, 244; no 231. The release has no separate assets.
- arhancanli/quantavane-cluster-records: mDz 204, 205, 206 only, no releases. Olivier, Zenodo 23775350: its file list shows mDz 74, 134, 177, 186.
- arXiv (36 entries), Crossref, OpenAlex (since 2024-12), Zenodo, GitHub repositories, two web searches: nothing at N 231. GitHub code search needs a login (HTTP 401), so it was not done.
- Google Scholar was NOT searched (no honest programmatic access); the claim says so too.
- Doye and Wales, "Polytetrahedral Clusters" (arXiv cond-mat/0012333, read 2026-12-20T08:34:33Z): clusters of this potential are polytetrahedral, with centres that are fragments of the C14 and C15 Frank-Kasper phases; seeds were built for N 100 to 250. So polytetrahedral order here is NOT new. A sigma-like packing is not described in the parts I read, and the posted 231 file matches sigma in only 111 of 231 atoms (the object: 202).

## Edits of published objects (own C code: L-BFGS, capping sites, deletion/addition beams, relocation search)
| start | result at N 231 |
|---|---|
| posted 228, 229, 230, beams width 8 | -612.86476637 each |
| posted 232, 233, 234, beams width 8 | -613.50273360 each |
| Nguyen 222 / 223, beams width 5 | -610.15238496 / -609.52299544 |
| Nguyen 241 / 242, PR #375 241, beams width 8 | -613.50273360 each |
| posted 231, relocation, 25 s, two seeds | -613.50273360 both |
| posted 230 / 232, relocation, 25 s | -613.48662864 / -613.50273360 |
| Nguyen 223 / 241 / 242, relocation, 25 s | -609.30969174 / -613.50273360 / -613.49454732 |
| posted 212..227 and 235..250, Nguyen 244, trimmed or grown, 8 s each | best -613.50273360 |

No edit went below the row. The claim's own beams agree (data/edit_beams_231.txt).
Overlap with the object (code/align_objects.py, lower bounds): posted 231 87 of 231, Nguyen 241 80, 242 80, 223 84. It is a different packing.

## Plain cuts of known crystals at N 231, relaxed
| crystal | cuts | best plain | below row |
|---|---|---|---|
| A15 | 7200 | -612.303046 | 0 |
| sigma | 7200 | -610.940416 | 0 |
| Z phase | 1200 | -607.275354 | 0 |
| C15 | 1200 | -598.684612 | 0 |

Plain cuts do not reach the row. C14 and bcc cuts were not tested.

## How easy is it to get below the row? Easy.
- A generic surface relocation search on the best cuts went below the row in 8 s on one core: sigma -614.41995559, A15 -613.72252262.
- With 14 s per start, several more did, best -615.05403323 (A15). Continuing the best ones for 45 to 80 s gave -615.32431031 (A15) and -614.65327842 (sigma).
- So the row at N 231 is weak: merely being below it is little evidence of difficulty, and others could easily post values between the row and this object.
- None of my runs reached -616.771456. My best is 1.447146 above it. Two relocation runs of 40 s from the object itself found nothing lower. This was a small search, so it says nothing about global optimality.
- The object matches a sigma crystal in 202 of 231 atoms (re-run, code/align_crystal.py). It is fairly described as a sigma-like fragment with an optimised surface, not a new crystal structure. The claim discloses this figure.

## Judgement
The object is strictly below the live row and every public value I found, it is not an edit of a published object, and quick cut-and-optimise runs do not reach it. It should be worded as a new lower local minimum at N 231 (p1), not as a global minimum, a new motif or a hard-won record. The unsearched Google Scholar clause stays open, so the full criterion is not supported; the claim does not assert it.
Limits: "known" here means public sources I could read; the author's unsubmitted objects were not re-tested by me.

pass: true
