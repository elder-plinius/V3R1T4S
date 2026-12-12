# constant-weight-codes: A(26,6,11) >= 12728

## What

The file object/A-26-6-11-12728words.txt (sha256 43f8fbcb...) is a list of 12728 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12728 by complement), which exceeds the lower bound 12724 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-12T21:58:55Z. It also exceeds the open claims on this cell in this repository: 12724 words in pull request #1396, 12726 words in pull request #1425 (an earlier code of the same contributor, from the same search run) and 12727 words in pull request #1439.

In numbers: 12728 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's lower bound 12724 (label Ali: Masoud Alipour), a margin of 4 words; the upper bound is 42017 (label Mo). This package contains one object: object/A-26-6-11-12728words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It also contains, as the input of its rebuild, our own 12717-word code how-we-built-it/start-12717words.txt (the output of stage 2 below; not claimed separately).

The construction, in words: three stages, all deterministic given their random seeds, starting from the 12504-word code the table hosted for this cell until 2026-12-10 (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H, still served at that URL on 2026-12-12). Stage 1: four runs of a seeded bit-swap tabu search (how-we-built-it/cwbst.cpp) took the code to 12508 words, one word per run; this 12508-word code is our own code of 2026-12-01, never claimed or hosted. Stages 2 and 3 are two runs of our own implementation of a ruin-and-recreate search with a maximum-independent-set re-solve (how-we-built-it/rr.cpp): each round removes 3% to 12% of the code, lists every weight-11 word compatible with the rest of the code and close to a removed word, re-solves that region by an iterated local search for a maximum independent set, and keeps the result when it is not smaller. Stage 2 (random seed 2) took the 12508-word code to 12717 words in round 19932; stage 3 (random seed 4) continued from that 12717-word code and reached 12726 words in round 9751 (the code of pull request #1425), 12727 words in round 16891 and 12728 words in round 18662. The final code shares 10134 of its 12728 words with the 12504-word code and 9097 with the 12724-word code the table now hosts for the cell (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H). No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays stage 3. It starts from the 12717-word code in how-we-built-it/start-12717words.txt (pinned by sha256), runs the ruin-and-recreate program with random seed 4 for 18662 rounds and reproduces the object byte for byte; the log of one run is how-we-built-it/logs/rebuild-run.log. Stages 1 and 2 are described with their exact commands, seeds and original logs in how-we-built-it/COMMANDS.md and how-we-built-it/logs/, and are not replayed by this package. A replay of stages 1 and 2 from the download of the 12504-word code, which rebuilds the 12717-word start file, is part of the package of pull request #1425 (how-we-built-it/logs/full-chain-replay.log at https://github.com/TheBenMeadows/V3R1T4S/tree/2a1001133c7ca94abf5f594008d2ed8ccd7dc809/known-knowns/bigger-codes/2026-12-10-benjamin-meadows-3156e8ed).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 11.9 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 80994628 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the 12717-word code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler and Python 3; one core; the run in how-we-built-it/logs/rebuild-run.log took 20379.8 CPU seconds, about 5.7 hours, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sat, 12 Dec 2026 21:11:27 GMT) | A(26,6,11) = A(26,6,15) | 12724 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-12T21:58:55Z |
| open claim, pull request #1439 (Denys Piven, opened 2026-12-12) | A(26,6,11) | 12727 | | https://github.com/elder-plinius/V3R1T4S/pull/1439 | 2026-12-12T21:59:23Z |
| open claim, pull request #1425 (Benjamin Meadows, opened 2026-12-11) | A(26,6,11) | 12726 | | https://github.com/elder-plinius/V3R1T4S/pull/1425 | 2026-12-12T21:59:23Z |
| open claim, pull request #1396 (masoud-al, opened 2026-12-09) | A(26,6,11) | 12724 | | https://github.com/elder-plinius/V3R1T4S/pull/1396 | 2026-12-12T21:59:23Z |

The table's lower bound 12724 carries label Ali ("Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."); its hosted code has the same 12724 words as the object of #1396. The object here shares 9043 of its words with the 12727-word code of #1439 (after writing both in the same coordinate order; 25 as the two files are written). Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell above 12504. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claims above. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new method: ruin and recreate with a maximum-independent-set re-solve is the method of the claim #1364 (and the ruin-and-recreate principle is older); the programs here are our own implementations, and the search started from our own 12508-word code, not from the code of any other claim.
- Maximality of the code was not checked.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the start code of stage 1).
- Benjamin Meadows: the table's lower bound 12504 until 2026-12-10 and its code a26.6.11.12504H (label Mea; the subject of pull request #1316 in this repository), the start of stage 1; and the 12726-word code of pull request #1425, an earlier state of the stage-3 run.
- masoud-al, pull request #1396 (opened 2026-12-09, open): 12724 words. The table's lower bound 12724 for this cell carries label Ali: Masoud Alipour, email 2026-12-10.
- Denys Piven, pull request #1439 (opened 2026-12-12, open): 12727 words, by an iterated local search started from the table's 12724-word code. Pull request #1364 (opened 2026-12-07; closed 2026-12-10 in favour of #1396): an earlier improvement of this cell to 12544 words; it first observed publicly that the hosted 12504-word code is not maximal (the word 001F003F can be added), and it reached 12544 by ruin and recreate (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The search here follows that method in its own implementation. Pull request #1384 (opened 2026-12-08; closed 2026-12-10 in favour of #1396): 12723 words.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the stage-1 program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code).
- B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195: the upper bound 42017 (label Mo).
- Benjamin Meadows (programs, search, checking and packaging).
