# constant-weight-codes: A(51,6,6) >= 11865

## What

The file object/A-51-6-6-11865words.txt (sha256 f1496fa5...) is a list of 11865 distinct binary words of length 51, each of weight 6, with minimum Hamming distance 6 (so also A(51,6,45) at least 11865 by complement), which exceeds the lower bound 11864 and does not exceed the upper bound 16660 of the A(51,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z.

In numbers: 11865 binary words of length 51 and weight 6 with minimum Hamming distance 6, against the table's
lower bound 11864, a margin of 1 word. This package contains one object only:
object/A-51-6-6-11865words.txt (one word per line as 51 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Sma) (11864 words, https://aeb.win.tue.nl/codes/cwc/d6/a51.6.6.11864H) was the start code of an iterated local search
over the whole space of weight-6 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 11864 -> 11865. The object shares 11620 of its 11865 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 10 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
70,383,180 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(51,6,6) = A(51,6,45) | 11864 | 16660 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T08:44:40Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 11864 (label Sma, Basma Smart). The upper bound is 16660.
- Only A(51,6,6) (and its complement cell A(51,6,45)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table and the start code, label Sma: Basma Smart (Iraq), with Claude (Anthropic), email 2026-11-24 with 21 new codes.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
