# How we found it (contributor text, unverified)

The code came from searches over open d = 4 cells of Brouwer's table run in one workspace on a Linux machine, in three sessions. On 2026-11-30 the partition products of [BSSS] / Brouwer and Etzion were rebuilt from Brouwer's partition files for many cells, scanning the available partitions for the best pairing per term; for A(22,4,8) this gave exactly the table's value 16527. On 2026-12-01 a batch of fixed-size searches (one thread, at most 300 s per cell) started from such product codes, each aiming at a size above the table; for A(22,4,8) it reached 16529 words in 7.4 s. That code was sent to no one. On 2026-12-04 another batch (one thread, at most 900 s per cell) started from our own codes with target sizes at least 0.1% above the table's values; for A(22,4,8) it reached 16545 words in 17.2 s.

What did not work: in the 2026-12-04 batch (logs/stage3-batch.log), besides A(22,4,8), A(22,4,7) (claimed separately) and a 41456-word A(23,4,9) code, the search reached no code of its target size for A(20,4,7), A(21,4,7), A(28,4,6), A(21,4,9) and the distance-6 cell A(24,6,10) within 900 s each, nor for A(23,4,8) within 459 s; no result is logged for its runs on A(22,4,9), A(26,4,7) and A(25,4,8). These are snapshots of stochastic runs, not proofs.

Reproducibility: the search program seeded its random generator from the clock and printed no seed. The start seconds were recovered afterwards by replaying the start of each run for every second around its recorded start and keeping the one that reproduced the first logged improvements at the same iterations; the full replays reproduce all logged improvements, the recorded 16527- and 16529-word files and the object byte for byte (how-we-built-it/COMMANDS.md).

## What was not established

- Not optimal: see the Johnson bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds for this cell from other codes (contributor's own computation): the derived-code closure of the codes hosted on Brouwer's site (shortening at one or two coordinates, then lengthening and complement; rebuilt 2026-12-05 over the whole table; that computation is not part of this package) gives at most 15180 words for this cell, from the hosted A(24,4,8) code i24.8 shortened at two coordinates. The table gives A(23,4,8) >= 23467 and A(23,4,9) >= 41413 (label p) without code files, so their shortenings could not be computed; averaged over the coordinates they give about 15305 and 16205 words (the best coordinate can give more). The novelty review in panel/ reports its own check.
