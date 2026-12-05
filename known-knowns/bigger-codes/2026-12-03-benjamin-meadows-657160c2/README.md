# constant-weight-codes: A(30,10,10) >= 377

## What

The file object/A-30-10-10-377words.txt (sha256 657160c2...) is a list of 377 distinct binary words of length 30, each of weight 10, with minimum Hamming distance 10 (so also A(30,10,20) at least 377 by complement), which exceeds the lower bound 373 and does not exceed the upper bound 1569 of the A(30,10,10) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.

In numbers: 377 binary words of length 30 and weight 10 with minimum Hamming distance 10, against the table's lower bound 373 (upper bound 1569: no label; the table says that for n > 28 unmarked upper bounds are from the Johnson bound), a margin of 4 words. This package contains one object only: object/A-30-10-10-377words.txt (one word per line as 30 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 4 chained runs of a seeded bit-swap tabu search, started from the 373-word code Brouwer hosts for A(30,10,10) (https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H), credited in the table to Jiang Chang. The first run starts from the 373 start words plus 1 word of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 10, minimizing the sum over such pairs of 10 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 243 of its 377 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 4 runs (1726 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 70876 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 8, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(30,10,10) = A(30,10,20) | 373 | 1569 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-03T22:54:37Z |

The table's lower bound 373 carries label Cha: Jiang Chang, whose 373-word code came in his email to A. E. Brouwer of 2026-11-10 (the Cha entry's arXiv:2611.00173 and email of 2026-11-05 are about upper bounds). Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 1569.
- Only A(30,10,10) (and its complement cell A(30,10,20)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Jiang Chang: the 373-word code for A(30,10,10) that the search started from, sent in his email to A. E. Brouwer of 2026-11-10 (label Cha in the table).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
