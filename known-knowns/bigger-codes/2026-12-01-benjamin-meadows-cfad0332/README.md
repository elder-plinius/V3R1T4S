# constant-weight-codes: A(27,8,8) >= 780

## What

The file object/A-27-8-8-780words.txt (sha256 cfad0332...) is a list of 780 distinct binary words of length 27, each of weight 8, with minimum Hamming distance 8 (so also A(27,8,19) at least 780 by complement), which exceeds the lower bound 778 and does not exceed the upper bound 1252 of the A(27,8,8) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 780 binary words of length 27 and weight 8 with minimum Hamming distance 8, against the table's lower bound 778 (upper bound 1252: no label; for n <= 28 the table takes unmarked upper bounds from Agrell, Vardy and Zeger, IEEE Trans. Inform. Theory 46 (2000) 2373-2395), a margin of 2 words. This package contains one object only: object/A-27-8-8-780words.txt (one word per line as 27 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 2 chained runs of a seeded bit-swap tabu search, started from the 778-word code Brouwer hosts for A(27,8,8) (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.8.778H), credited in the table to Benjamin Meadows. The first run starts from the 778 start words plus 1 word of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 8, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 714 of its 780 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 2 runs (809 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 303810 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(27,8,8) = A(27,8,19) | 778 | 1252 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 778 carries label Mea: Benjamin Meadows, emails 2026-11-26,27,28 (an earlier code by the same contributor). Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 775 for this cell; Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 1252.
- Only A(27,8,8) (and its complement cell A(27,8,19)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a27.8.8.778H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Benjamin Meadows: the 778-word code for A(27,8,8) that the search started from (emails to A. E. Brouwer of 2026-11-26, 27 and 28, as credited in the table).
- The table's lower bound 778 for A(27,8,8) is an earlier code by the same contributor (label Mea); it is the start code here.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
