# constant-weight-codes: A(51,4,5) >= 47797

## What

The file object/A-51-4-5-47797words.txt (sha256 5cc97ceb...) is a list of 47797 distinct binary words of length 51, each of weight 5, with minimum Hamming distance 4 (so also A(51,4,46) at least 47797 by complement), which exceeds the lower bound 47460 and does not exceed the Johnson bound 49980 of the A(51,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z.

In numbers: 47797 binary words of length 51 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 47460, a margin of 337 words. This package contains one object only:
object/A-51-4-5-47797words.txt (one word per line as 5 characters, the positions of its ones in increasing order with one character per
position (`0`-`9` = 0-9, `A`-`Z` = 10-35, `a`-`z` = 36-61, `+` = 62, `/` = 63), after a one-line description starting
with `#`; the 0/1 form of the file would be 2.5 MB, above the repository's limit of 1 MB per file).

The construction, in words: the object descends from the table's A(50,4,5) code (43960 words, label Di, Kerem Dilker:
https://aeb.win.tue.nl/codes/cwc/d4/a50.4.5.43960H ) with a zero coordinate appended; 42216 of those 43960 words are in the object. An iterated local
search over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space) grew it in slices of
300 seconds on one laptop: one slice from the zero-extended A(50,4,5) code to 47791 words, then slices from the best
code held; sizes 43960 -> 47791 -> 47794 -> 47797. The table's A(51,4,5) code (47460 words, label Can) is the bar this
claim is measured against and was the first start code of the search on this cell; the object shares 3564 of its 47797
words with it (bit i of a hex word is coordinate i, in this package and in the table's files). No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 30 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the minimum distance (the code has 1,142,252,706 pairs, so
instead of all pairs it generates, for every word, every weight-5 word at distance below 4 from it and looks it up in the code), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT) | A(51,4,5) = A(51,4,46) | 47460 | 49980 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T21:11:47Z |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(51,4,5) | 47797 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 47460 (label Can, Arhan Canli). This list of the table gives no upper bound; the Johnson bound is 49980.
- Only A(51,4,5) (and its complement cell A(51,4,46)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted codes the search started from).
- Label Can in the table (the cell's lower bound, the bar this claim is measured against, and the first start code of the search on this cell; 3564 of its 47460 words are in the object): Arhan Canli, email 2026-11-03/04, 11+28 new bounds.
- Label Di in the table (the code the object descends from: the A(50,4,5) code of 43960 words with a zero coordinate appended; 42216 of its words are in the object): Kerem Dilker, email 2026-11-26 with 31 new bounds.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
