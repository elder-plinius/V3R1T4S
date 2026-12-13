# constant-weight-codes: A(30,6,6) >= 1321

## What

The file object/A-30-6-6-1321words.txt (sha256 a0c5fa6d...) is a list of 1321 distinct binary words of length 30, each of weight 6, with minimum Hamming distance 6 (so also A(30,6,24) at least 1321 by complement), which exceeds the lower bound 1319 and does not exceed the upper bound 1820 of the A(30,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.

In numbers: 1321 binary words of length 30 and weight 6 with minimum Hamming distance 6, against the table's
lower bound 1319, a margin of 2 words. This package contains one object only:
object/A-30-6-6-1321words.txt (one word per line as 30 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code (label Car) (1319 words,
https://aeb.win.tue.nl/codes/cwc/d6/a30.6.6.1319H ) was the start code of an iterated local search
over the whole space of weight-6 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with few conflicts, with one conflict counter per word of the space). It ran in
slices of 300 seconds on one laptop; sizes 1319 -> 1321. The object shares 1181 of its 1321 words with the start
code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; a few seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
871,860 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Fri, 11 Dec 2026 00:39:47 GMT) | A(30,6,6) = A(30,6,24) | 1319 | 1820 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-11T08:50:00Z |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(30,6,6) | 1321 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 1319 (label Car, Philip Carder). The upper bound is 1820.
- Only A(30,6,6) (and its complement cell A(30,6,24)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Car in the table (the cell's lower bound and the start code): Philip Carder, email 2026-12-01, 15 new bounds.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
