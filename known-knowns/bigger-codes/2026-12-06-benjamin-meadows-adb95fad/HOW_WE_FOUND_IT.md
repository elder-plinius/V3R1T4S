# How we found it (contributor text, unverified)

Method: seeded bit-swap tabu search (Rosin's bit-swap tabu search, arXiv:2603.00174, started from a known code as in Echols, arXiv:2608.13906), run by a watcher that reads Brouwer's table every hour and starts a job whenever a cell gets a new lower bound with a hosted code file. On 2026-12-06 the table (Last-Modified 17:29:09 GMT) changed A(29,12,12) to 124 with label Mur (Rusty McMurray, email 2026-12-06) and linked his code https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124. The job started from that code: a first stage (spanswap.cpp, 201.8 CPU seconds) found nothing larger, then the tabu search ran two seeds at a time from 1001 upward, 120 CPU seconds per run, at target size one more than the best code so far. Even seeds used a short tabu tenure (1 to 5) and no restarts, odd seeds tenure 5 to 15 with a restart after 10^6 iterations without improvement.

What worked: 5 runs reached 125, 126, 127, 128 and 129 words in turn (177.6 CPU seconds in total); how-we-built-it/COMMANDS.md and chain.tsv list each run's seed and step count. how-we-built-it/logs/job.log is the full log of the job.

What did not: of the 28 tabu-search runs, 21 ended at the 120-second limit without reaching their target (how-we-built-it/logs/original-runs.tsv), among them all 12 runs at 130 words (seeds 1017 to 1028), which ended with penalty 4 or 6; after those 12 the job stopped. The whole job used 2995.3 CPU seconds.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group, and none was searched for.
- Whether the code is maximal (no further word can be added) was not checked here.
- Bounds implied for this cell by lengthening, shortening and complementing the codes Brouwer hosts for neighbouring cells are checked in panel/novelty.md.
