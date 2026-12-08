# constant-weight-codes: A(26,6,13) >= 16378

## What

The file object/A-26-6-13-16378words.txt (sha256 ec82f3c2...) is a list of 16378 distinct binary words of length 26, each of weight 13, with minimum Hamming distance 6, which exceeds the lower bound 16254 and does not exceed the upper bound 61174 of the A(26,6,13) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z.

In numbers: 16378 binary words of length 26 and weight 13 with minimum Hamming distance 6, against the table's
lower bound 16254, a margin of 124 words. This package contains one object only:
object/A-26-6-13-16378words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: the table's record code (label Cha) (16254 words, https://aeb.win.tue.nl/codes/cwc/d6/a26.6.13.16254H) was the start code of an iterated local search
over the whole space of weight-13 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 16254 -> 16273 -> 16307 -> 16322 -> 16348 -> 16353 -> 16360 -> 16371 -> 16376 -> 16377 -> 16378. The object
shares 13544 of its 16378 words with the complement of the start code (complementing every word maps an A(26,6,13) code to another one; our downloaded copy of the start code, which the search started from, holds the complements of the hosted words, e.g. 3FF8014 for the hosted 0007FEB). No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
134,111,253 pairs (with the full distance histogram), confirms the same by a second route (no 11-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(26,6,13) = A(26,6,13) | 16254 | 61174 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 16254. The upper bound is 61174.
- Only A(26,6,13) (a cell that is its own complement).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table: Jiang Chang (label Cha in Brouwer's reference list), for the 16254 lower bound.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
