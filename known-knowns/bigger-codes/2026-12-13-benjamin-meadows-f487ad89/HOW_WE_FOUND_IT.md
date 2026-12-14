# How we found it (contributor text, unverified)

Method: seeded bit-swap tabu search (Rosin's bit-swap tabu search, arXiv:2603.00174, started from a known code as in Echols, arXiv:2608.13906), run as a worker pool over many open cells of Brouwer's constant-weight table. For A(27,8,12) the start was the 3387-word code Brouwer hosts for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), an earlier code by the same contributor, built by the same search from Kerem Dilker's 3374-word code (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H; pull request #1262). Whenever a run found a code of the target size, the next target was one word more, started from that code. For each target a first pass ran random seeds 1001 to 1020 with a 120 CPU-second limit per run, several at a time; when the first pass found nothing, longer runs followed (seeds 5001 upward at 1200 CPU s). Even seeds used a short tabu tenure (1 to 5) and no restarts, odd seeds tenure 5 to 15 with a restart after 10^6 iterations without improvement.

What worked: 14 runs, one per added word, took the 3387-word code to 3401 words (4775.8 CPU seconds in total); how-we-built-it/COMMANDS.md and how-we-built-it/chain.tsv list each run's seed and step count. The first 13 runs, to 3400 words, are those of pull request #1347. At 3401 words the pool ran the 20 first-pass runs and then 1200-second runs with seeds 5001 upward; the run with seed 5081 found the 3401-word code on 2026-12-12 at 18:59:03 UTC after 999.5 CPU seconds. Several random seeds ran in parallel at each size; the other codes found along the way are not part of this claim.

What did not: at 3401 words the other 100 runs (20 with a 120-second limit, 80 with a 1200-second limit) found nothing; each ended at penalty 2 (one pair at distance 6). At 3402 words the pool had finished 107 runs (20 with a 120-second limit, 87 with a 1200-second limit) when their records were read at 2026-12-13T04:58:31Z, all ending at penalty 2. how-we-built-it/logs/runs-at-3401-and-3402.tsv lists every finished run at 3401 and 3402 words as the pool recorded it (seed, CPU limit, result, penalty, CPU seconds, steps, finish time).

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
