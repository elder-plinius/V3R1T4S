# constant-weight-codes: A(26,6,11) >= 13920

## What

The file object/A-26-6-11-13920words.txt (sha256 1db9969f...) is a list of 13920 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 13920 by complement), which exceeds the lower bound 13887 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-23T02:03:21Z. It also exceeds every claim on this cell in this repository (the largest being 12750 words) and every public code for it that was found (the-record-we-beat/RECORD.md).

In numbers: 13920 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's lower bound 13887 (label Smi: Warren Smith, listed with his emails of 2026-11-02, 2026-11-17 and 2026-12-21), a margin of 33 words; the upper bound is 42017 (label Mo). This package contains one object: object/A-26-6-11-13920words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line `#` header written by the program). It contains no copy of any other code: the start code is downloaded by the rebuild from the table's site (see below).

The construction, in words: two stages, all deterministic given their random seeds, starting from the 13887-word code of Warren Smith that the table hosts for this cell (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H). Each stage is a run of our own implementation of a ruin-and-recreate search with a maximum-independent-set re-solve (how-we-built-it/rr.cpp, the same program, byte for byte, as in pull requests #1460 and #1517 of this repository): each round removes 3% to 12% of the code (sometimes fewer, see how-we-built-it/COMMANDS.md), chosen as the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern (`--ruin pattern`), lists every weight-11 word compatible with the rest of the code and close to a removed word, re-solves that region by an iterated local search for a maximum independent set, and keeps the result when it is not smaller. Stage 1 (random seed 106) took the 13887-word code to 13918 words in round 991. Stage 2 (random seed 201) continued from that code and reached 13919 words in round 200 and 13920 words in round 227. The object shares 13597 of its 13920 words with Smith's 13887-word code (each hexadecimal number of the hosted file written as its 26-digit binary expansion; 323 words are new and 290 of Smith's words were removed). No symmetry group is claimed.

This search is not related to the earlier claims of the same contributor on this cell, pull request #1460 (12741 words, merged 2026-12-16) and pull request #1517 (12750 words, closed without merging on 2026-12-22 after the table listed Smith's 13887): those codes descend from a different start code (the 12504-word code a26.6.11.12504H), and the object shares only 23 words with the code of #1460 and 22 with the code of #1517.

What the rebuild replays: how-we-built-it/rebuild.sh replays both stages in a row from the hosted code. The hosted code is not copied into this package: it is a third party's code, hosted on A. E. Brouwer's site with no licence statement, so rebuild.sh downloads it from https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H (or takes a local copy as its argument), checks its sha256, writes it as 0/1 rows with how-we-built-it/hex_to_rows.py and checks the sha256 of that file, runs the ruin-and-recreate program with random seeds 106 and 201 for 991 and 227 rounds, the second run reading the first run's output file, checks the sha256 of each stage's output file and reproduces the object byte for byte. The log of one full run is how-we-built-it/logs/rebuild-run.log. Nothing in the search is left unreplayed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 15.13 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 96876240 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the hosted 13887-word code: `sh how-we-built-it/rebuild.sh` (a C++17 compiler, curl and Python 3; one core; the run in how-we-built-it/logs/rebuild-run.log took 4014.2 CPU seconds, compiling included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 21 Dec 2026 20:43:07 GMT) | A(26,6,11) = A(26,6,15) | 13887 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-23T02:03:21Z |
| claim, pull request #1517 (Benjamin Meadows, opened 2026-12-19; closed without merging on 2026-12-22) | A(26,6,11) | 12750 | | https://github.com/elder-plinius/V3R1T4S/pull/1517 | 2026-12-23T02:03:24Z |
| claim, pull request #1460 (Benjamin Meadows, opened 2026-12-14; merged 2026-12-16) | A(26,6,11) | 12741 | | https://github.com/elder-plinius/V3R1T4S/pull/1460 | 2026-12-23T02:03:24Z |
| claim, pull request #1396 (masoud-al, opened 2026-12-09; open (draft: true, not merged) as of 2026-12-23T02:03:24Z) | A(26,6,11) | 12724 | | https://github.com/elder-plinius/V3R1T4S/pull/1396 | 2026-12-23T02:03:24Z |

The table's lower bound 13887 carries label Smi ("Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."); its hosted code https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H has 13887 words, of which the object holds 13597. TROPHY_CASE.md of this repository lists A(26,6,11) >= 12222 (row 12). Other claims on this cell in the repository, all smaller and all closed: #1276 (12335 words), #1316 (12504), #1425 (12726, merged), #1445 (12728) and #1448 (12729) by Benjamin Meadows, #1364 (12544), #1384 (12723) and #1439 (12727) by Denys Piven. The repository https://github.com/DenysPiven/constant-weight-codes holds codes for this cell of up to 12750 words and nothing larger. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound and the claims above. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new construction from scratch: the code descends from Warren Smith's 13887-word code, the table's code for this cell; 13597 of the object's 13920 words are words of that code.
- Not a new method: ruin and recreate with a maximum-independent-set re-solve is the method of the claim #1364 of this repository (and the ruin-and-recreate principle is older); the program here is our own implementation, the same as in #1460 and #1517.
- Maximality of the code (whether a further word can be added) was not checked.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Warren Smith (label Smi in the table, "emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes"): the 13887-word code the table lists for A(26,6,11) (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H), the start of the search and the only code from outside the search in the ancestry of this code; the object shares 13597 of its words with it. The hosted file carries no licence statement, so it is not copied into this package; the rebuild downloads it.
- Denys Piven, pull request #1364 of this repository (opened 2026-12-07): ruin and recreate for this cell (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The program here follows that method in its own implementation.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171: the ruin-and-recreate principle.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves and perturbation of the independent-set search (the program here is a separate implementation).
- B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195: the upper bound 42017 (label Mo).
- Benjamin Meadows (program, search, checking and packaging).
