# constant-weight-codes: A(28,6,8) >= 6360

## What

The file object/A-28-6-8-6360words.txt (sha256 e0597751...) is a list of 6360 distinct binary words of length 28, each of weight 8, with minimum Hamming distance 6 (so also A(28,6,20) at least 6360 by complement), which exceeds the lower bound 6359 and does not exceed the upper bound 12285 of the A(28,6,8) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z.

In numbers: 6360 binary words of length 28 and weight 8 with minimum Hamming distance 6, against the table's
lower bound 6359, a margin of 1 word. This package contains one object only:
object/A-28-6-8-6360words.txt (one word per line as 28 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: the table's record code (label Car) (6359 words, https://aeb.win.tue.nl/codes/cwc/d6/a28.6.8.6359H) was the start code of an iterated local search
over the whole space of weight-8 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 6359 -> 6360. The object
shares 6171 of its 6360 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
20,221,620 pairs (with the full distance histogram), confirms the same by a second route (no 6-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(28,6,8) = A(28,6,20) | 6359 | 12285 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 6359. The upper bound is 12285.
- Only A(28,6,8) (and its complement cell A(28,6,20)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table: Car: Philip Carder, email 2026-12-01, 15 new bounds.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
