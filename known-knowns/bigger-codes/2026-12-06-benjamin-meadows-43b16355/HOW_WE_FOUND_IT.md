# How we found it (contributor text, unverified)

The code came from searches over open d = 4 cells of Brouwer's table run in one workspace on a Linux machine. Stages 1 to 3 are those of claim #1349 (2026-11-28 and 2026-12-01; see that claim and how-we-built-it/COMMANDS.md). On 2026-12-04 a batch script ran the fixed-size search of stage 3 again, one thread per cell and at most 900 s per cell, from our own earlier codes for several open cells, each time with a target size at least 0.1% above the table's value. For A(22,4,7) it started from the 8348-word code of claim #1349 with target 8356 and succeeded at iteration 26960613, 607 s into the run.

What did not work: in the same batch (logs/stage4-batch.log), besides A(22,4,8) (claimed separately) and a 41456-word A(23,4,9) code (superseded by the claimed 41468-word code), the search reached no code of its target size for A(20,4,7), A(21,4,7), A(28,4,6), A(21,4,9) and the distance-6 cell A(24,6,10) within 900 s each, nor for A(23,4,8) within 459 s; no result is logged for its runs on A(22,4,9), A(26,4,7) and A(25,4,8). These are snapshots of stochastic runs, not proofs.

Reproducibility: the search programs seeded their random generators from the clock and printed no seed. The start seconds were recovered afterwards by replaying the start of each run for every second around its recorded start and keeping the one that reproduced the first logged improvements at the same iterations; the full replays reproduce all logged improvements, the recorded intermediate files and the object byte for byte (how-we-built-it/COMMANDS.md).

## What was not established

- Not optimal: see the Johnson bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds for this cell from other codes (contributor's own computation): the derived-code closure of the codes hosted on Brouwer's site (shortening at one or two coordinates, then lengthening and complement; rebuilt 2026-12-05 over the whole table; that computation is not part of this package) gives at most 8096 words for this cell, from the hosted A(24,4,8) code i24.8 shortened at two coordinates. The table gives A(23,4,7) >= 11696 and A(23,4,8) >= 23467 (label p) without code files, so their shortenings could not be computed; averaged over the coordinates they give about 8136 and 8162 words (the best coordinate can give more). The novelty review in panel/ reports its own check.
