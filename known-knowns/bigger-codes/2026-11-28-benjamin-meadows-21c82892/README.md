# constant-weight-codes: A(24,4,5) >= 1926

## What

The file object/A-24-4-5-1926words.txt (sha256 21c82892...) is a list of 1926 distinct binary words of length 24, each of weight 5, with minimum Hamming distance 4 (so also A(24,4,19) at least 1926 by complement), which exceeds the lower bound 1923 and does not exceed the upper bound 2011 of the A(24,4,5) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.

In numbers: 1926 binary words of length 24 and weight 5 with minimum Hamming distance 4, against the table's lower bound 1923 (upper bound 2011: the table gives lower bounds only for d = 4 ("For now, lower bounds only. Optimum values are indicated by a dot"; this cell has no dot); the number used here is the Johnson bound), a margin of 3 words. This package contains one object only: object/A-24-4-5-1926words.txt (one word per line as 24 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 3 chained runs of a seeded bit-swap tabu search, started from the 1923-word code Brouwer hosts for A(24,4,5) (https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1923H), credited in the table to Kerem Dilker. The first run starts from the 1923 start words plus 1 word of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 4, minimizing the sum over such pairs of 4 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 1783 of its 1926 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 3 runs (1736 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 1853775 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 27 Nov 2026 22:15:29 GMT) | A(24,4,5) = A(24,4,19) | 1923 | 2011 | https://aeb.win.tue.nl/codes/Andw.html | 2026-11-28T17:43:24Z |

The table credits the lower bound 1923 to Kerem Dilker, email 2026-11-26 with 31 new bounds. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 2011.
- Only A(24,4,5) (and its complement cell A(24,4,19)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1923H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Kerem Dilker: the 1923-word code for A(24,4,5) that the search started from (email to A. E. Brouwer of 2026-11-26, as credited in the table).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
