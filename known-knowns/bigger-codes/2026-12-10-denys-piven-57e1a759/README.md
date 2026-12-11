# constant-weight-codes: A(36,8,7) >= 775

## What

The file object/A-36-8-7-775words.txt (sha256 57e1a759...) is a list of 775 distinct binary words of length 36, each of weight 7, with minimum Hamming distance 8 (so also A(36,8,29) at least 775 by complement), which exceeds the lower bound 768 and does not exceed the upper bound 1620 of the A(36,8,7) cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z.

In numbers: 775 binary words of length 36 and weight 7 with minimum Hamming distance 8, against the table's
lower bound 768, a margin of 7 words. This package contains one object only:
object/A-36-8-7-775words.txt (one word per line as 36 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Lia) (768 words, https://aeb.win.tue.nl/codes/cwc/d8/a36.8.7.768H) was the start code of an iterated local search
over the whole space of weight-7 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 768 -> 775. The object shares 732 of its 775 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; a few seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
299,925 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(36,8,7) = A(36,8,29) | 768 | 1620 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T08:44:40Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 768 (label Lia, Jiajie Liang). The upper bound is 1620.
- Only A(36,8,7) (and its complement cell A(36,8,29)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table and the start code, label Lia: Jiajie Liang, emails 2026-12-07 with three codes.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
