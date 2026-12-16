# How we found it (contributor text, unverified)

Method: improve the best code we had for this cell with two kinds of local search.

The 12504-word code the table hosted for this cell until 2026-12-10 came from a chain of seeded bit-swap tabu runs, one word at a time, started from the 8733-word A(25,6,11) code hosted with the table (credited to Jiang Chang, label Cha) lengthened by a 0 coordinate (pull request #1316 of this repository). Four more runs of the same search, on 2026-11-30 and 2026-12-01, took it to 12508 words (how-we-built-it/chain.tsv); that code was not claimed.

The tabu search added words one at a time and slowly. A ruin-and-recreate search (how-we-built-it/rr.cpp, an implementation of the method of pull request #1364 on this cell) was then started from the 12508-word code with random seed 2 for 20000 rounds; it reached 12717 words in round 19932 (how-we-built-it/logs/original-rr-seed2-run.log). A continuation run from that 12717-word code with random seed 4 for 20000 rounds reached 12726 words in round 9751 (the code of pull request #1425) and 12728 words in round 18662 (the code of pull request #1445), and found nothing larger up to round 20000 (how-we-built-it/logs/original-rr-seed4-run.log). A further continuation run from that 12728-word code with random seed 7 for 20000 rounds reached 12729 words in round 18105 (the code of pull request #1448) and found nothing larger up to round 20000 (how-we-built-it/logs/original-rr-seed7-run.log). A continuation run from that 12729-word code with random seed 11 for 20000 rounds reached 12730, 12731, 12732, 12733 and 12734 words in rounds 383, 6733, 7311, 12684 and 16297, and found nothing larger up to round 20000 (how-we-built-it/logs/original-rr-seed11-run.log). A continuation run from that 12734-word code with random seed 13 for 20000 rounds reached 12735, 12736, 12737, 12738, 12739, 12740 and 12741 words in rounds 3736, 5611, 5689, 6263, 6601, 10933 and 11082, and found nothing larger up to round 20000 (how-we-built-it/logs/original-rr-seed13-run.log). The object is the output of that run at round 11082, rebuilt with `--rounds 11082`; the 12734-word code it started from is the output of the seed-11 run at round 16297, rebuilt with `--rounds 16297` (how-we-built-it/start-12734words.txt).

No other runs are reported here.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds or other seeds give larger codes is not part of this claim.
