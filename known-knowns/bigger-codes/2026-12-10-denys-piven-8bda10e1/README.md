# constant-weight-codes: A(52,6,6) >= 12713

## What

The file object/A-52-6-6-12713words.txt (sha256 8bda10e1...) is a list of 12713 distinct binary words of length 52, each of weight 6, with minimum Hamming distance 6 (so also A(52,6,46) at least 12713 by complement), which exceeds the lower bound 12712 and does not exceed the upper bound 17680 of the A(52,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-10T11:07:27Z.

In numbers: 12713 binary words of length 52 and weight 6 with minimum Hamming distance 6, against the table's
lower bound 12712, a margin of 1 word. This package contains one object only:
object/A-52-6-6-12713words.txt (one word per line as 52 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Sma) (12712 words, https://aeb.win.tue.nl/codes/cwc/d6/a52.6.6.12712H) was the start code of an iterated local search
over the whole space of weight-6 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 12712 -> 12713. The object shares 12463 of its 12713 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 160 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
80,803,828 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT) | A(52,6,6) = A(52,6,46) | 12712 | 17680 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T11:07:27Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 12712. The upper bound is 17680.
- Only A(52,6,6) (and its complement cell A(52,6,46)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table and the start code, label Sma: Basma Smart (Iraq), with Claude (Anthropic),
email 2026-11-24 with 21 new codes.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
