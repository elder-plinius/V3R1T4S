# How we found it (contributor text, unverified)

Method: seeded bit-swap tabu search (Rosin's bit-swap tabu search, arXiv:2603.00174, started from a known code as in Echols, arXiv:2608.13906), run as a worker pool over many open cells of Brouwer's constant-weight table. For this cell the run that succeeded used one of the neighbour seeds: the search alternates, before a cell's first success, between the code hosted for the cell and codes derived from neighbouring cells by lengthening or shortening (as in Echols, arXiv:2608.13906). For A(26,6,11) the start was the 8733-word code Brouwer hosts for A(25,6,11) (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H), credited in the table to Jiang Chang, lengthened by appending a 0 to every word. Whenever a run found a code of the target size, the next target was one word more, started from that code. A first pass ran random seeds from 1001 upward (at most 20) with a 120 CPU-second limit per run, several at a time; cells whose first pass found nothing went on with longer runs (seeds 5001 upward at 1200 CPU s; earlier, seeds 3001 upward at 3600 CPU s). Even seeds used a short tabu tenure (1 to 5) and no restarts, odd seeds tenure 5 to 15 with a restart after 10^6 iterations without improvement.

What worked: 279 run(s) reached 12504 words (4773.4 CPU seconds in total); how-we-built-it/COMMANDS.md and chain.tsv list each run's seed and step count. Several random seeds ran in parallel at each size, and at some sizes more than one found a code. Each found code names its parent; how-we-built-it/chain.tsv follows those names back from the 12504-word code to the start code. The other codes found along the way are not part of this claim.

What did not: nothing is reported here at 12505 words: the search went on after this code and found larger codes for this cell, which are not part of this claim (this package was fixed at 12504 words before they were checked). (Penalty 2 means one pair at distance 4.) The pool was still running when this package was built, so these counts are a snapshot.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds implied for this cell by lengthening or shortening, at one coordinate, the word lists Brouwer hosts for the four neighbouring cells (length n-1 with weight w or w-1, length n+1 with weight w or w+1) were computed by the contributor's own tooling: the largest was 11466 words, below 12504. Neighbouring codes hosted only as a group description (files named i...) were not expanded. The novelty review in panel/ reports its own check.
