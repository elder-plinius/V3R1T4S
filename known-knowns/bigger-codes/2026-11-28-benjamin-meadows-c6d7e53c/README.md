# constant-weight-codes: A(26,6,11) >= 12335

## What

The file object/A-26-6-11-12335words.txt (sha256 c6d7e53c...) is a list of 12335 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12335 by complement), which exceeds the lower bound 12225 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.

In numbers: 12335 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's lower bound 12225 (upper bound 42017: label Mo: B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195), a margin of 110 words. This package contains one object only: object/A-26-6-11-12335words.txt (one word per line as 26 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 110 chained runs of a seeded bit-swap tabu search, started from the 8733-word code Brouwer hosts for A(25,6,11) (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H), credited in the table to Jiang Chang, lengthened by appending a 0 to every word. The first run starts from the 8733 start words plus 3493 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 6, minimizing the sum over such pairs of 6 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 8655 of its 12335 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 110 runs (1286 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 76069945 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 27 Nov 2026 22:15:29 GMT) | A(26,6,11) = A(26,6,15) | 12225 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-11-28T17:43:24Z |

The table credits the lower bound 12225 to Jiang Chang (arXiv:2611.00173 and emails of 2026-11-05 and 2026-11-10). Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(25,6,11) (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Jiang Chang: the 8733-word code for A(25,6,11) that the search started from (arXiv:2611.00173 and emails to A. E. Brouwer of 2026-11-05 and 2026-11-10, as credited in the table).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
