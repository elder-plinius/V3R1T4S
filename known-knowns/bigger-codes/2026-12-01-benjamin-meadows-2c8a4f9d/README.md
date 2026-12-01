# constant-weight-codes: A(26,8,11) >= 2049

## What

The file object/A-26-8-11-2049words.txt (sha256 2c8a4f9d...) is a list of 2049 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 8 (so also A(26,8,15) at least 2049 by complement), which exceeds the lower bound 2044 and does not exceed the upper bound 5208 of the A(26,8,11) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 2049 binary words of length 26 and weight 11 with minimum Hamming distance 8, against the table's lower bound 2044 (upper bound 5208: label KT: Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467), a margin of 5 words. This package contains one object only: object/A-26-8-11-2049words.txt (one word per line as 26 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 5 chained runs of a seeded bit-swap tabu search, started from the 1722-word code Brouwer hosts for A(25,8,11) (https://aeb.win.tue.nl/codes/cwc/d8/a25.8.11.1722H), credited in the table to William Echols, lengthened by appending a 0 to every word. The first run starts from the 1722 start words plus 323 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 8, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 1672 of its 2049 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 5 runs (1018 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 2098176 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(26,8,11) = A(26,8,15) | 2044 | 5208 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 2044 carries label Ol: Antoine Olivier, emails 2026-10-10/19/22, with 2+10+3 new codes. Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 2042 for this cell; Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 5208.
- Only A(26,8,11) (and its complement cell A(26,8,15)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(25,8,11) (https://aeb.win.tue.nl/codes/cwc/d8/a25.8.11.1722H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- William Echols: the 1722-word code for A(25,8,11) that the search started from (arXiv:2608.13906 (https://arxiv.org/abs/2608.13906)).
- Antoine Olivier: the table's lower bound 2044 for A(26,8,11), compared against (emails to A. E. Brouwer of 2026-10-10/19/22, as credited in the table).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
