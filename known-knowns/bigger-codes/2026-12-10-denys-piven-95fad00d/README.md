# constant-weight-codes: A(63,4,5) >= 115336

## What

The file object/A-63-4-5-115336words.txt (sha256 95fad00d...) is a list of 115336 distinct binary words of length 63, each of weight 5, with minimum Hamming distance 4 (so also A(63,4,58) at least 115336 by complement), which exceeds the lower bound 115322 and does not exceed the Johnson bound 119133 of the A(63,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z.

In numbers: 115336 binary words of length 63 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 115322, a margin of 14 words. This package contains one object only:
object/A-63-4-5-115336words.txt (one word per line as 5 characters, the positions of its ones in increasing order with one character per
position (`0`-`9` = 0-9, `A`-`Z` = 10-35, `a`-`z` = 36-61, `+` = 62, `/` = 63), after a one-line description starting
with `#`; the 0/1 form of the file would be 7.4 MB, above the repository's limit of 1 MB per file).

The construction, in words: the table's record code (label Di) (115322 words, https://aeb.win.tue.nl/codes/cwc/d4/a63.4.5.115322H) was the start code of an iterated local search
over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 115322 -> 115323 -> 115326 -> 115330 -> 115336. The object shares 114353 of its 115336 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 20 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the minimum distance (the code has 6,651,138,780 pairs, so
instead of all pairs it generates, for every word, every weight-5 word at distance below 4 from it and looks it up in the code), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(63,4,5) = A(63,4,58) | 115322 | 119133 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T08:44:40Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 115322 (label Di, Kerem Dilker). This list of the table gives no upper bound; the Johnson bound is 119133.
- Only A(63,4,5) (and its complement cell A(63,4,58)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table and the start code, label Di: Kerem Dilker, email 2026-11-26 with 31 new bounds.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
