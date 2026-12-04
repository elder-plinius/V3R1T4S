# How we found it (contributor text, unverified)

The code came from searches over open d = 4 cells of Brouwer's table run in one workspace on a Linux machine, in two sessions three days apart. In the first (2026-11-28) the partition products of [BSSS] / Brouwer and Etzion were rebuilt from Brouwer's partition files, which gave exactly the table's value 8338 for this cell, and an iterated local search from that code reached 8347 words within 78 s. That code was not sent to anyone. In the second (2026-12-01) a fixed-size search that holds the size at one more word and removes conflicts was run on several cells, three at a time for at most 420 s each; for A(22,4,7) it started from the 8347-word code and found 8348 words after 9402 iterations (0.5 s).

What did not work: from the 8347-word code, greedy augmentation added nothing and a restricted exact search for exchanges that remove at most four words and add one more found none (both before the fixed-size search succeeded). These are snapshots of stochastic runs, not proofs.

Reproducibility: both search programs seeded their random generators from the clock and printed no seed. The start seconds were recovered afterwards by replaying the start of each run for every second around its recorded start and keeping the one that reproduced the first logged improvement at the same iteration; the full replays reproduce all logged improvements, the recorded 8347-word file and the object byte for byte (how-we-built-it/COMMANDS.md).

## What was not established

- Not optimal: see the Johnson bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds for this cell from neighbouring cells (contributor's own computation): lengthening a code for A(21,4,6) (2880 words, hosted as i21.6) or A(21,4,7) (6161 words, label p, no file) gives at most 6161 words. The table gives A(23,4,7) >= 11696 and A(23,4,8) >= 23467 (label p) without code files, so their shortenings could not be computed; averaged over the coordinates they give about 8136 and 8162 words (the best coordinate can give more). Two steps from hosted codes: shortening the hosted A(24,4,8) code (i24.8) at two coordinates gives at most 8096 words. The novelty review in panel/ reports its own check.
