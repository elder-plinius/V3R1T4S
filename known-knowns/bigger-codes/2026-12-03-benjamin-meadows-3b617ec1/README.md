# constant-weight-codes: A(28,8,10) >= 2175

## What

The file object/A-28-8-10-2175words.txt (sha256 3b617ec1...) is a list of 2175 distinct binary words of length 28, each of weight 10, with minimum Hamming distance 8 (so also A(28,8,18) at least 2175 by complement), which exceeds the lower bound 2167 and does not exceed the upper bound 7016 of the A(28,8,10) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z. At the reading of 2026-12-09T20:46:54Z the table's lower bound for the cell is 2168 (label Fra: Thibaud Francony), which 2175 exceeds by 7.

In numbers: 2175 binary words of length 28 and weight 10 with minimum Hamming distance 8, against the table's lower bound 2167 (label Sma) at the 2026-12-03 reading (upper bound 7016: label S: Alexander Schrijver, IEEE Trans. Inform. Theory 51 (2005) 2859-2866), a margin of 8 words then; against the current lower bound 2168 (label Fra) at the 2026-12-09 reading, a margin of 7 words. This package contains one object only: object/A-28-8-10-2175words.txt (one word per line as 28 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 8 chained runs of a seeded bit-swap tabu search, started from the 2167-word code Brouwer hosts for A(28,8,10) (https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H), credited in the table to Basma Smart. The first run starts from the 2167 start words plus 1 word of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 8, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 1946 of its 2175 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 8 runs (2226 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 2364225 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(28,8,10) = A(28,8,18) | 2167 | 7016 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-03T22:54:37Z |
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(28,8,10) = A(28,8,18) | 2168 | 7016 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-09T20:46:54Z |

At the 2026-12-03 reading the table's lower bound 2167 carried label Sma: Basma Smart, email 2026-11-24. At the 2026-12-09 reading the lower bound is 2168 with label Fra: Thibaud Francony, email 2026-12-07, so the margin of this code over the table is 7 words on that date. Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 2103 for this cell, and Rosin (arXiv:2603.00174, Table 1) lists 2028. Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 7016.
- Only A(28,8,10) (and its complement cell A(28,8,18)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Basma Smart: the 2167-word code for A(28,8,10) that the search started from (email to A. E. Brouwer of 2026-11-24, as credited in the table with label Sma).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
