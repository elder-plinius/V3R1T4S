# constant-weight-codes: A(27,8,12) >= 3393

## What

The file object/A-27-8-12-3393words.txt (sha256 a2c0e789...) is a list of 3393 distinct binary words of length 27, each of weight 12, with minimum Hamming distance 8 (so also A(27,8,15) at least 3393 by complement), which exceeds the lower bound 3387 and does not exceed the upper bound 10460 of the A(27,8,12) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.

In numbers: 3393 binary words of length 27 and weight 12 with minimum Hamming distance 8, against the table's lower bound 3387 (upper bound 10460: label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467), a margin of 6 words. This package contains one object only: object/A-27-8-12-3393words.txt (one word per line as 27 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 6 chained runs of a seeded bit-swap tabu search, started from the 3387-word code Brouwer hosts for A(27,8,12) (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), credited in the table to Benjamin Meadows. The first run starts from the 3387 start words plus 1 word of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 8, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 3143 of its 3393 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 6 runs (1544 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 5754528 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 27 Nov 2026 22:15:29 GMT) | A(27,8,12) = A(27,8,15) | 3387 | 10460 | https://aeb.win.tue.nl/codes/Andw.html | 2026-11-28T17:43:24Z |

The table credits the lower bound 3387 to Benjamin Meadows, emails 2026-11-26,27 (an earlier code by the same contributor). Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 3337 for this cell; Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 10460.
- Only A(27,8,12) (and its complement cell A(27,8,15)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Benjamin Meadows: the 3387-word code for A(27,8,12) that the search started from (emails to A. E. Brouwer of 2026-11-26 and 2026-11-27, as credited in the table).
- The table's lower bound 3387 for A(27,8,12) is an earlier code by the same contributor (label Mea); it is the start code here.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
