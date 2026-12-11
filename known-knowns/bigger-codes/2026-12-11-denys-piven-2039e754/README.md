# constant-weight-codes: A(58,4,5) >= 80989

## What

The file object/A-58-4-5-80989words.txt (sha256 2039e754...) is a list of 80989 distinct binary words of length 58, each of weight 5, with minimum Hamming distance 4 (so also A(58,4,53) at least 80989 by complement), which exceeds the lower bound 80981 and does not exceed the Johnson bound 83311 of the A(58,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.

In numbers: 80989 binary words of length 58 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 80981, a margin of 8 words. This package contains one object only:
object/A-58-4-5-80989words.txt (one word per line as 5 characters, the positions of its ones in increasing order with one character per
position (`0`-`9` = 0-9, `A`-`Z` = 10-35, `a`-`z` = 36-61, `+` = 62, `/` = 63), after a one-line description starting
with `#`; the 0/1 form of the file would be 4.8 MB, above the repository's limit of 1 MB per file).

The construction, in words: the table's record code (label Piv) (80981 words,
https://aeb.win.tue.nl/codes/cwc/d4/a58.4.5.80981H ) was the start code of an iterated local search
over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 80981 -> 80982 -> 80983 -> 80985 -> 80986 -> 80987 -> 80989. The object shares 80082 of its 80989 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 190 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the minimum distance (the code has 3,279,568,566 pairs, so
instead of all pairs it generates, for every word, every weight-5 word at distance below 4 from it and looks it up in the code), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 00:39:47 GMT) | A(58,4,5) = A(58,4,53) | 80981 | 83311 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T08:50:00Z |
| V3R1T4S pull request #1423 (our own earlier package for this cell; superseded by this package and to be closed) | A(58,4,5) | 80982 | | https://github.com/elder-plinius/V3R1T4S/pull/1423 | |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(58,4,5) | 80989 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 80981 (label Piv, Denys Piven). That code is our own earlier one. This list of the table gives no upper bound; the Johnson bound is 83311.
- Only A(58,4,5) (and its complement cell A(58,4,53)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Piv in the table (the cell's lower bound and the start code): Denys Piven, email 2026-12-10 with 28 codes.
- The table's 80981-word code is our own earlier code (V3R1T4S pull request #1411). It was grown from Kerem Dilker's 80980-word code, the table's code for this cell before 2026-12-10 (label Di).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
