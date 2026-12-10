# constant-weight-codes: A(31,8,6) >= 165

## What

The file object/A-31-8-6-165words.txt (sha256 0de2938f...) is a list of 165 distinct binary words of length 31, each of weight 6, with minimum Hamming distance 8 (so also A(31,8,25) at least 165 by complement), which exceeds the lower bound 161 and does not exceed the upper bound 217 of the A(31,8,6) cell as recorded in RECORD.md from the table fetched at 2026-12-10T21:29:22Z.

In numbers: 165 binary words of length 31 and weight 6 with minimum Hamming distance 8, against the table's
lower bound 161, a margin of 4 words. This package contains one object only:
object/A-31-8-6-165words.txt (one word per line as 31 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Šim) (161 words,
https://aeb.win.tue.nl/codes/cwc/d8/a31.8.6.161 ) was the start code of an iterated local search
over the whole space of weight-6 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 161 -> 165. The object shares 122 of its 165 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; a few seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
13,530 pairs (with the full distance histogram), confirms the same by a second route (no 3-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 10 Dec 2026 20:15:31 GMT) | A(31,8,6) = A(31,8,25) | 161 | 217 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T21:29:22Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 161 (label Šim, Filip Šimerda). The upper bound is 217.
- Only A(31,8,6) (and its complement cell A(31,8,25)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Šim in the table (the cell's lower bound and the start code): Filip Šimerda, emails 2026-12-06, shows A(24,10,9) ≥ 60, and email 2026-12-07 with 7 new codes.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
