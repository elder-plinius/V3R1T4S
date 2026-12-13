# How we found it (contributor text, unverified)

Method: seeded bit-swap tabu search (Rosin's bit-swap tabu search, arXiv:2603.00174, started from a known code as in Echols, arXiv:2608.13906), run as a worker pool over many open cells of Brouwer's constant-weight table. For A(27,8,12) the start was the 3387-word code Brouwer hosts for A(27,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), an earlier code by the same contributor, which the table listed with label Mea before its 3393 (label Mea) of 2026-12-03. Whenever a run found a code of the target size, the next target was one word more, started from that code. A first pass ran random seeds from 1001 upward (at most 20) with a 120 CPU-second limit per run, several at a time; cells whose first pass found nothing went on with longer runs (seeds 5001 upward at 1200 CPU s; earlier, seeds 3001 upward at 3600 CPU s). Even seeds used a short tabu tenure (1 to 5) and no restarts, odd seeds tenure 5 to 15 with a restart after 10^6 iterations without improvement.

What worked: 13 run(s) reached 3400 words (3776.3 CPU seconds in total); how-we-built-it/COMMANDS.md and chain.tsv list each run's seed and step count. Several random seeds ran in parallel at each size. Each found code names its parent; how-we-built-it/chain.tsv follows those names back from the 3400-word code to the start code. The other codes found along the way are not part of this claim.

What did not: at 3401 words, 20 runs (CPU limit 120 s) had found nothing by 2026-12-03T22:56Z; best penalty 2. (Penalty 2 means one pair at distance 6.) The pool was still running when this package was built, so these counts are a snapshot.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds implied for this cell by lengthening or shortening, at one coordinate, the word lists Brouwer hosts for the four neighbouring cells (length n-1 with weight w or w-1, length n+1 with weight w or w+1) were computed by the contributor's own tooling: the largest was 3196 words, below 3400. Neighbouring codes hosted as a group description (files named i...) were expanded first. The novelty review in panel/ reports its own check.
