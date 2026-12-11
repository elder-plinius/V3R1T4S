# How we found it (contributor text, unverified)

Method: improve the best code we had for this cell with two kinds of local search.

The 12504-word code the table hosted for this cell until 2026-12-10 came from a chain of seeded bit-swap tabu runs, one word at a time (pull request #1316 of this repository). Four more runs of the same search, on 2026-11-30 and 2026-12-01, took it to 12508 words (how-we-built-it/chain.tsv); that code was not claimed.

The tabu search added words one at a time and slowly. A ruin-and-recreate search (how-we-built-it/rr.cpp, an implementation of the method of pull request #1364 on this cell) was then started from the 12508-word code with random seed 2 for 20000 rounds; it reached 12717 words in round 19932 (how-we-built-it/logs/original-rr-seed2-run.log). A continuation run from that 12717-word code with random seed 4 reached 12726 words in round 9751 (how-we-built-it/logs/original-rr-seed4-run.log, up to that round). The object is the output of that run at round 9751, rebuilt with `--rounds 9751`.

No other runs are reported here.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds or other seeds give larger codes is not part of this claim.
- This package's rebuild.sh replays the seed-4 run only, from the included 12717-word code. The whole chain was replayed once from the download (how-we-built-it/logs/full-chain-replay.log); that run's CPU time was not recorded.
