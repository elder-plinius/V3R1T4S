# constant-weight-codes: A(26,12,11) >= 42

## What

The file object/A-26-12-11-42words.txt (sha256 af5f19db...) is a list of 42 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 12 (so also A(26,12,15) at least 42 by complement), which exceeds the lower bound 41 and does not exceed the upper bound 66 of the A(26,12,11) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.

In numbers: 42 binary words of length 26 and weight 11 with minimum Hamming distance 12, against the table's lower bound 41 (upper bound 66: label S: Alexander Schrijver, IEEE Trans. Inform. Theory 51 (2005) 2859-2866), a margin of 1 word. This package contains one object only: object/A-26-12-11-42words.txt (one word per line as 26 characters 0/1, after a one-line description starting with `#`).

The construction, in words: one run of a seeded bit-swap tabu search, started from the 82-word code Brouwer hosts for A(27,12,12) (https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82), given in the table without a label (for n <= 28 the table takes unmarked lower bounds from Brouwer, Shearer, Sloane and Smith, IEEE Trans. Inform. Theory 36 (1990) 1334-1380), shortened at position 15 (counting from 0, left to right): the words with a 1 there, with that position deleted. The run starts from the 37 seed words plus 5 words of least distance shortfall against them, and then repeatedly moves one 1 to a 0 position inside a word of a pair at distance below 12, minimizing the sum over such pairs of 12 minus their distance, with a tabu list, until no such pair is left. These moves change words, so the final code shares 25 of its 42 words with the start code. The search is deterministic given its random seeds: how-we-built-it/rebuild.sh downloads the start code, replays the run (14 CPU seconds in the original) and reproduces the object byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 861 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 10, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from the published start code: `sh how-we-built-it/rebuild.sh` (curl, a C++17 compiler and Python 3; one core, roughly the original CPU time above). Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 30 Nov 2026 16:59:23 GMT) | A(26,12,11) = A(26,12,15) | 41 | 66 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-01T03:19:18Z |

The table's lower bound 41 carries label g: a code with a specified group of automorphisms; no author named. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 66.
- Only A(26,12,11) (and its complement cell A(26,12,15)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a code derived from the one hosted for A(27,12,12) (https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- The 82-word code for A(27,12,12) that the search started from (https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82, given in the table without a label (for n <= 28 the table takes unmarked lower bounds from Brouwer, Shearer, Sloane and Smith, IEEE Trans. Inform. Theory 36 (1990) 1334-1380)).
- The table's lower bound 41 for A(26,12,11), label g (a code with a specified group of automorphisms; no author named), hosted at https://aeb.win.tue.nl/codes/cwc/d12/i26.11, compared against.
- Christopher D. Rosin, arXiv:2603.00174 and https://github.com/Constructive-Codes/CWBC (MIT licence): the bit-swap tabu search whose move scheme and parameters the search program follows.
- William Echols, arXiv:2608.13906: the seeded variant of the tabu search (starting from a known code, including codes of neighbouring cells, lengthened or shortened).
- Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
