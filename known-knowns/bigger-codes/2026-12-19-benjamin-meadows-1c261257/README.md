# constant-weight-codes: A(26,6,11) >= 12750

## What

The file object/A-26-6-11-12750words.txt (sha256 1c261257...) is a list of 12750 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12750 by complement), which exceeds the lower bound 12724 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-19T20:43:09Z. It also exceeds every claim on this cell in this repository, the largest being the 12741 words of pull request #1460 (merged 2026-12-16T13:06:03Z, the previous best for this cell in the repository); the margin over it is 9 words, and the margin over the table's lower bound is 26 words. The 12741-word code of #1460 is an earlier code of the same contributor and is the start of the search here.

In numbers: 12750 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's lower bound 12724 (label Ali: Masoud Alipour), a margin of 26 words, and against the 12741-word code of #1460, merged and the previous best for this cell in the repository, a margin of 9 words; the upper bound is 42017 (label Mo). This package contains one object: object/A-26-6-11-12750words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It also contains, as the input of its rebuild, the object of pull request #1460 unchanged, how-we-built-it/start-12741words.txt (sha256 5c2342dc...), our own code.

The construction, in words: four stages, all deterministic given their random seeds, starting from the 12741-word object of pull request #1460 (stages 1 to 6 of that package). Each stage is a run of our own implementation of a ruin-and-recreate search with a maximum-independent-set re-solve (how-we-built-it/rr.cpp, the same program, byte for byte, as in #1460): each round removes 3% to 12% of the code, lists every weight-11 word compatible with the rest of the code and close to a removed word, re-solves that region by an iterated local search for a maximum independent set, and keeps the result when it is not smaller. Stage 7 (random seed 15) took the 12741-word code to 12742 words in round 7784. Stage 8 (random seed 18) continued from that code and reached 12745 words in round 11802. Stage 9 (random seed 21) continued from that code and reached 12746 words in round 7117. Stage 10 (random seed 26) continued from that code and reached 12750 words in round 17200. The final code shares 12220 of its 12750 words with the 12741-word code of #1460, 9961 with the 12504-word code from which the search of #1460 started (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H), 8390 with the 8733-word A(25,6,11) code that 12504-word code was built from, lengthened by a 0 coordinate, and 9032 with the 12724-word code the table hosts for the cell (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H). No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays all four stages in a row. It starts from the 12741-word code in how-we-built-it/start-12741words.txt (pinned by sha256; the same file as the object of #1460 in this repository's main branch), runs the ruin-and-recreate program with random seeds 15, 18, 21 and 26 for 7784, 11802, 7117 and 17200 rounds, each run reading the previous run's output file, checks the sha256 of each stage's output file, and reproduces the object byte for byte; the log of one full run is how-we-built-it/logs/rebuild-run.log. Stages 1 to 6, which made the 12741-word code, are documented and replayed in the package of pull request #1460 and the packages it names (how-we-built-it/COMMANDS.md, last section), not in this package.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 11.8 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 81274875 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the 12741-word code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler and Python 3; one core; the run in how-we-built-it/logs/rebuild-run.log took 55517.3 CPU seconds, about 15.4 hours, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sat, 19 Dec 2026 14:10:04 GMT) | A(26,6,11) = A(26,6,15) | 12724 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-19T20:43:09Z |
| claim, pull request #1460 (Benjamin Meadows, opened 2026-12-14; merged 2026-12-16, the previous best for this cell in the repository) | A(26,6,11) | 12741 | | https://github.com/elder-plinius/V3R1T4S/pull/1460 | 2026-12-19T20:43:12Z |
| claim, pull request #1448 (Benjamin Meadows, opened 2026-12-13; closed without merging on 2026-12-14) | A(26,6,11) | 12729 | | https://github.com/elder-plinius/V3R1T4S/pull/1448 | 2026-12-19T20:43:12Z |
| claim, pull request #1445 (Benjamin Meadows, opened 2026-12-12; closed without merging on 2026-12-13) | A(26,6,11) | 12728 | | https://github.com/elder-plinius/V3R1T4S/pull/1445 | 2026-12-19T20:43:12Z |
| claim, pull request #1439 (Denys Piven, opened 2026-12-12; closed without merging on 2026-12-17) | A(26,6,11) | 12727 | | https://github.com/elder-plinius/V3R1T4S/pull/1439 | 2026-12-19T20:43:12Z |
| claim, pull request #1425 (Benjamin Meadows, opened 2026-12-11; merged 2026-12-14) | A(26,6,11) | 12726 | | https://github.com/elder-plinius/V3R1T4S/pull/1425 | 2026-12-19T20:43:12Z |
| claim, pull request #1396 (masoud-al, opened 2026-12-09; open (draft: true, not merged) as of 2026-12-19T20:43:12Z) | A(26,6,11) | 12724 | | https://github.com/elder-plinius/V3R1T4S/pull/1396 | 2026-12-19T20:43:12Z |

