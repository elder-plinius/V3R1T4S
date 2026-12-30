# The reviewer's own local search, run long

Tool: evidence/reviewer_ils.cpp, the iterated local search written by the version 5 NOVELTY reviewer (unchanged source). In version 5 he ran it for 150 seconds from the best published MSE 2026 assignment of each file.
After version 5 we ran the same tool much longer, from published MSE 2026 assignments, in rounds: each round started from the best answer so far with fresh seeds. A row was taken as levelled off once a full round brought no gain.
evidence/reviewer_final/<hash>.sol.xz is the best answer reached on each file; evidence/reviewer_final_checks.txt scores each again with the checker.

| file | best reviewer search | ours | ours below it | rounds |
|---|---:|---:|---:|---|
| 4c1825b8c1 | 25427 | 25417 | 10 | 150 s panel, 20 min, then 40 min with no gain (2026-12-23/24) |
| 8e1a344085 | 73906 | 73901 | 5 | 150 s panel and 20 min, no gain at all (2026-12-23); a 45-min round made no move (2026-12-28) |
| aa5346e0ca | 43912394 | 43906883 | 5511 | 20 min, 40 min, then 30-min rounds until one brought no gain |
| e261b085f6 | 152915 | 152910 | 5 | 150 s panel and 20 min, no gain at all (2026-12-23); a 45-min round made no move (2026-12-28) |
| f6b1ac2b4f | 185436 | 185422 | 14 | 20 min, 40 min, then 30-min rounds until one brought no gain |
| f980ce9d08 | 116348 | 116343 | 5 | 150 s panel and 20 min, no gain at all (2026-12-23); a 45-min round made no move (2026-12-28) |
| 7570163210 | 458665 | 458663 | 2 | rounds of 20-45 min until one brought no gain; a further 35-min round made no move (2026-12-26) |
| f891f51339 | 3628936 | 3628873 | 63 | rounds until one brought no gain; a further 35-min round made no move (2026-12-27) |
| 7e0aa11845 | 1050359 | 1050282 | 77 | held at 1050362 for a full round; 35 min more reached 1050359; a 45-min round from it made no move (2026-12-27) |
| 6ad341a037 | 2014520 | 2014319 | 201 | held at 2014534 for a full 45-min round; 35 min more reached 2014524, a 45-min round 2014522 (2026-12-27); a 45-min round reached 2014520, then a 45-min round made no move (2026-12-28) |

Three rows (8e1a344085, e261b085f6, f980ce9d08) first had only about 22 minutes, because the search found no gain at all from the published assignments; on 2026-12-28 each got one more 45-minute round from its best answer (seed 301), with no move. 6ad341a037 got 45-minute rounds (seeds 301, 302) until one made no move. Log: evidence/reviewer_rounds_2026-12-28.txt (times UTC); driver: evidence/reviewer_rounds_2026-12-28_driver.py (same reviewer program, built from evidence/reviewer_ils.cpp).

## Version 8: a second reviewer search (region search)

Tool: evidence/reviewer_lns/, written by the version 7 NOVELTY reviewer: dump.cpp writes the conflict graph of a file, lns.py takes regions of 100 to 600 slots around random seeds in that graph and re-solves each region exactly with CP-SAT while the rest stays fixed, accepting equal-weight moves. He ran it for 240 seconds per start, from the reviewer answer above and from the best published MSE 2026 assignment of each file. It went below the long iterated local search on six rows, but not below ours; on 7570163210 it went below our version 7 answer (458660 against 458663).

| file | region search (240 s) | earlier best reviewer search | ours (version 8) |
|---|---:|---:|---:|
| 4c1825b8c1 | 25426 | 25427 | 25417 |
| aa5346e0ca | 43912321 | 43912394 | 43906883 |
| e261b085f6 | 152913 | 152915 | 152910 |
| f6b1ac2b4f | 185435 | 185436 | 185422 |
| f980ce9d08 | 116346 (from the published assignment) | 116348 | 116343 |
| 7e0aa11845 | 1050353 | 1050359 | 1050282 |
| 7570163210 | 458660, then rounds: 458643, then 458640 | 458665 | 458602 |
| 8e1a344085, 6ad341a037, f891f51339 | no gain | 73906, 2014520, 3628936 | 73901, 2014319, 3628873 |

On 7570163210 the region search was then run in rounds of 45 and 60 minutes, each from the previous answer, until a 60-minute round brought no gain (evidence/reviewer_rounds_7570163210.csv): 458660, 458653, 458648, 458644, 458643, 458643. One more 35-minute round from 458643 (seed 401, on another machine, 2026-12-29) reached 458640, so this row had not fully levelled off; 458640 is the value used here.
evidence/reviewer_final/ now holds the best answer of either search per file (values in evidence/reviewer_final_checks.txt); the iterated local search's own best answers are in evidence/reviewer_final_ils/ (values in evidence/reviewer_final_ils_checks.txt). On the nine other rows the region search had only the 240-second runs.
