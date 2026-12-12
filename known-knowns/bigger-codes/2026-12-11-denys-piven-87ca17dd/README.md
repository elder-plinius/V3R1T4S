# constant-weight-codes: A(40,4,5) >= 17513

## What

The file object/A-40-4-5-17513words.txt (sha256 87ca17dd...) is a list of 17513 distinct binary words of length 40, each of weight 5, with minimum Hamming distance 4 (so also A(40,4,35) at least 17513 by complement), which exceeds the lower bound 17504 and does not exceed the Johnson bound 17784 of the A(40,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.

In numbers: 17513 binary words of length 40 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 17504, a margin of 9 words. This package contains one object only:
object/A-40-4-5-17513words.txt (one word per line as 40 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the object descends from the table's A(39,4,5) code (15618 words, label Ad, Peter Adel:
https://aeb.win.tue.nl/codes/cwc/d4/a39.4.5.15618H ) with a zero coordinate appended; 15348 of those 15618 words are in the object. An iterated local
search over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space) grew it in slices of
300 seconds on one laptop: one slice from the zero-extended A(39,4,5) code to 17506 words, then slices from the best
code held; sizes 17504 -> 17506 -> 17508 -> 17511 -> 17512 -> 17513. The table's A(40,4,5) code (17504 words, label
Piv, our own earlier code) is the bar this claim is measured against and was the earlier start code of the search on
this cell; the object shares 11752 of its 17513 words with it. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 440 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
153,343,828 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 00:39:47 GMT) | A(40,4,5) = A(40,4,35) | 17504 | 17784 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T08:50:00Z |
| V3R1T4S pull request #1405 (the author's earlier package for this cell, 17504 words; closed on 2026-12-11) | A(40,4,5) | 17504 | | https://github.com/elder-plinius/V3R1T4S/pull/1405 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(40,4,5) | 17513 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 17504 (label Piv, Denys Piven). That code is our own earlier one. This list of the table gives no upper bound; the Johnson bound is 17784.
- Only A(40,4,5) (and its complement cell A(40,4,35)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Piv in the table (the cell's lower bound and the earlier start code; 11752 of its 17504 words are in the object): Denys Piven, email 2026-12-10 with 28 codes.
- Label Ad in the table (the code the object descends from: the A(39,4,5) code of 15618 words with a zero coordinate appended; 15348 of its words are in the object): Peter Adel, email 2026-11-09 with 13 new codes.
- The table's 17504-word code is our own earlier code (V3R1T4S pull request #1405). It was grown from Kerem Dilker's 17495-word code, the table's code for this cell before 2026-12-10 (label Di).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
