# constant-weight-codes: A(26,6,11) >= 12727

## What

The file object/A-26-6-11-12727words.txt (sha256 9bdf29da...) is a list of 12727 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12727 by complement), which exceeds the lower bound 12724 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z.

In numbers: 12727 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's
lower bound 12724, a margin of 3 words. This package contains one object only:
object/A-26-6-11-12727words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Ali) (12724 words,
https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H ) was the start code of an iterated local search
over the whole space of weight-11 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 12724 -> 12726 -> 12727. The object shares 12448 of its 12727 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 110 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
80,981,901 pairs (with the full distance histogram), confirms the same by a second route (no 9-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT) | A(26,6,11) = A(26,6,15) | 12724 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T21:11:47Z |
| V3R1T4S pull request #1425 by TheBenMeadows (open at packaging; an independent search line: its code shares 9112 words with the table's 12724-word code, ours 12448) | A(26,6,11) | 12726 | | https://github.com/elder-plinius/V3R1T4S/pull/1425 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(26,6,11) | 12727 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 12724 (label Ali, Masoud Alipour). The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Ali in the table (the cell's lower bound and the start code): Masoud Alipour, email 2026-12-10 with 4 new codes.
- Label Mo in the table (the cell's upper bound 42017): B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
