# constant-weight-codes: A(31,10,14) >= 1777

## What

The file object/A-31-10-14-1777words.txt (sha256 4108e488...) is a list of 1777 distinct binary words of length 31, each of weight 14, with minimum Hamming distance 10 (so also A(31,10,17) at least 1777 by complement), which exceeds the lower bound 1771 and does not exceed the upper bound 13519 of the A(31,10,14) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 1777 binary words of length 31 and weight 14 with minimum Hamming distance 10, against the table's lower bound 1771 (upper bound 13519: label Po: Sven Polak, arXiv:1703.05171), a margin of 6 words. This package contains one object only: object/A-31-10-14-1777words.txt (one word per line as 31 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 238 chained runs of a seeded bit-swap tabu search, started from the 1467-word code Brouwer hosts for A(30,10,14) (https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H), credited in the table to Jordan Boisclair, lengthened by appending a 0 to every word. The first run starts from the 1467 start words plus 73 words of least distance shortfall against them; each later run starts from the previous run's output plus one such word. Each run then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 10, minimizing the sum over such pairs of 10 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 1179 of its 1777 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 238 runs (2966 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 1577976 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 8, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(31,10,14) = A(31,10,17) | 1771 | 13519 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 1771 carries label Mea: Benjamin Meadows, emails 2026-11-26,27,28 (an earlier code by the same contributor). Echols (arXiv:2608.13906; code files in the repository the paper points to) lists 1539 for this cell; Lysenstoen (arXiv:2607.19550) lists no value for it. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 13519.
- Only A(31,10,14) (and its complement cell A(31,10,17)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(30,10,14) (https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Jordan Boisclair: the 1467-word code for A(30,10,14) that the search started from (emails to A. E. Brouwer of 2026-08-22, 2026-08-30 and 2026-11-20, as credited in the table).
- The table's lower bound 1771 for A(31,10,14) is an earlier code by the same contributor (label Mea): the output of step 232 of the same chain of runs (how-we-built-it/chain.tsv).
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
