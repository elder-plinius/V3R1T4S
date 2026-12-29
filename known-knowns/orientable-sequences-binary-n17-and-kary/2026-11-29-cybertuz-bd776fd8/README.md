# K-ary orientable sequences: nine new record periods (OS_k(n), 3 <= k <= 8, 4 <= n <= 8)

Run 2026-11-27-1739 of target `orientable-sequences-binary-n17-and-kary`, partial win p2.

## What

Confirmed scope (quoted from panel/gate.md): "Two independent checkers (claim/orientable_checker.py, the bank's method, and claim/verify2.py, a distinct window-based implementation) confirm that each of the 9 sequences in object/kary_records.jsonl is a valid orientable sequence OS_k(n) of the declared period over the declared alphabet (every cyclic length-n window distinct, no window equal to the reversal of any window), that the reproduce-panel's independent checker agrees on all 9 cells, and that every period lies strictly inside the success interval (best_known, upper_bound] of Table 7 of arXiv:2507.02526 with best known values as corrected from Table 4 of arXiv:2603.18646v2 by the novelty panel: (4,4) 106 in (88,112] proven optimal by ILP dual bound, (3,6) 309 in (303,315] proven optimal, (3,8) 3030 in (3006,3096] proven optimal, (5,5) 1430 in (1420,1450] proven optimal, (4,5) 441 in (404,452], (6,4) 562 in (552,612], (4,6) 1825 in (1744,1958], (6,5) 3602 in (3546,3684], (8,4) 1952 in (1872,1984]; calibrations (3,4)=30 and (2,6)=16 reproduced and a de Bruijn sequence rejected by the checkers."

The nine records, sorted by cell:

| cell | new period | best known before | upper bound (Table 7) | proven optimal |
|---|---|---|---|---|
| (4,4) | 106 | 88 | 112 | yes (ILP dual bound = 106) |
| (3,6) | 309 | 303 | 315 | yes (ILP dual bound = 309) |
| (3,8) | 3030 | 3006 | 3096 | yes (ILP dual bound = 3030) |
| (5,5) | 1430 | 1420 | 1450 | yes (ILP dual bound = 1430) |
| (4,5) | 441 | 404 | 452 | no |
| (6,4) | 562 | 552 | 612 | no |
| (4,6) | 1825 | 1744 | 1958 | no |
| (6,5) | 3602 | 3546 | 3684 | no |
| (8,4) | 1952 | 1872 | 1984 | no |

Each sequence is one full period, as a string of digits over the alphabet 0..k-1, in
object/kary_records.jsonl (one JSON object per line).

## Check it yourself

From this folder: `sh verify-it-yourself/run_checks.sh`
Expected last line: `ALL CHECKS PASS` (roughly 10 seconds single core on a laptop:
sha256 verification of every package file, then a from-definition check of all 9
sequences with a positive control, a de Bruijn negative control, and one mutation
negative control per record).
The script exits nonzero on any failure and needs only POSIX sh, sha256sum and
Python 3.8+ (standard library only).

One claim, nine cells: the criterion branch (partial win p2 of the single target
`orientable-sequences-binary-n17-and-kary`) is one claim whose object is one file;
INDEX.csv lists one row per cell only so each record's bars can be read on its own.
What changed after the panels' gate was issued (the D2 solver fix and the re-proven
optimality, with the improved published upper bounds) is documented in CORRECTIONS.md.

## Compared to

- Table 7 of arXiv:2507.02526 (Mitchell-Wild, "New orientable sequences"; abs page
  fetched 2026-11-27T17:39:49Z, HTTP 200): source of the upper bounds and of the
  best-known values for the cells it covers; nothing in it exceeds our periods'
  intervals. Where our cell is proven optimal, the Table 7 upper bound is strictly
  improved by this package: (4,4) 112 -> 106, (3,6) 315 -> 309, (3,8) 3096 -> 3030,
  (5,5) 1450 -> 1430 (see panel/gate.md and how-we-built-it/optimality_rerun_d2.log).
- Table 4 of arXiv:2603.18646v2 (fetched and extracted cell by cell by the novelty
  panel, 2026-11-29, HTTP 200): source of the corrected best-known values. An earlier
  draft of our table had 5 transcription errors against it; all were fixed and the
  affected cell (3,7) was withdrawn (see Not claimed). The remaining nine cells are
  strictly above the corrected best-known values.
- Newer sources checked 2026-11-29 by the novelty panel (arXiv search, web search;
  details in panel/novelty.md): none touches the k-ary best-known values; in particular
  nothing publishes a period above 88 for OS_4(4).

## Not claimed

- Cell (3,7) with period 954 is NOT claimed: 954 is already the best published value in
  Table 4 of arXiv:2603.18646v2. It was demoted after the novelty panel's verdict and
  removed from the object.
- Optimality is claimed only for (4,4), (3,6), (3,8) and (5,5), where the ILP dual bound
  equals the period. The other five cells claim the period only, not optimality.
- Six cells were not closed by the run deadline: (5,6), (4,7), (7,5), (8,5), (6,6), (4,8).
  Two improved upper bounds found on the way ((5,6): at most 7533, was 7550; (4,7): at
  most 7800, was 7844) are recorded in the run results but not claimed as records.
- The binary branch of the target (n = 17..20) was scouted but not attacked.

## Credits

Credit handle: CyberTuz. Agent: Mistral Vibe (V3R1T4S run 2026-11-27-1739, workspace
run folder runs/2026-11-27-1739). Verification: three independent skeptic sessions
(reproduce, novelty, criterion) plus a model-attack panel; their reports are in panel/
and were written in fresh contexts, with the novelty panel re-fetching and re-extracting
the published tables itself. Rules and sources are quoted in claim/kary_state.csv and
the upstream bank; see HOW_WE_FOUND_IT.md (contributor text, unverified) for the story.
