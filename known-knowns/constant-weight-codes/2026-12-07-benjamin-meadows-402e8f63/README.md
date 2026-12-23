# constant-weight-codes: A(76,14,8) >= 90

## What

The file object/A-76-14-8-90words.txt (sha256 402e8f63...) is a list of 90 distinct binary words of length 76, each of weight 8, with minimum Hamming distance 14 (so also A(76,14,68) at least 90 by complement). The A(76,14,8) cell of the table as recorded in RECORD.md from the fetch at 2026-12-07T20:43:34Z shows no lower bound of its own and the upper bound 95; the largest size the table gives for this cell is 89, from the 89-word A(72,14,8) code extended by four zero coordinates. 90 exceeds 89 and does not exceed 95.

In numbers: 90 binary words of length 76 and weight 8 with minimum Hamming distance 14, against 89 (the table's 89-word A(72,14,8) code padded with four zero coordinates; the n = 76 cell itself lists only the upper bound 95), a margin of 1 word. This package contains one object only: object/A-76-14-8-90words.txt (one word per line as 76 characters 0/1, after a one-line description starting with `#`).

The construction, in words: a seeded bit-swap tabu search started from an 89-word code built from the lines of the affine plane AG(2,9). The start code follows the table page's construction for A(72,14,8) >= 89 (delete the points of one line, remove a point from lines that keep 9 points) with five instead of nine points of the line deleted, so that 76 points remain as coordinates; how-we-built-it/ag29_start.py builds it (no file is hosted for the table's code). The search adds one word and then moves single 1s inside words that are too close to another word, with a tabu list, until no pair is at distance below 14; it took 2,047,637 steps. These moves change words, so the final code shares none of its 90 words with the start code. The search is deterministic given its random seed: how-we-built-it/rebuild.sh builds the start code, replays the search and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; under a second on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 4005 pairs, and compares the size with 89 and 95; then it runs three planted-bug copies (a pair moved below distance 14, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object: `sh how-we-built-it/rebuild.sh` (a C compiler and Python 3; one core; the replay in how-we-built-it/logs/rebuild-run.log took 103.8 CPU seconds, compiling and building the start code included). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 13:02:33 GMT) | A(76,14,8) = A(76,14,68) | none listed; 89 from A(72,14,8) >= 89 padded with zero coordinates | 95 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-07T20:43:34Z |

The cells A(73,14,8) to A(76,14,8) list upper bounds only. A(72,14,8) is listed as 89-90, with the note "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cells: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than 89. The upper bound is 95.
- Only A(76,14,8) (and its complement cell A(76,14,68)). The cells A(73,14,8) to A(75,14,8), which also show no lower bound, are not claimed.
- Not a new construction method: the start code is a variant of the AG(2,9) construction on the table page, and the search is a bit-swap tabu search of the kind credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the AG(2,9) construction for A(72,14,8) >= 89 that the start code follows).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC: bit-swap tabu search for constant-weight codes, the kind of search the program runs (the program here is a separate implementation).
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code).
- Benjamin Meadows (search, checking and packaging).
