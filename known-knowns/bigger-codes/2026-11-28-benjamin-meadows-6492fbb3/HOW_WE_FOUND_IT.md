# How we found it (contributor text, unverified)

Method: seeded bit-swap tabu search (Rosin's bit-swap tabu search, arXiv:2603.00174, started from a known code as in Echols, arXiv:2608.13906), run as a worker pool over many open cells of Brouwer's constant-weight table. For this cell the run that succeeded used one of the neighbour seeds: the search alternates, before a cell's first success, between the code hosted for the cell and codes derived from neighbouring cells by lengthening or shortening (as in Echols, arXiv:2608.13906). For A(27,10,13) the start was the 817-word code Brouwer hosts for A(28,10,14) (https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H), credited in the table to Antoine Olivier, shortened at position 6 (counting from 0, left to right): the words with a 1 there, with that position deleted. Whenever a run found a code of the target size, the next target was one word more, started from that code. A first pass ran random seeds from 1001 upward (at most 20) with a 120 CPU-second limit per run, several at a time; cells whose first pass found nothing went on with longer runs (seeds 5001 upward at 1200 CPU s; earlier, seeds 3001 upward at 3600 CPU s). Even seeds used a short tabu tenure (1 to 5) and no restarts, odd seeds tenure 5 to 15 with a restart after 10^6 iterations without improvement.

What worked: 2 run(s) reached 427 words (277.5 CPU seconds in total); how-we-built-it/COMMANDS.md and chain.tsv list each run's seed and step count. Several random seeds ran in parallel at each size, and at some sizes more than one found a code. Each found code names its parent; how-we-built-it/chain.tsv follows those names back from the 427-word code to the start code. The other codes found along the way are not part of this claim.

What did not: at 428 words, 37 runs (CPU limits 120 s and 1200 s) had found nothing by 2026-11-28T17:42Z; best penalty 2. (Penalty 2 means one pair at distance 8.) The pool was still running when this package was built, so these counts are a snapshot.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds implied for this cell by lengthening or by shortening the hosted codes of neighbouring cells (one or two coordinates) were computed by the contributor's own tooling (none reached the table's lower bound plus one); the novelty review in panel/ reports its own check.
