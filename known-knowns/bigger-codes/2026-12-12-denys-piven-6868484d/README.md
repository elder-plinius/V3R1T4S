# constant-weight-codes: A(41,4,5) >= 19583

## What

The file object/A-41-4-5-19583words.txt (sha256 6868484d...) is a list of 19583 distinct binary words of length 41, each of weight 5, with minimum Hamming distance 4 (so also A(41,4,36) at least 19583 by complement), which exceeds the lower bound 19258 and does not exceed the Johnson bound 20254 of the A(41,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z.

In numbers: 19583 binary words of length 41 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 19258, a margin of 325 words. This package contains one object only:
object/A-41-4-5-19583words.txt (one word per line as 41 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the object's seed is our own A(40,4,5) code of 17513 words (V3R1T4S pull request #1433, not yet in the table;
https://raw.githubusercontent.com/DenysPiven/constant-weight-codes/main/codes/d4/a40.4.5.17513.txt )
with a zero coordinate appended; 17030 of those 17513 words are in the object. That code itself grew from the table's A(39,4,5)
code (15618 words, label Ad, Peter Adel) with a zero coordinate appended (pull request #1433 gives its lineage); 15258 of the
Ad words, with two zero coordinates appended, are in the object. An iterated local search over the whole space of weight-5
words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and forced insertions of words with few
conflicts, with one conflict counter per word of the space) grew it in slices of 300 seconds on one laptop: one slice
from the zero-extended 17513-word code to 19571 words, then slices from the best code held; sizes 17513 -> 19571 -> 19576 -> 19579 -> 19581 -> 19582 -> 19583.
The table has no code for A(41,4,5): its lower bound 19258 has label p (a construction using partitions). No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 220 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
191,737,153 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT) | A(41,4,5) = A(41,4,36) | 19258 | 20254 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T21:11:47Z |
| V3R1T4S pull request #1434 (the author's earlier package for this cell, 19570 words) | A(41,4,5) | 19570 | | https://github.com/elder-plinius/V3R1T4S/pull/1434 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(41,4,5) | 19583 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 19258 (label p, a construction using partitions, no author named). This list of the table gives no upper bound; the Johnson bound is 20254.
- Only A(41,4,5) (and its complement cell A(41,4,36)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label p in the table (the cell's lower bound, the bar this claim is measured against): using partitions.
- Label Ad in the table (the A(39,4,5) code of 15618 words; with two zero coordinates appended, 15258 of its words are in the object): Peter Adel, email 2026-11-09 with 13 new codes.
- Label Piv in the table (the table's A(40,4,5) code of 17504 words, our own earlier code (V3R1T4S pull request #1405)): Denys Piven, email 2026-12-10 with 28 codes.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
