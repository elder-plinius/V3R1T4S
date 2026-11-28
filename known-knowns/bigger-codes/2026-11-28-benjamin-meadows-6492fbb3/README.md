# constant-weight-codes: A(27,10,13) >= 427

## What

The file object/A-27-10-13-427words.txt (sha256 6492fbb3...) is a list of 427 distinct binary words of length 27, each of weight 13, with minimum Hamming distance 10 (so also A(27,10,14) at least 427 by complement), which exceeds the lower bound 425 and does not exceed the upper bound 1406 of the A(27,10,13) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.

In numbers: 427 binary words of length 27 and weight 13 with minimum Hamming distance 10, against the table's lower bound 425 (upper bound 1406: label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467), a margin of 2 words. This package contains one object only: object/A-27-10-13-427words.txt (one word per line as 27 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 2 chained runs of a seeded bit-swap tabu search, started from the 817-word code Brouwer hosts for A(28,10,14) (https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H), credited in the table to Antoine Olivier, shortened at position 6 (counting from 0, left to right): the words with a 1 there, with that position deleted. The first run starts from the 412 start words plus 14 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 10, minimizing the sum over such pairs of 10 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 357 of its 427 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 2 runs (278 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 90951 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 8, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 27 Nov 2026 22:15:29 GMT) | A(27,10,13) = A(27,10,14) | 425 | 1406 | https://aeb.win.tue.nl/codes/Andw.html | 2026-11-28T17:43:24Z |

The table credits the lower bound 425 to William Echols, arXiv:2608.13906 (with 126 new codes). Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 425 for this cell; Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 1406.
- Only A(27,10,13) (and its complement cell A(27,10,14)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(28,10,14) (https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Antoine Olivier: the 817-word code for A(28,10,14) that the search started from (emails to A. E. Brouwer of 2026-10-10/19/22, as credited in the table).
- William Echols: the table's lower bound 425 for A(27,10,13), compared against (arXiv:2608.13906 (https://arxiv.org/abs/2608.13906)).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
