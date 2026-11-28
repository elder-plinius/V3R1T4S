# constant-weight-codes: A(29,4,5) >= 4539

## What

The file object/A-29-4-5-4539words.txt (sha256 361549aa...) is a list of 4539 distinct binary words of length 29, each of weight 5, with minimum Hamming distance 4 (so also A(29,4,24) at least 4539 by complement), which exceeds the lower bound 4491 and does not exceed the upper bound 4750 of the A(29,4,5) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.

In numbers: 4539 binary words of length 29 and weight 5 with minimum Hamming distance 4, against the table's lower bound 4491 (upper bound 4750: the table gives lower bounds only for d = 4 ("For now, lower bounds only. Optimum values are indicated by a dot"; this cell has no dot); the number used here is the Johnson bound), a margin of 48 words. This package contains one object only: object/A-29-4-5-4539words.txt (one word per line as 29 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 48 chained runs of a seeded bit-swap tabu search, started from the 3822-word code Brouwer hosts for A(28,4,5) (https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H), credited in the table to Arhan Canli, lengthened by appending a 0 to every word. The first run starts from the 3822 start words plus 670 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 4, minimizing the sum over such pairs of 4 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 3651 of its 4539 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 48 runs (27 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 10298991 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 27 Nov 2026 22:15:29 GMT) | A(29,4,5) = A(29,4,24) | 4491 | 4750 | https://aeb.win.tue.nl/codes/Andw.html | 2026-11-28T17:43:24Z |

The table credits the lower bound 4491 to Peter Adel, email 2026-11-09 with 13 new codes. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 4750.
- Only A(29,4,5) (and its complement cell A(29,4,24)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(28,4,5) (https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Arhan Canli: the 3822-word code for A(28,4,5) that the search started from (emails to A. E. Brouwer of 2026-11-03/04, as credited in the table).
- Peter Adel: the table's lower bound 4491 for A(29,4,5), compared against (email to A. E. Brouwer of 2026-11-09, as credited in the table; the same 13 codes are in Peter Rafat Adel Iskandar, arXiv:2611.24958, https://arxiv.org/abs/2611.24958).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
