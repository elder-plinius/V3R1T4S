# constant-weight-codes: A(23,6,11) >= 3647

## What

The file object/A-23-6-11-3647words.txt (sha256 f003e26b...) is a list of 3647 distinct binary words of length 23, each of weight 11, with minimum Hamming distance 6 (so also A(23,6,12) at least 3647 by complement), which exceeds the lower bound 3646 and does not exceed the upper bound 7953 of the A(23,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 3647 binary words of length 23 and weight 11 with minimum Hamming distance 6, against the table's lower bound 3646 (upper bound 7953: no label; for n <= 28 the table takes unmarked upper bounds from Agrell, Vardy and Zeger, IEEE Trans. Inform. Theory 46 (2000) 2373-2395), a margin of 1 word. This package contains one object only: object/A-23-6-11-3647words.txt (one word per line as 23 characters 0/1, after a one-line description starting with `#`).

The construction, in words: one run of a seeded bit-swap tabu search, started from the 3646-word code Brouwer hosts for A(23,6,11) (https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3646H), credited in the table to Moshe Milshtein. The run starts from the 3646 seed words plus 1 word of least distance shortfall against them, and then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 6, minimizing the sum over such pairs of 6 minus their distance, with a tabu list, until no such pair is left. These moves change words, so the final code shares 3575 of its 3647 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the run (323 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 6648481 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(23,6,11) = A(23,6,12) | 3646 | 7953 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 3646 carries label Mi: Moshe Milshtein. Echols (arXiv:2608.13906; neither his Table 1 nor the repository the paper points to) lists no value for this cell. Lysenstoen (arXiv:2607.19550) builds codes for neighbouring cells; the table's note says that after polishing one of them became A(23,6,11) >= 3588. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 7953.
- Only A(23,6,11) (and its complement cell A(23,6,12)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3646H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Moshe Milshtein: the 3646-word code for A(23,6,11) that the search started from (credited in the table with label Mi, whose reference lists a 2023 paper in Cryptography and Communications and emails to A. E. Brouwer from 2026-10-23 on).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
