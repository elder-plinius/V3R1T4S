# constant-weight-codes: A(41,4,5) >= 19570

## What

The file object/A-41-4-5-19570words.txt (sha256 bc33a7d7...) is a list of 19570 distinct binary words of length 41, each of weight 5, with minimum Hamming distance 4 (so also A(41,4,36) at least 19570 by complement), which exceeds the lower bound 19258 and does not exceed the Johnson bound 20254 of the A(41,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.

In numbers: 19570 binary words of length 41 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 19258, a margin of 312 words. This package contains one object only:
object/A-41-4-5-19570words.txt (one word per line as 41 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code of the neighbouring cell A(40,4,5) (17504 words, label Piv) with a zero coordinate appended (17504 words,
https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H ) was the start code of an iterated local search
over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 17504 -> 19568 -> 19569 -> 19570. The object shares 17023 of its 19570 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 470 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
191,482,665 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 00:39:47 GMT) | A(41,4,5) = A(41,4,36) | 19258 | 20254 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T08:50:00Z |
| V3R1T4S pull request #1417 (our own earlier package for this cell; superseded by this package and to be closed) | A(41,4,5) | 19568 | | https://github.com/elder-plinius/V3R1T4S/pull/1417 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(41,4,5) | 19570 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 19258 (label p, a construction using partitions, no author named). This list of the table gives no upper bound; the Johnson bound is 20254.
- Only A(41,4,5) (and its complement cell A(41,4,36)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label p in the table (the cell's lower bound): using partitions.
- Label Piv in the table (the start code): Denys Piven, email 2026-12-10 with 28 codes.
- The A(40,4,5) code of 17504 words is our own (V3R1T4S pull request #1405; in the table under label Piv since 2026-12-10). It was grown from Kerem Dilker's 17495-word code, the table's code for A(40,4,5) before that (label Di).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
