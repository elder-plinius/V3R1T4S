# constant-weight-codes: A(25,6,11) >= 8847

## What

The file object/A-25-6-11-8847words.txt (sha256 d30b5724...) is a list of 8847 distinct binary words of length 25, each of weight 11, with minimum Hamming distance 6 (so also A(25,6,14) at least 8847 by complement), which exceeds the lower bound 8817 and does not exceed the upper bound 24630 of the A(25,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-23T04:47:50Z. It also exceeds every claim on this cell in this repository (the largest being 8761 words) and every public code for it that was found (the-record-we-beat/RECORD.md).

In numbers: 8847 binary words of length 25 and weight 11 with minimum Hamming distance 6, against the table's lower bound 8817 (label Smi: Warren Smith, listed with his emails of 2026-11-02, 2026-11-17 and 2026-12-21), a margin of 30 words; the upper bound is 24630. This package contains one object: object/A-25-6-11-8847words.txt (one word per line as 25 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It contains no copy of any other code: the start code is downloaded by the rebuild from the table's site (see below).

The construction, in words: two stages, both deterministic given their random seeds, starting from the 8817-word code of Warren Smith that the table hosts for this cell (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H).

- Coordinates and group. The 25 coordinates are read as five blocks of five points, point (g, j) = coordinate 5g + j (g = block 0..4, j = place 0..4, both mod 5). Four permutations of the coordinates act on them: T: (g, j) -> (g, j + 1), L: (g, j) -> (g, j + g), Q: (g, j) -> (g, j + g^2) and B: (g, j) -> (g + 1, j). They generate a group G = <T, L, Q, B> of order 625. This structure was read from Smith's code: of its 8817 words, 8085 lie in full orbits of T, 8030 in full orbits of L, 6740 of Q and 5165 of B (the counts of words whose whole orbit under the map lies in the code), and among the 3125 per-block shifts (g, j) -> (g, j + s_g) the 124 non-trivial ones with s_g a polynomial of degree at most 2 in g keep 7623 to 8461 of its words while every other one keeps at most 242 (how-we-built-it/structure.py; output in how-we-built-it/logs/structure-of-start-code.txt).
- Stage 1 (orbit search, how-we-built-it/orb2.cpp, our own program): the weight-11 words fall into 7176 orbits under G, of which 7122 have the full size 625 and 4830 of those are self-compatible (any two words of the orbit at distance at least 6). These 4830 orbits are the vertices of a graph, two joined when some pair of their words is closer than 6, and a code invariant under G is an independent set of this graph. An iterated local search for a maximum independent set, started from the 3 full orbits that Smith's code contains (1875 of its words), found 13 orbits: an 8125-word code invariant under G. None of its words is a word of Smith's code.
- Stage 2 (ruin and recreate, how-we-built-it/rr.cpp, our own program, the same file byte for byte as in pull requests #1460, #1517 and #1544 of this repository): first a fill step lists all 28400 weight-11 words at distance at least 6 from every word of the 8125-word code and adds 681 of them, an independent set found by the program's search (8806 words in all); then each round removes about 0.5% to 3% of the code, chosen at random as either the words whose values on 1 to 8 random coordinates equal a random 0/1 pattern or the words sharing the most ones with a random code word (a pattern region can be smaller when no draw fits that range; how-we-built-it/COMMANDS.md), lists every weight-11 word compatible with the rest of the code and close to a removed word, re-solves that region by an iterated local search for a maximum independent set (an exact search when the region has at most 64 candidate words), and keeps the result when it is not smaller. With random seed 5101 the code reached 8847 words in round 1310. The result is not invariant under G.

Lineage: the only code from outside the search in the ancestry of the object is Smith's 8817-word code. From it the search took the block structure and the maps above (by the counts quoted), and the 3 full G-orbits it contains as the start of stage 1; stage 1's result does not contain them. The object shares 4 of its 8847 words with Smith's code (each hexadecimal number of the hosted file written as its 25-digit binary expansion; 0 with the coordinates reversed).

What the rebuild replays: how-we-built-it/rebuild.sh replays both stages in a row from the hosted code. The hosted code is not copied into this package: it is a third party's code, hosted on A. E. Brouwer's site with no licence statement, so rebuild.sh downloads it from https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H (or takes a local copy as its argument), checks its sha256, writes it as 0/1 rows with how-we-built-it/hex_to_rows.py and checks the sha256 of that file, runs the orbit program (random seed 1001, 3 threads; its thread 0 output is stage 1's code) and the ruin-and-recreate program (random seed 5101 for 1310 rounds) on it, checks the sha256 of each stage's output file and reproduces the object byte for byte. The log of one full run is how-we-built-it/logs/rebuild-run.log. Nothing in the search is left unreplayed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 6.32 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 39130281 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the hosted 8817-word code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler with threads, curl and Python 3; 3 threads for stage 1, one core for stage 2; the run in how-we-built-it/logs/rebuild-run.log took 1385.8 CPU seconds, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 21 Dec 2026 20:43:07 GMT) | A(25,6,11) = A(25,6,14) | 8817 | 24630 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-23T04:47:50Z |
| claim, pull request #1371 (Denys Piven, opened 2026-12-08; open (draft: true, not merged)) | A(25,6,11) | 8761 | | https://github.com/elder-plinius/V3R1T4S/pull/1371 | 2026-12-23T04:47:53Z |
| claim, pull request #567 (DrZuzzjen, opened 2026-10-19; open (draft: true, not merged)) | A(25,6,11) | 8734 | | https://github.com/elder-plinius/V3R1T4S/pull/567 | 2026-12-23T04:47:53Z |
| claim, pull request #437 (calgulbenkian, opened 2026-10-18; closed without merging on 2026-11-03) | A(25,6,11) | 8720 | | https://github.com/elder-plinius/V3R1T4S/pull/437 | 2026-12-23T04:47:53Z |

The table's lower bound 8817 carries label Smi ("Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."); its hosted code https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H has 8817 words, of which the object holds 4. TROPHY_CASE.md of this repository lists A(25,6,11) >= 8718 (row 8). The repository https://github.com/DenysPiven/constant-weight-codes holds codes for this cell of 8734 and 8761 words and nothing larger. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claims above. The upper bound is 24630.
- Only A(25,6,11) (and its complement cell A(25,6,14)).
- The object is not invariant under the group G; only stage 1's 8125-word code is.
- Not a new method: ruin and recreate with a maximum-independent-set re-solve is the method of the claim #1364 of this repository (and the ruin-and-recreate principle is older), and codes invariant under a group of coordinate permutations found by a search over orbits are a long-standing construction; the programs here are our own implementations.
- Maximality of the object (whether a further word can be added) was not checked.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Warren Smith (label Smi in the table, "emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes"): the 8817-word code the table lists for A(25,6,11) (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H), the only code from outside the search in the ancestry of this code. The block structure and the generators T, L, Q and B of the group used in stage 1 were read from his code, and its 3 full orbits under that group are the start of stage 1; the object shares 4 of its words with his code. The hosted file carries no licence statement, so it is not copied into this package; the rebuild downloads it.
- Denys Piven, pull request #1364 of this repository (opened 2026-12-07): ruin and recreate for constant-weight codes (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The program here follows that method in its own implementation.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set searches in both programs (the code here is a separate implementation).
- Benjamin Meadows (programs, search, checking and packaging).
