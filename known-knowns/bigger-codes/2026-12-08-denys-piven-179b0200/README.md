# constant-weight-codes: A(28,4,6) >= 15995

## What

The file object/A-28-4-6-15995words.txt (sha256 179b0200...) is a list of 15995 distinct binary words of length 28, each of weight 6, with minimum Hamming distance 4 (so also A(28,4,22) at least 15995 by complement), which exceeds the lower bound 15985 and does not exceed the Johnson bound 16380 of the A(28,4,6) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z.

In numbers: 15995 binary words of length 28 and weight 6 with minimum Hamming distance 4, against the table's
lower bound 15985, a margin of 10 words. This package contains one object only:
object/A-28-4-6-15995words.txt (one word per line as 28 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: the table's record code (label Mea) (15985 words, https://aeb.win.tue.nl/codes/cwc/d4/a28.4.6.15985H) was the start code of an iterated local search
over the whole space of weight-6 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 15985 -> 15994 -> 15995. The object
shares 15568 of its 15995 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
127,912,015 pairs (with the full distance histogram), confirms the same by a second route (no 5-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(28,4,6) = A(28,4,22) | 15985 | 16380 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 15985. The d=4 table lists no upper bound; the Johnson bound is 16380.
- Only A(28,4,6) (and its complement cell A(28,4,22)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table: Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
