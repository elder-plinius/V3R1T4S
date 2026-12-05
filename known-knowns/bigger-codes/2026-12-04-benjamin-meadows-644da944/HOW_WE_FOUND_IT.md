# How we found it (contributor text, unverified)

The code came from a batch of searches over open d = 4 cells of Brouwer's table run in one workspace on a Linux machine. One batch ran the guided exchange walk (how-we-built-it/COMMANDS.md) for 235 s per cell with seed offset 17, three cells at a time, each from the best code at hand for the cell. For A(25,4,6) the start was the 7800-word code Brouwer hosts (label Ad), and the run reached 7891 words at iteration 1696699 and nothing larger in the remaining seconds.

What did not work: in the same batch the walk improved none of 14 other cells (A(19,4,8), A(29,4,5), A(20,4,9), A(21,4,8), A(20,4,10), A(26,4,6), A(24,4,7), A(27,4,6), A(29,4,6), A(28,4,6), A(21,4,10), A(25,4,7), A(30,4,6), A(22,4,10)); greedy augmentation of the hosted 7800-word code added nothing (it is maximal under adding one word); a restricted exact search for exchanges that remove at most four words and add one more found none for this cell from the 7800-word code; a plain independent-set walk on the whole conflict graph and small exact neighbourhood re-optimizations from 7800 words found no improvement. These are snapshots of stochastic runs, not proofs.

Reproducibility: the original program seeded its random generator from the clock and printed no seed. The start second was recovered afterwards by replaying the start of the run for every second around the recorded start and keeping the one that reproduced the first logged improvement at the same iteration; the full replay reproduces all 84 logged improvements and the object byte for byte (how-we-built-it/COMMANDS.md).

## What was not established

- Not optimal: see the Johnson bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds for this cell from neighbouring cells (contributor's own computation): lengthening the codes Brouwer hosts for A(24,4,6) (7084 words, i24.6, expanded from its group description) and A(24,4,5) (1926 words) gives at most 7084 words. The table gives A(26,4,6) >= 10010 and A(26,4,7) >= 27050 (label p) without code files, so their shortenings could not be computed; averaged over the coordinates they give 7700 and about 7283 words (the best coordinate can give more). Two steps from hosted codes: shortening the hosted A(27,4,6) code (12580 words) at two coordinates gives at most 7538 words. The novelty review in panel/ reports its own check.