The table's lower bound 12724 carries label Ali ("Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."); its hosted code has the same 12724 words as the object of #1396. TROPHY_CASE.md of this repository lists A(26,6,11) >= 12222 (row 12, known-knowns/bigger-codes/codes/A26_6_11_12222.txt). Earlier claims on this cell in the repository, all closed without merging: #1276 (12335 words) and #1316 (12504 words) by Benjamin Meadows, #1364 (12544 words) and #1384 (12723 words) by Denys Piven. The object shares 8982 of its words with the 12727-word code of #1439 (after writing both in the same coordinate order; 26 as the two files are written). The repository https://github.com/DenysPiven/constant-weight-codes holds the 12741-word code of #1460 for this cell (the same 12741 words, written in hexadecimal with the coordinates in the reverse order, with a link to #1460) and nothing larger. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell above 12504. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claims above. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new method: ruin and recreate with a maximum-independent-set re-solve is the method of the claim #1364 (and the ruin-and-recreate principle is older); the program here is our own implementation, the same as in #1460, and the search continued from our own 12741-word code of #1460, not from the code of any other claim.
- Maximality of the code was not checked.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the 12504-word code from which the search of #1460 started).
- Benjamin Meadows: the 12741-word code of pull request #1460 (merged on 2026-12-16; the previous best for this cell in the repository, exceeded here by 9 words, against 26 over the table), the start of stage 7 here, and its ancestors: the table's earlier lower bound 12504 and its code a26.6.11.12504H (label Mea; pull request #1316) and the 12726-word, 12728-word and 12729-word codes of pull requests #1425, #1445 and #1448.
- Jiang Chang (label Cha in the table; arXiv:2611.00173): the 8733-word code for A(25,6,11), https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H, from which the 12504-word code was built (pull request #1316); the object shares 8390 of its words with that code lengthened by appending a 0 coordinate.
- masoud-al, pull request #1396 (opened 2026-12-09): 12724 words. The table's lower bound 12724 for this cell carries label Ali: Masoud Alipour, email 2026-12-10.
- Denys Piven, pull request #1439 (opened 2026-12-12; closed on 2026-12-17 as superseded by #1460): 12727 words, by an iterated local search started from the table's 12724-word code. Pull request #1364 (opened 2026-12-07; closed 2026-12-10 in favour of #1396): an earlier improvement of this cell to 12544 words; it first observed publicly that the hosted 12504-word code is not maximal (the word 001F003F can be added), and it reached 12544 by ruin and recreate (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The search here follows that method in its own implementation. Pull request #1384 (opened 2026-12-08; closed 2026-12-10 in favour of #1396): 12723 words.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence), and William Echols, arXiv:2608.13906: the seeded bit-swap tabu search used in the stages of #1316 and #1460 that built the 12504-word and 12508-word codes (not used in this package's stages).
- B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195: the upper bound 42017 (label Mo).
- Benjamin Meadows (programs, search, checking and packaging).
