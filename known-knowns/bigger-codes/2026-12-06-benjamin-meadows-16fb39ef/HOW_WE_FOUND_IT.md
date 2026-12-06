# How we found it (contributor text, unverified)

The code came from searches over open d = 4 cells of Brouwer's table run in one workspace on a Linux machine on 2026-12-04. Shortening our own codes of larger cells was tried as a source of starting codes: a scan of all coordinates of those codes showed that the 7891-word A(25,4,6) code gives 1900 words for A(24,4,5) at coordinate 18 (ones). Five exchanges that remove one word and add two (1905 words) and an independent-set walk (1915 words after 366 iterations) followed. A fixed-size search was then run at a size above the goal (1935 words) and the state with the fewest conflicting pairs was cut down to a valid code by deleting a minimum vertex cover of its conflicts: 7 disjoint pairs, so 1928 words.

What did not work: from the 1905-word code a guided exchange walk, randomised merges with coordinate-permuted copies of the code and a degree-limited exchange search found nothing larger; an independent-set walk on the union of all 25 one-coordinate shortenings of the A(25,4,6) code reached 1906 words; the same over-target search with extraction did not reach its goal size (0.1% above the best known value) for A(20,4,7), A(21,4,7) and A(27,4,5) in this or later sessions. These are snapshots of stochastic runs, not proofs.

Reproducibility: the search programs seeded their random generators from the clock and printed no seed. The start seconds were recovered afterwards by replaying the start of each run for every second around its recorded start and keeping the one that reproduced the first logged improvements at the same iterations; the full replays reproduce the logged improvements, the recorded intermediate files and the object byte for byte (how-we-built-it/COMMANDS.md).

## What was not established

- Not optimal: see the Johnson bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds for this cell from other codes (contributor's own computation): the derived-code closure of the codes hosted on Brouwer's site (shortening at one or two coordinates, then lengthening and complement; rebuilt 2026-12-05 over the whole table; that computation is not part of this package) gives at most 1926 words for this cell, the hosted 1926-word code itself. The novelty review in panel/ reports its own check.
