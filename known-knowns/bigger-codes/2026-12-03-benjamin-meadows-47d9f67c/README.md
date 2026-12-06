# constant-weight-codes: A(27,12,11) >= 58

## What

The file object/A-27-12-11-58words.txt (sha256 47d9f67c...) is a list of 58 distinct binary words of length 27, each of weight 11, with minimum Hamming distance 12 (so also A(27,12,16) at least 58 by complement), which exceeds the lower bound 54 and does not exceed the upper bound 90 of the A(27,12,11) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.

In numbers: 58 binary words of length 27 and weight 11 with minimum Hamming distance 12, against the table's lower bound 54 (upper bound 90: no label; for n <= 28 the table takes unmarked upper bounds from Agrell, Vardy and Zeger, IEEE Trans. Inform. Theory 46 (2000) 2373-2395), a margin of 4 words. This package contains one object only: object/A-27-12-11-58words.txt (one word per line as 27 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 4 chained runs of a seeded bit-swap tabu search, started from the 41-word code Brouwer hosts for A(26,12,11) (https://aeb.win.tue.nl/codes/cwc/d12/i26.11), given in the table with label g (a code with a specified group of automorphisms; no author named; for that cell the table now lists a 42-word code by the contributor of this claim instead, and the 41-word file is still hosted), lengthened by appending a 0 to every word. The first run starts from the 41 start words plus 14 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 12, minimizing the sum over such pairs of 12 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 20 of its 58 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 4 runs (50 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 1653 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 10, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(27,12,11) = A(27,12,16) | 54 | 90 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-03T22:54:37Z |

The table's lower bound 54 carries label c: a circulant code, or a code with a cyclic group; no author named. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 90.
- Only A(27,12,11) (and its complement cell A(27,12,16)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(26,12,11) (https://aeb.win.tue.nl/codes/cwc/d12/i26.11), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- The 41-word code for A(26,12,11) that the search started from (https://aeb.win.tue.nl/codes/cwc/d12/i26.11, given in the table with label g (a code with a specified group of automorphisms; no author named; for that cell the table now lists a 42-word code by the contributor of this claim instead, and the 41-word file is still hosted)).
- The table's lower bound 54 for A(27,12,11), label c (a circulant code, or a code with a cyclic group; no author named), hosted at https://aeb.win.tue.nl/codes/cwc/d12/i27.11, compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
