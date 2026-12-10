# constant-weight-codes: A(55,4,5) >= 66598

## What

The file object/A-55-4-5-66598words.txt (sha256 32d12f7d...) is a list of 66598 distinct binary words of length 55, each of weight 5, with minimum Hamming distance 4 (so also A(55,4,50) at least 66598 by complement), which exceeds the lower bound 66596 and does not exceed the Johnson bound 68013 of the A(55,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z.

In numbers: 66598 binary words of length 55 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 66596, a margin of 2 words. This package contains one object only:
object/A-55-4-5-66598words.txt (one word per line as 5 characters, the positions of its ones in increasing order with one character per
position (`0`-`9` = 0-9, `A`-`Z` = 10-35, `a`-`z` = 36-61, `+` = 62, `/` = 63), after a one-line description starting
with `#`; the 0/1 form of the file would be 3.7 MB, above the repository's limit of 1 MB per file).

The construction, in words: the table's record code (label Sma) (66596 words, https://aeb.win.tue.nl/codes/cwc/d4/a55.4.5.66596H) was the start code of an iterated local search
over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 66596 -> 66598. The object shares 66551 of its 66598 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 10 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the minimum distance (the code has 2,217,613,503 pairs, so
instead of all pairs it generates, for every word, every weight-5 word at distance below 4 from it and looks it up in the code), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(55,4,5) = A(55,4,50) | 66596 | 68013 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T08:44:40Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 66596 (label Sma, Basma Smart). This list of the table gives no upper bound; the Johnson bound is 68013.
- Only A(55,4,5) (and its complement cell A(55,4,50)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table and the start code, label Sma: Basma Smart (Iraq), with Claude (Anthropic), email 2026-11-24 with 21 new codes.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
