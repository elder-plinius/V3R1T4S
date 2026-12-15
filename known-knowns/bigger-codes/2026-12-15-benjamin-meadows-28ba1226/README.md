# constant-weight-codes: A(25,4,6) >= 7956

## What

The file object/A-25-4-6-7956words.txt (sha256 28ba1226...) is a list of 7956 distinct binary words of length 25, each of weight 6, with minimum Hamming distance 4 (so also A(25,4,19) at least 7956 by complement), which exceeds the lower bound 7954 of the A(25,4,6) cell as recorded in RECORD.md from the table fetched at 2026-12-15T01:24:07Z and does not exceed the Johnson bound 8379 (the d = 4 section of the table prints no upper bound for this cell). It also exceeds every claim on this cell in this repository: 7954 words in pull request #1394 (open; the same 7954 words as the table's code), 7951 words in pull request #1375 (closed) and 7891 words in pull request #1348 (merged; an earlier code of the same contributor, one of the two start codes here).

In numbers: 7956 binary words of length 25 and weight 6 with minimum Hamming distance 4, against the table's lower bound 7954 (label Ali: Masoud Alipour), a margin of 2 words; the Johnson bound is 8379 = floor(25/6 floor(24/5 floor(23/4 floor(22/3 floor(21/2))))). This package contains one object: object/A-25-4-6-7956words.txt (one word per line as 25 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It also contains, as an input of its rebuild, our own 7891-word code how-we-built-it/start-own-7891words.txt, byte for byte the object of pull request #1348 (sha256 644da944...); it is not claimed again here.

The construction, in words: four deterministic steps (how-we-built-it/COMMANDS.md) starting from the 7954-word code the table hosts for this cell (https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H, Masoud Alipour's code) and our 7891-word code. Step 1 runs our chained iterated local search for a maximum independent set in the graph of all weight-6 words (an edge joins two words at distance 2) from our 7891-word code: 12 rounds of 100000 iterations, random seed 52, each round first removing 100 random words; it reached 7949 words in round 2. Step 2 is an exact merge of the table's 7954-word code with that 7949-word code: the largest code inside the union of the two (computed exactly by a maximum matching between the words that are in only one of them) has 7955 words. Step 3 runs the chained search from the table's 7954-word code (10 rounds of 100000 iterations, random seed 33, removing 100 random words each round, accepting no loss), which moves it to a different 7954-word code (7708 words in common with the table's). Step 4 is an exact merge of the 7955-word code of step 2 with the 7954-word code of step 3: 7956 words. The object shares 7504 of its words with the table's 7954-word code, 6737 with our 7891-word code, 6740 with the 7951-word code of pull request #1375 as that file is written (7376 with its coordinate order reversed, the orientation in which pull request #1394's package uses it as its start code), and 6477 with the table's earlier 7800-word code https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (label Ad: Peter Adel), the start code of our 7891-word code. No symmetry group is claimed.

What the rebuild replays: how-we-built-it/rebuild.sh replays all four steps. It downloads and decodes the 7954-word table code (or reads a local copy), checks it and the included 7891-word code by sha256, runs the four commands with their original arguments, checks every intermediate file against the original run's file by sha256, and reproduces the object byte for byte; the log of one run is how-we-built-it/logs/rebuild-run.log.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 4.66 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 31644990 pairs, and compares the size with the table's lower bound and the Johnson bound; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C++17 compiler, Python 3 and curl; one core; the run in how-we-built-it/logs/rebuild-run.log took 20.6 CPU seconds, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sun, 13 Dec 2026 21:22:48 GMT) | A(25,4,6) = A(25,4,19) | 7954 | not printed (Johnson bound 8379) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-15T01:24:07Z |
| claim, pull request #1394 (masoud-al, opened 2026-12-09) | A(25,4,6) | 7954 | | https://github.com/elder-plinius/V3R1T4S/pull/1394 | 2026-12-15T01:35:44Z |
| claim, pull request #1375 (Denys Piven, opened 2026-12-08, closed 2026-12-10) | A(25,4,6) | 7951 | | https://github.com/elder-plinius/V3R1T4S/pull/1375 | 2026-12-15T01:35:44Z |
| claim, pull request #1348 (Benjamin Meadows, opened 2026-12-04, merged 2026-12-05) | A(25,4,6) | 7891 | | https://github.com/elder-plinius/V3R1T4S/pull/1348 | 2026-12-15T01:35:44Z |

The table's lower bound 7954 carries label Ali ("Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."); its hosted code has the same 7954 words as the object of #1394 and is one of the two start codes of the construction. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell above the table's. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claims above. The Johnson bound is 8379.
- Only A(25,4,6) (and its complement cell A(25,4,19)).
- Not a new method: an iterated local search for a maximum independent set (in the manner of Andrade, Resende and Werneck) and exact merges of two codes by bipartite matching; the programs are our own implementations.
- The code is built from Masoud Alipour's 7954-word code and our own 7891-word code: 7504 of its 7956 words are words of the 7954-word code.
- The code was not in Brouwer's table at the fetch above.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Masoud Alipour (masoud-al, pull request #1394, opened 2026-12-09): the 7954-word code https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H (label Ali), the start code of steps 2 and 3; the object shares 7504 of its words with it. Pull request #1394's credits say the code was produced in https://github.com/DenysPiven/constant-weight-codes/pull/4 and started from the 7951-word code of pull request #1375.
- Denys Piven, pull request #1375 (opened 2026-12-08, closed 2026-12-10): the 7951-word code from which the 7954-word code was built; pull request #1394 states that it was built on our 7891-word code. The object shares 6740 of its words with it (7376 with the coordinate order of that file reversed).
- Peter Adel (Peter Rafat Adel Iskandar, arXiv:2611.24958): the 7800-word code https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (label Ad), from which our 7891-word code was built (pull request #1348); the object shares 6477 of its words with it.
- Benjamin Meadows: the 7891-word code of pull request #1348 (opened 2026-12-04, merged 2026-12-05), the start code of step 1; the object shares 6737 of its words with it.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- William Echols, arXiv:2608.13906, and Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (programs, search, checking and packaging).
