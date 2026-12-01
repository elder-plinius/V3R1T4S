# constant-weight-codes: A(31,14,14) >= 75

## What

The file object/A-31-14-14-75words.txt (sha256 b2febc74...) is a list of 75 distinct binary words of length 31, each of weight 14, with minimum Hamming distance 14 (so also A(31,14,17) at least 75 by complement), which exceeds the lower bound 66 and does not exceed the upper bound 167 of the A(31,14,14) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 75 binary words of length 31 and weight 14 with minimum Hamming distance 14, against the table's lower bound 66 (upper bound 167: label L, which the table's legend for upper bounds gives as the Delsarte linear programming bound), a margin of 9 words. This package contains one object only: object/A-31-14-14-75words.txt (one word per line as 31 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 9 chained runs of a seeded bit-swap tabu search, started from the 46-word code Brouwer hosts for A(30,14,13) (https://aeb.win.tue.nl/codes/cwc/d14/a30.14.13.46), credited in the table to William Echols, lengthened by appending a 1 to every word. The first run starts from the 46 start words plus 21 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 14, minimizing the sum over such pairs of 14 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 8 of its 75 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 9 runs (332 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 2775 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 12, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(31,14,14) = A(31,14,17) | 66 | 167 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 66 carries label c: a circulant code, or a code with a cyclic group; no author named. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 167.
- Only A(31,14,14) (and its complement cell A(31,14,17)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(30,14,13) (https://aeb.win.tue.nl/codes/cwc/d14/a30.14.13.46), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- William Echols: the 46-word code for A(30,14,13) that the search started from (arXiv:2608.13906 (https://arxiv.org/abs/2608.13906)).
- The table's lower bound 66 for A(31,14,14), label c (a circulant code, or a code with a cyclic group; no author named), hosted at https://aeb.win.tue.nl/codes/cwc/d14/i31.14, compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
