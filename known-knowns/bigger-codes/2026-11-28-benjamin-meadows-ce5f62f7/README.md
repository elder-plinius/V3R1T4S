# constant-weight-codes: A(29,12,13) >= 154

## What

The file object/A-29-12-13-154words.txt (sha256 ce5f62f7...) is a list of 154 distinct binary words of length 29, each of weight 13, with minimum Hamming distance 12 (so also A(29,12,16) at least 154 by complement), which exceeds the lower bound 153 and does not exceed the upper bound 441 of the A(29,12,13) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.

In numbers: 154 binary words of length 29 and weight 13 with minimum Hamming distance 12, against the table's lower bound 153 (upper bound 441: no label; the table says that for n > 28 unmarked upper bounds are from the Johnson bound), a margin of 1 word. This package contains one object only: object/A-29-12-13-154words.txt (one word per line as 29 characters 0/1, after a one-line description starting with `#`).

The construction, in words: one run of a seeded bit-swap tabu search, started from the 153-word code Brouwer hosts for A(29,12,13) (https://aeb.win.tue.nl/codes/cwc/d12/a29.12.13.153), credited in the table to William Echols. The run starts from the 153 seed words plus 1 word of least distance shortfall against them, and then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 12, minimizing the sum over such pairs of 12 minus their distance, with a tabu list, until no such pair is left. These moves change words, so the final code shares 130 of its 154 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the run (1578 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 11781 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 10, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 27 Nov 2026 22:15:29 GMT) | A(29,12,13) = A(29,12,16) | 153 | 441 | https://aeb.win.tue.nl/codes/Andw.html | 2026-11-28T17:43:24Z |

The table credits the lower bound 153 to William Echols, arXiv:2608.13906 (with 126 new codes). Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 153 for this cell; Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 441.
- Only A(29,12,13) (and its complement cell A(29,12,16)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d12/a29.12.13.153), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- William Echols: the 153-word code for A(29,12,13) that the search started from (arXiv:2608.13906 (https://arxiv.org/abs/2608.13906)).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
