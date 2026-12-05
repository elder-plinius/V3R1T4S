# constant-weight-codes: A(26,8,9) >= 891

## What

The file object/A-26-8-9-891words.txt (sha256 2246f80f...) is a list of 891 distinct binary words of length 26, each of weight 9, with minimum Hamming distance 8 (so also A(26,8,17) at least 891 by complement), which exceeds the lower bound 890 and does not exceed the upper bound 1901 of the A(26,8,9) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.

In numbers: 891 binary words of length 26 and weight 9 with minimum Hamming distance 8, against the table's lower bound 890 (upper bound 1901: label Po: Sven Polak, arXiv:1703.05171), a margin of 1 word. This package contains one object only: object/A-26-8-9-891words.txt (one word per line as 26 characters 0/1, after a one-line description starting with `#`).

The construction, in words: one run of a seeded bit-swap tabu search, started from the 890-word code Brouwer hosts for A(26,8,9) (https://aeb.win.tue.nl/codes/cwc/d8/a26.8.9.890H), credited in the table to William Echols. The run starts from the 890 seed words plus 1 word of least distance shortfall against them, and then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 8, minimizing the sum over such pairs of 8 minus their distance, with a tabu list, until no such pair is left. These moves change words, so the final code shares 856 of its 891 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the run (462 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 396495 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 6, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core; the original run took 462 CPU seconds, and the replay in how-we-built-it/logs/rebuild-run.log took 1287 CPU seconds). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(26,8,9) = A(26,8,17) | 890 | 1901 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-03T22:54:37Z |

The table's lower bound 890 carries label E: William Echols, arXiv:2608.13906. Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 890 for this cell, the table's current lower bound. Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 1901.
- Only A(26,8,9) (and its complement cell A(26,8,17)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d8/a26.8.9.890H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- William Echols: the 890-word code for A(26,8,9) that the search started from (arXiv:2608.13906 (https://arxiv.org/abs/2608.13906)).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
