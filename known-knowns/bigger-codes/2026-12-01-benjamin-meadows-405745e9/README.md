# constant-weight-codes: A(21,6,7) >= 571

## What

The file object/A-21-6-7-571words.txt (sha256 405745e9...) is a list of 571 distinct binary words of length 21, each of weight 7, with minimum Hamming distance 6 (so also A(21,6,14) at least 571 by complement), which exceeds the lower bound 570 and does not exceed the upper bound 828 of the A(21,6,7) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 571 binary words of length 21 and weight 7 with minimum Hamming distance 6, against the table's lower bound 570 (upper bound 828: no label; for n <= 28 the table takes unmarked upper bounds from Agrell, Vardy and Zeger, IEEE Trans. Inform. Theory 46 (2000) 2373-2395), a margin of 1 word. This package contains one object only: object/A-21-6-7-571words.txt (one word per line as 21 characters 0/1, after a one-line description starting with `#`).

The construction, in words: one run of a seeded bit-swap tabu search, started from the 759-word code Brouwer hosts for A(22,6,7) (https://aeb.win.tue.nl/codes/cwc/d6/a22.6.7.759), given in the table, with label G (from the Golay code), shortened at position 2 (counting from 0, left to right): the words with a 0 there, with that position deleted. The run starts from the 570 seed words plus 1 word of least distance shortfall against them, and then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 6, minimizing the sum over such pairs of 6 minus their distance, with a tabu list, until no such pair is left. These moves change words, so the final code shares 395 of its 571 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the run (900 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 162735 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(21,6,7) = A(21,6,14) | 570 | 828 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 570 carries label sb: a shortened code, from a code of length n+1 and weight w, using explicit inspection; no author named. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 828.
- Only A(21,6,7) (and its complement cell A(21,6,14)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(22,6,7) (https://aeb.win.tue.nl/codes/cwc/d6/a22.6.7.759), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- The 759-word code for A(22,6,7) that the search started from (https://aeb.win.tue.nl/codes/cwc/d6/a22.6.7.759, given in the table, with label G (from the Golay code)).
- The table's lower bound 570 for A(21,6,7), label sb (a shortened code, from a code of length n+1 and weight w, using explicit inspection; no author named), hosted at https://aeb.win.tue.nl/codes/cwc/d6/i21.7, compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
