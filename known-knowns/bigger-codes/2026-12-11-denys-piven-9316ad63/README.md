# constant-weight-codes: A(49,6,6) >= 10137

## What

The file object/A-49-6-6-10137words.txt (sha256 9316ad63...) is a list of 10137 distinct binary words of length 49, each of weight 6, with minimum Hamming distance 6 (so also A(49,6,43) at least 10137 by complement), which exceeds the lower bound 10135 and does not exceed the upper bound 13793 of the A(49,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.

In numbers: 10137 binary words of length 49 and weight 6 with minimum Hamming distance 6, against the table's
lower bound 10135, a margin of 2 words. This package contains one object only:
object/A-49-6-6-10137words.txt (one word per line as 49 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Piv) (10135 words,
https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10135H ) was the start code of an iterated local search
over the whole space of weight-6 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 10135 -> 10136 -> 10137. The object shares 9838 of its 10137 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 130 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
51,374,316 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 00:39:47 GMT) | A(49,6,6) = A(49,6,43) | 10135 | 13793 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T08:50:00Z |
| V3R1T4S pull request #1421 (our own earlier package for this cell; superseded by this package and to be closed) | A(49,6,6) | 10136 | | https://github.com/elder-plinius/V3R1T4S/pull/1421 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(49,6,6) | 10137 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 10135 (label Piv, Denys Piven). That code is our own earlier one. The upper bound is 13793.
- Only A(49,6,6) (and its complement cell A(49,6,43)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Piv in the table (the cell's lower bound and the start code): Denys Piven, email 2026-12-10 with 28 codes.
- The table's 10135-word code is our own earlier code (V3R1T4S pull request #1406). It was grown from Kerem Dilker's 10134-word code, the table's code for this cell before 2026-12-10 (label Di).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
