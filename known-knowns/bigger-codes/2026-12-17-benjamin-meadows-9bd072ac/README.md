# constant-weight-codes: A(28,8,11) >= 3888

## What

The file object/A-28-8-11-3888words.txt (sha256 9bd072ac...) is a list of 3888 distinct binary words of length 28, each of weight 11, with minimum Hamming distance 8 (so also A(28,8,17) at least 3888 by complement), which exceeds the lower bound 3842 and does not exceed the upper bound 11896 of the A(28,8,11) cell as recorded in RECORD.md from the table fetched at 2026-12-18T11:00:09Z. It also exceeds every claim on this cell in this repository (3838 words in pull request #1369, open, an earlier code of the same contributor; 3802 words in pull request #440, closed; 3785 words in row 18 of TROPHY_CASE.md) and the largest public code for this cell that we know of, the 3879-word code published by VerifyHash on 2026-12-13 (Zenodo DOI 10.5281/zenodo.25165278), which is the start code of the search here.

In numbers: 3888 binary words of length 28 and weight 11 with minimum Hamming distance 8, against the table's lower bound 3842 (label Fra: Thibaud Francony), a margin of 46 words, and against VerifyHash's 3879-word code, not in the table at the fetch above, a margin of 9 words; the upper bound is 11896 (label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467). This package contains one object: object/A-28-8-11-3888words.txt (one word per line as 28 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It also contains, as inputs of its rebuild, VerifyHash's 3879-word code how-we-built-it/start-3879words.txt (byte for byte the file codes/a28_8_11_3879.txt of their release, MIT licence, notice in how-we-built-it/LICENSE-VERIFYHASH) and our own 3887-word code how-we-built-it/stage1-3887words.txt (the output of stage 1 below; not claimed here or elsewhere).

The construction, in words: two runs of our own implementation of a ruin-and-recreate search with a maximum-independent-set re-solve (how-we-built-it/rr.cpp). Each round removes a region of the code (at least 3% of its words and at most 166), lists every weight-11 word compatible with the rest of the code and closer than 8 to a removed word, re-solves that region by an iterated local search for a maximum independent set, and keeps the result when it is not smaller. Stage 1 (random seed 1) started from VerifyHash's 3879-word code and reached 3880 words in round 3202, 3881 in round 3940, 3882 in round 11624, 3883 in round 13381, 3884 in round 16069, 3885 in round 17749, 3886 in round 18056 and 3887 in round 18086, and found nothing larger up to round 20000. Stage 2 (random seed 5) continued from that 3887-word code and reached 3888 words in round 180. The object shares 3811 of its 3888 words with the 3887-word code and 3702 with the 3879-word start code. It shares at most 2 words (as written or with the coordinate order of one file reversed) with each of the table's 3842-word code, the table's earlier 3832-word code, the hosted code i28.11 (2688 words), the 3838-word code of pull request #1369 and the 3785-word code of TROPHY_CASE.md. No symmetry group is claimed; the search does not keep the order-192 permutation group under which the start code is invariant.

What the rebuild replays: how-we-built-it/rebuild.sh replays both stages. It checks the sha256 of the included 3879-word code, compiles the program, runs stage 1 with random seed 1 for 18086 rounds and checks that its output is byte for byte the included 3887-word code, then runs stage 2 with random seed 5 for 180 rounds on that output and reproduces the object byte for byte; the log of one run is how-we-built-it/logs/rebuild-run.log.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 1.19 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 7556328 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C++17 compiler and Python 3; one core; the run in how-we-built-it/logs/rebuild-run.log took 98036.4 CPU seconds, about 27.2 hours, compiling included; stage 2 alone, 180 rounds from how-we-built-it/stage1-3887words.txt, can be run by itself: RUN_IT_YOURSELF.md). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 17 Dec 2026 22:40:03 GMT) | A(28,8,11) = A(28,8,17) | 3842 | 11896 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-18T11:00:09Z |
| VerifyHash, release "New Record Constant-Weight Binary Code: A(28, 8, 11) >= 3879" (2026-12-13), the start code here | A(28,8,11) | 3879 | | https://doi.org/10.5281/zenodo.25165278 and https://github.com/verifyhash/coding-theory-records/tree/main/releases/185-record-constant-weight-code-a28-8-11-3879 | 2026-12-18T11:00:13Z |
| claim, pull request #1369 (Benjamin Meadows, opened 2026-12-08; open as of 2026-12-18T11:00:13Z) | A(28,8,11) | 3838 | | https://github.com/elder-plinius/V3R1T4S/pull/1369 | 2026-12-18T11:00:13Z |
| claim, pull request #440 (calgulbenkian, opened 2026-10-18, closed 2026-11-15 without merging) | A(28,8,11) | 3802 | | https://github.com/elder-plinius/V3R1T4S/pull/440 | 2026-12-18T11:00:13Z |
| TROPHY_CASE.md row 18 of this repository (first release, 2026-10-12) | A(28,8,11) | 3785 | | https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md | 2026-12-18T11:00:13Z |

The table's lower bound 3842 carries label Fra ("Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."). Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound, the public 3879-word code and the claims above. The upper bound is 11896.
- Only A(28,8,11) (and its complement cell A(28,8,17)).
- Not a new method: ruin and recreate with a maximum-independent-set re-solve is the method of pull request #1364 of this repository (and the ruin-and-recreate principle is older); the program here is our own implementation, with the same source files (same sha256) as the package of our merged claim #1460 on A(26,6,11) (known-knowns/bigger-codes/2026-12-13-benjamin-meadows-5c2342dc/how-we-built-it/).
- Not a construction from scratch: the object is a local improvement of VerifyHash's 3879-word code, and 3702 of its 3888 words are words of that code.
- Maximality of the code was not checked.
- The code was not in Brouwer's table at the fetch above.

## Credits

- VerifyHash: the 3879-word A(28,8,11) code, release 185 of https://github.com/verifyhash/coding-theory-records (MIT licence), archived as Zenodo DOI 10.5281/zenodo.25165278 (version 1.2.0, published 2026-12-13); the start code of the search, included as how-we-built-it/start-3879words.txt with its licence notice. Its README describes the code as invariant under a permutation group of order 192 with 44 orbits and names no earlier code it was built from; it shares 1 word with the table's 3842-word code (2 with the coordinate order reversed).
- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- Thibaud Francony (label Fra in the table): the table's lower bound 3842 and its hosted code https://aeb.win.tue.nl/codes/cwc/d8/a28.8.11.3842H, compared against; not used in the construction.
- Benjamin Meadows: the 3838-word code of pull request #1369 (opened 2026-12-08), exceeded here by 50 words; not used in the construction.
- calgulbenkian, pull request #440 (opened 2026-10-18, closed 2026-11-15): 3802 words, an earlier claim on this cell. TROPHY_CASE.md row 18: 3785 words, from the repository's first release.
- Denys Piven, pull request #1364 of this repository (A(26,6,11)): the ruin-and-recreate search with a maximum-independent-set re-solve that the program here follows in its own implementation.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467: the upper bound 11896 (label KT).
- William Echols, arXiv:2608.13906, and Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (program, search, checking and packaging).
