# constant-weight-codes: A(24,10,10) >= 76

## What

The file object/A-24-10-10-76words.txt (sha256 9cdd0ee3...) is a list of 76 distinct binary words of length 24, each of weight 10, with minimum Hamming distance 10 (so also A(24,10,14) at least 76 by complement), which exceeds the lower bound 72 and does not exceed the upper bound 170 of the A(24,10,10) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 76 binary words of length 24 and weight 10 with minimum Hamming distance 10, against the table's lower bound 72 (upper bound 170: label KKT: Byung Gyun Kang, Hyun Kwang Kim and Phan Thanh Toan, arXiv:1108.5104), a margin of 4 words. This package contains one object only: object/A-24-10-10-76words.txt (one word per line as 24 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 4 chained runs of a seeded bit-swap tabu search, started from the 56-word code Brouwer hosts for A(23,10,10) (https://aeb.win.tue.nl/codes/cwc/d10/a23.10.10.56H), credited in the table to Kerem Dilker, lengthened by appending a 0 to every word. The first run starts from the 56 start words plus 17 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 10, minimizing the sum over such pairs of 10 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 40 of its 76 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 4 runs (82 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 2850 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 8, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(24,10,10) = A(24,10,14) | 72 | 170 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 72 carries label c: a circulant code, or a code with a cyclic group; no author named. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 170.
- Only A(24,10,10) (and its complement cell A(24,10,14)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(23,10,10) (https://aeb.win.tue.nl/codes/cwc/d10/a23.10.10.56H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Kerem Dilker: the 56-word code for A(23,10,10) that the search started from (email to A. E. Brouwer of 2026-11-26, as credited in the table).
- The table's lower bound 72 for A(24,10,10), label c (a circulant code, or a code with a cyclic group; no author named), hosted at https://aeb.win.tue.nl/codes/cwc/d10/i24.10, compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
