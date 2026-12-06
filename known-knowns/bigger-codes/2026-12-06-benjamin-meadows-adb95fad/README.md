# constant-weight-codes: A(29,12,12) >= 129

## What

The file object/A-29-12-12-129words.txt (sha256 adb95fad...) is a list of 129 distinct binary words of length 29, each of weight 12, with minimum Hamming distance 12 (so also A(29,12,17) at least 129 by complement), which exceeds the lower bound 124 and does not exceed the upper bound 298 of the A(29,12,12) cell as recorded in RECORD.md from the table fetched at 2026-12-06T20:52:14Z.

In numbers: 129 binary words of length 29 and weight 12 with minimum Hamming distance 12, against the table's lower bound 124 (label Mur: Rusty McMurray, email 2026-12-06; upper bound 298, label L: Delsarte linear programming bound), a margin of 5 words. This package contains one object only: object/A-29-12-12-129words.txt (one word per line as 29 characters 0/1, after a one-line description starting with `#`).

The construction, in words: 5 chained runs of a seeded bit-swap tabu search, started from the 124-word code by Rusty McMurray that Brouwer hosts for A(29,12,12) (https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124). The first run starts from the 124 start words plus 1 added word; each later run starts from the previous run's output plus one such word. The added word is not chosen from all weight-12 words: the program makes min(2,000,000, 4×10^9 / number of start words) random draws of weight-12 words, which is 2,000,000 draws in every run here (124 to 128 start words), from a second generator seeded from the run's seeded generator (draws are with replacement, and a draw equal to a start word is skipped); among the draws of least distance shortfall against the start words, the run's own generator picks one (on a restart, the run re-reads its start words and picks again from the same draws). Each run then repeatedly moves, inside a word of a pair at distance below 12, a 1 from a position where both words of the pair have a 1 to a position where both have a 0, minimizing the sum over such pairs of 12 minus their distance, with a tabu list, until no such pair is left; its output is the next run's start. These moves change words, so the final code shares 69 of its 129 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the 5 runs and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; under a second on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 8256 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved below distance 12, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core). The 5 runs took 177.6 CPU seconds in the original and 100.1 CPU seconds in the replay in how-we-built-it/logs/rebuild-run.log; each step is capped at 3600 CPU seconds. Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sun, 06 Dec 2026 17:29:09 GMT) | A(29,12,12) = A(29,12,17) | 124 | 298 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-06T20:52:14Z |

The table's lower bound 124 carries label Mur: Rusty McMurray, email 2026-12-06, and links the 124-word code https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124, the start code of this search. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 298.
- Only A(29,12,12) (and its complement cell A(29,12,17)).
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Rusty McMurray: the 124-word code for A(29,12,12) that the search started from, sent to A. E. Brouwer by email on 2026-12-06 (table label Mur) and hosted at https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124 (Last-Modified Sun, 06 Dec 2026 17:29:09 GMT). 69 of its 124 words are in the 129-word code.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
