# constant-weight-codes: A(28,8,12) >= 4965

## What

The file object/A-28-8-12-4965words.txt (sha256 65045bc3...) is a list of 4965 distinct binary words of length 28, each of weight 12, with minimum Hamming distance 8 (so also A(28,8,16) at least 4965 by complement), which exceeds the lower bound 4962 and does not exceed the upper bound 17008 of the A(28,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-18T17:33:23Z. It also exceeds every claim on this cell in this repository and every public code for it that was found (the-record-we-beat/RECORD.md).

In numbers: 4965 binary words of length 28 and weight 12 with minimum Hamming distance 8, against the table's lower bound 4962 (label Pl: Pliny the Liberator (elder-plinius)), a margin of 3 words; the upper bound is 17008 (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). This package contains one object: object/A-28-8-12-4965words.txt (one word per line as 28 characters 0/1, after a one-line `#` description written by the search program). It also contains, as the input of its rebuild, our own 4964-word code how-we-built-it/start-4964words.txt (sha256 116d3d1a...), an unclaimed intermediate code of the same search; it is not claimed separately here.

The construction, in words: a seeded search for large independent sets in the conflict graph of a code and its low-conflict neighbours, in rounds. The search started from the table's 4962-word code by Pliny the Liberator (https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H; the same words, in the same order, as this repository's file known-knowns/bigger-codes/codes/A28_8_12_4962.txt, row 19 of TROPHY_CASE.md), its only start code for this cell. One run of the round driver went from 4962 words to 4963 (round 2), 4964 (round 3) and, after three rounds at 4964, 4965 (round 7, the round this package replays). Each round does two things. First, an exact scan lists every weight-12 word of length 28 outside the current code that is at distance below 8 from at most 8 of its words, with those words. Then an iterated local search for a maximum independent set runs, in 3 lanes, in the graph on the code's words and these candidates, where two words are joined when their distance is below 8; it also inserts batches of pairwise compatible candidates, completed within the region of code words they displace (by an exact maximum independent set when that region holds at most 64 candidates, greedily otherwise). Between rounds, a second local search recombines the equally large codes found so far into one code of the same size with as many candidates in conflict with a single code word as it can find. The last round, the one this package replays, starts from the 4964-word code in how-we-built-it/start-4964words.txt. Its scan keeps 4150 candidate words. In its search, run as 3 lanes with random seeds 14018 to 14020, the lane with seed 14020 first reached 4965 words at its iteration 8175 and ended at iteration 48000 with that code. The object shares 4339 of its 4965 words with the 4964-word start code and 4131 with Pliny the Liberator's 4962-word code (224 with that file's coordinates reversed). No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays the last round. It starts from the 4964-word code in how-we-built-it/start-4964words.txt (pinned by sha256). It rebuilds the round's candidate file with the scan (how-we-built-it/plowscan.cpp) and checks that file's sha256 against the original and that it is byte for byte the included how-we-built-it/candidates-4964words.low. It runs the search (how-we-built-it/poolmisfhymt10.cpp) with the original command line to its end, checks that the lane with seed 14020 ended at 4965 words after 48000 iterations, and compares that lane's file with the object byte for byte, its first line (the command line, the lane seed and the iteration) included. The log of one such run is how-we-built-it/logs/rebuild-run.log. The rounds before the last one are not replayed by this package. how-we-built-it/logs/lineage.tsv lists the last round's start code and the earlier files it descends from, as far as the search folder still held them (codes and candidate files, each with its sha256, its number of lines and the command line its program wrote into it; COMMANDS.md explains how the table was made and the rows whose files were overwritten). The only file in it that comes from outside the search is the table's code named above. The program that recombines codes between rounds keeps, among lanes with equal scores, the one that finishes first, so its output can depend on thread timing; the earlier rounds are recorded, not claimed to be reproducible.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took real 1.84 s, user 1.78 s, sys 0.05 s on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 12323130 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the 4964-word code: `sh how-we-built-it/rebuild.sh` (g++ with C++17 and threads, and Python 3; well under 1 GB of memory; the run in how-we-built-it/logs/rebuild-run.log took 1m26.34s user and 0m0.45s system CPU, 86.8 CPU seconds, compiling included, and 84 seconds of wall time). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 18 Dec 2026 15:22:49 GMT) | A(28,8,12) = A(28,8,16) | 4962 | 17008 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-18T17:33:23Z |

The table's lower bound 4962 carries label Pl ("Pl: Pliny the Liberator (elder-plinius), emails, 2026-10-13,16, with 30 new codes."); its hosted code https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H shares 4131 words with the object as the two files are written. The only entry in this repository for this cell is row 19 of TROPHY_CASE.md, A(28,8,12) >= 4962 (the code known-knowns/bigger-codes/codes/A28_8_12_4962.txt, the same words as the table's 4962-word code); the object has 3 words more. No pull request names this cell or its mirror cell A(28,8,16): a search of the repository's pull requests and issues for "A(28,8,12)", "A(28,8,16)" and "28,8,12" returned none, and none of the 140 pull requests whose title contains "constant-weight" names either cell. Main branch read at commit f74d96a764569e8c1b6c59984784c593bca07cc4. Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 17008.
- Only A(28,8,12) (and its complement cell A(28,8,16)).
- Not a new construction from scratch: the code descends from Pliny the Liberator's 4962-word code, the table's code for this cell; 4131 of the object's 4965 words are words of that code.
- Only the last round is replayed here; the rounds before it are documented (how-we-built-it/COMMANDS.md, how-we-built-it/logs/lineage.tsv) but not replayed.
- Maximality of the code (whether a further word can be added) was not checked here.
- The code was not in Brouwer's table at the fetch above.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted code named here).
- Pliny the Liberator (elder-plinius): the 4962-word code the table lists for A(28,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H, label Pl), also row 19 of this repository's TROPHY_CASE.md (file known-knowns/bigger-codes/codes/A28_8_12_4962.txt, built, by known-knowns/bigger-codes/how-we-built-it/README.md, from the table's earlier 4927-word code a28.8.12.4927H, unlabelled, 2010). It is the only code from outside the search in the ancestry of this code (every round descends from it); the object shares 4131 of its words with it.
- Diogo V. Andrade, Mauricio G. C. Resende and Renato F. Werneck, "Fast local search for the maximum independent set problem", Journal of Heuristics 18 (2012): the iterated local search scheme ((1,2)-swaps, forced insertion of an old vertex as perturbation) that the search program's local search follows.
- Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467: the upper bound 17008 (label KT).
- Benjamin Meadows (search, checking and packaging).
