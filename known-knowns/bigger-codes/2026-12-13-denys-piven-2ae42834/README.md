# constant-weight-codes: A(31,6,5) >= 377

## What

The file object/A-31-6-5-377words.txt (sha256 2ae42834...) is a list of 377 distinct binary words of length 31, each of weight 5, with minimum Hamming distance 6 (so also A(31,6,26) at least 377 by complement), which exceeds the lower bound 372 and does not exceed the upper bound 415 of the A(31,6,5) cell as recorded in RECORD.md from the table fetched at 2026-12-13T07:27:13Z.

In numbers: 377 binary words of length 31 and weight 5 with minimum Hamming distance 6, against the table's
lower bound 372, a margin of 5 words. This package contains one object only:
object/A-31-6-5-377words.txt (one word per line as 31 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the object's seed is our own A(32,6,5) code of 404 words (in this package: how-we-built-it/seed-A-32-6-5-404words.txt; it is below the
table's 416 for that cell and is no record), shortened on coordinate 31, the coordinate with the fewest ones (47): its 357 words with
a zero there, with that coordinate deleted. 294 of the object's 377 words are words of that shortened code. An iterated local search
over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and forced insertions
of words with few conflicts, with one conflict counter per word of the space) grew it in one slice of 300 seconds on one laptop:
357 (seed) -> 377. The 404-word A(32,6,5) code was built by the same search on that cell (slices of 2026-12-10 and 2026-12-11, log
included) and shares no word with the table's cyclic codes of A(32,6,5) or A(31,6,5). The table's A(31,6,5) code (372 words, label c)
is the bar this claim is measured against; the object does not descend from it and shares no word with it (bit i of a hex word is
coordinate i, in this package; in the table's cyclic files character i of a 0/1 row is coordinate i). No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; a few seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
70,876 pairs (with the full distance histogram), confirms the same by a second route (no 3-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sat, 12 Dec 2026 21:11:27 GMT) | A(31,6,5) = A(31,6,26) | 372 | 415 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-13T07:27:13Z |
| constant-weight-codes site, Denys Piven (our own; this same code) | A(31,6,5) | 377 | | https://denyspiven.github.io/constant-weight-codes/ | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 372 (label c, circulant, or code with cyclic group). The upper bound is 415.
- Only A(31,6,5) (and its complement cell A(31,6,26)).
- Not a new construction method: a standard local search for independent sets, started from our own shortened code described above.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- Label c in the table (the cell's lower bound 372 (12 base words under the cyclic shift of the 31 coordinates), the bar this claim is measured against; the object shares no word with it): circulant, or code with cyclic group.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Masoud (@masoud-al): the idea of candidate buckets by conflict count, from his `hunt_cached_buckets.c` (V3R1T4S pull requests #1394 to #1397).
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
