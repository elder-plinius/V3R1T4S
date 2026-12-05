# constant-weight-codes: A(29,10,10) >= 272

## What

The file object/A-29-10-10-272words.txt (sha256 aac23c53...) is a list of 272 distinct binary words of length 29, each of weight 10, with minimum Hamming distance 10 (so also A(29,10,19) at least 272 by complement), which exceeds the lower bound 266 and does not exceed the upper bound 1090 of the A(29,10,10) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.

In numbers: 272 binary words of length 29 and weight 10 with minimum Hamming distance 10, against the table's lower bound 266 (upper bound 1090: no label; the table says that for n > 28 unmarked upper bounds are from the Johnson bound), a margin of 6 words. This package contains one object only: object/A-29-10-10-272words.txt (one word per line as 29 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 6 chained runs of a seeded bit-swap tabu search, started from the 373-word code Brouwer hosts for A(30,10,10) (https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H), credited in the table to Jiang Chang, shortened at position 1 (counting from 0, left to right): the words with a 0 there, with that position deleted. The first run starts from the 252 start words plus 15 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 10, minimizing the sum over such pairs of 10 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 162 of its 272 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 6 runs (2763 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 36856 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 8, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(29,10,10) = A(29,10,19) | 266 | 1090 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-03T22:54:37Z |

The table's lower bound 266 carries label g: a code with a specified group of automorphisms; no author named. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 1090.
- Only A(29,10,10) (and its complement cell A(29,10,19)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(30,10,10) (https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Jiang Chang: the 373-word code for A(30,10,10) that the search started from (arXiv:2611.00173 and emails to A. E. Brouwer of 2026-11-05 and 2026-11-10, as credited in the table).
- The table's lower bound 266 for A(29,10,10), label g (a code with a specified group of automorphisms; no author named), hosted at https://aeb.win.tue.nl/codes/cwc/d10/i29.10, compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
