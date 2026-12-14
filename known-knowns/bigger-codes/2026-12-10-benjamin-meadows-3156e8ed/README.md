# constant-weight-codes: A(26,6,11) >= 12726

## What

The file object/A-26-6-11-12726words.txt (sha256 3156e8ed...) is a list of 12726 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12726 by complement), which exceeds the lower bound 12504 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-10T11:36:31Z, and also exceeds the 12724 words of the open claim on this cell in pull request #1396 and the 12544 and 12723 words of the earlier claims #1364 and #1384 (closed on 2026-12-10 in favour of #1396). At the reading of 2026-12-11T00:00:15Z the table's lower bound for the cell is 12724 (label Ali: Masoud Alipour, email 2026-12-10), which 12726 exceeds by 2.

In numbers: 12726 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's lower bound 12504 (label Mea, an earlier code by the same contributor) at the 2026-12-10 reading, a margin of 222 words then; against the current lower bound 12724 (label Ali: Masoud Alipour, the size of the open claim #1396) at the 2026-12-11 reading, a margin of 2 words. The upper bound is 42017 (label Mo) at both readings. This package contains one object: object/A-26-6-11-12726words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It also contains, as the input of its rebuild, our own 12717-word code how-we-built-it/start-12717words.txt (the output of stage 2 below; not claimed separately).

The construction, in words: three stages, all deterministic given their random seeds, starting from the 12504-word code the table hosted for this cell until 2026-12-10 (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H, still served at that URL on 2026-12-11). Stage 1: four runs of a seeded bit-swap tabu search (how-we-built-it/cwbst.cpp) took the code to 12508 words, one word per run; this 12508-word code is our own code of 2026-12-01, never claimed or hosted. Stages 2 and 3 are two runs of our own implementation of a ruin-and-recreate search with a maximum-independent-set re-solve (how-we-built-it/rr.cpp): each round removes 3% to 12% of the code, lists every weight-11 word compatible with the rest of the code and close to a removed word, re-solves that region by an iterated local search for a maximum independent set, and keeps the result when it is not smaller. Stage 2 (random seed 2) took the 12508-word code to 12717 words in round 19932; stage 3 (random seed 4) continued from that 12717-word code and reached 12726 words in round 9751. The final code shares 10157 of its 12726 words with that 12504-word code, and 9112 with the 12724-word code the table now hosts for the cell (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H). No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays stage 3 only. It starts from the 12717-word code in how-we-built-it/start-12717words.txt (pinned by sha256), runs the ruin-and-recreate program with random seed 4 for 9751 rounds and reproduces the object byte for byte. Stages 1 and 2 are described with their exact commands, seeds and original logs in how-we-built-it/COMMANDS.md and how-we-built-it/logs/, but they are not replayed by this package's rebuild.sh. The whole chain was also replayed once from the download of the 12504-word code: how-we-built-it/logs/full-chain-replay.sh replays stages 1, 2 and 3 and ends in PASS with the object reproduced byte for byte (how-we-built-it/logs/full-chain-replay.log; about 39.2 hours of wall time on a shared machine, CPU time not recorded; details in how-we-built-it/COMMANDS.md).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; about 25 seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 80969175 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the 12717-word code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler and Python 3; one core; the replay in how-we-built-it/logs/rebuild-run.log took 49870.8 CPU seconds, about 13.9 hours, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(26,6,11) = A(26,6,15) | 12504 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T11:36:31Z |
| Brouwer's table (Last-Modified Thu, 10 Dec 2026 23:38:19 GMT) | A(26,6,11) = A(26,6,15) | 12724 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T00:00:15Z |
| open claim, pull request #1396 (masoud-al, opened 2026-12-09) | A(26,6,11) | 12724 | | https://github.com/elder-plinius/V3R1T4S/pull/1396 | 2026-12-10T11:36:41Z |
| claim, pull request #1384 (Denys Piven, opened 2026-12-08, closed 2026-12-10 in favour of #1396) | A(26,6,11) | 12723 | | https://github.com/elder-plinius/V3R1T4S/pull/1384 | 2026-12-10T11:36:41Z |
| claim, pull request #1364 (Denys Piven, opened 2026-12-07, closed 2026-12-10 in favour of #1396) | A(26,6,11) | 12544 | | https://github.com/elder-plinius/V3R1T4S/pull/1364 | 2026-12-10T11:36:41Z |

At the 2026-12-10 reading the table's lower bound 12504 carried label Mea (Benjamin Meadows). At the 2026-12-11 reading the lower bound is 12724 with label Ali ("Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."), the size of the code of the open claim #1396, so the margin of this code over the table is 2 words on that date. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell above 12504. Details, including the page's sha256, the extracted cell and the start code's hash: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claims above. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new method: ruin and recreate with a maximum-independent-set re-solve is the method of the claim #1364 (and the ruin-and-recreate principle is older); the programs here are our own implementations, and the search started from our own 12508-word code, not from the code of any other claim.
- Not a measured CPU time for the whole chain: rebuild.sh replays stage 3 from the included 12717-word code, and the one full-chain replay included did not record its CPU time (see "What the rebuild replays" above).
- Maximality of the code was not checked.
- The code was not in Brouwer's table at the fetches above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the start code of stage 1).
- Benjamin Meadows: the table's lower bound 12504 until 2026-12-10 and its code a26.6.11.12504H (label Mea; the subject of pull request #1316 in this repository), the start of stage 1.
- Denys Piven, pull request #1364 (opened 2026-12-07; closed 2026-12-10 in favour of #1396): an independent, earlier improvement of this cell to 12544 words. It first observed publicly that the hosted 12504-word code is not maximal (the word 001F003F can be added), and it reached 12544 by ruin and recreate (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The search here follows that method in its own implementation.
- Denys Piven, pull request #1384 (opened 2026-12-08; closed 2026-12-10 in favour of #1396): 12723 words, by an iterated local search started from his own 12548-word code.
- masoud-al, pull request #1396 (opened 2026-12-09, open): 12724 words, a code its package credits to its contributor, starting from the 12723-word code of #1384. The table's current lower bound 12724 for this cell carries label Ali: Masoud Alipour, email 2026-12-10.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the stage-1 program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code).
- B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195: the upper bound 42017 (label Mo).
- Benjamin Meadows (programs, search, checking and packaging).
