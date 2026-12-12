# constant-weight-codes: A(31,8,8) >= 1375

## What

The file object/A-31-8-8-1375words.txt (sha256 a1299430...) is a list of 1375 distinct binary words of length 31, each of weight 8, with minimum Hamming distance 8 (so also A(31,8,23) at least 1375 by complement), which exceeds the lower bound 1366 and does not exceed the Johnson bound 2638 of the A(31,8,8) cell as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z.

In numbers: 1375 binary words of length 31 and weight 8 with minimum Hamming distance 8, against the table's
lower bound 1366, a margin of 9 words. This package contains one object only:
object/A-31-8-8-1375words.txt (one word per line as 31 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the object's seed is the table's A(32,8,8) code (1713 words, label Lin, Qihong Lin:
https://aeb.win.tue.nl/codes/cwc/d8/a32.8.8.1713H ) shortened on coordinate 27, the coordinate with the fewest ones: its 1325 words with a zero there,
with that coordinate deleted. 1075 of the object's 1375 words are words of that shortened code. An iterated local search
over the whole space of weight-8 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space) grew it in slices of
300 seconds on one laptop: one slice from the shortened code to 1371 words, then slices from the best code held; sizes
1325 (seed) -> 1371 -> 1374 -> 1375. The table's A(31,8,8) code (1366 words, label Car) is the bar this claim is
measured against and was the first start code of the search on this cell; the object does not descend from it and
shares no word with it (bit i of a hex word is coordinate i, in this package and in the table's files). No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; a few seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
944,625 pairs (with the full distance histogram), confirms the same by a second route (no 5-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT) | A(31,8,8) = A(31,8,23) | 1366 | 2638 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T21:11:47Z |
| V3R1T4S pull request #1430 (the author's earlier package for this cell, 1374 words) | A(31,8,8) | 1374 | | https://github.com/elder-plinius/V3R1T4S/pull/1430 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(31,8,8) | 1375 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 1366 (label Car, Philip Carder). This list of the table gives no upper bound; the Johnson bound is 2638.
- Only A(31,8,8) (and its complement cell A(31,8,23)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Car in the table (the cell's lower bound, the bar this claim is measured against, and the first start code of the search on this cell): Philip Carder, email 2026-12-01, 15 new bounds.
- Label Lin in the table (the object's seed: the A(32,8,8) code of 1713 words, shortened on coordinate 27 to 1325 words, 1075 of which are in the object): Qihong Lin, email Oct. 2026, with 7 improved lower bounds for A(n,8,8), 32≤n≤39.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
