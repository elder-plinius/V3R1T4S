# constant-weight-codes: A(24,4,5) >= 1930

## What

The file object/A-24-4-5-1930words.txt (sha256 5784db16...) is a list of 1930 distinct binary words of length 24, each of weight 5, with minimum Hamming distance 4 (so also A(24,4,19) at least 1930 by complement), which exceeds the lower bound 1926 and does not exceed the Johnson bound 2011 of the A(24,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z, and exceeds the value 1928 in V3R1T4S pull request #1357 (open).

In numbers: 1930 binary words of length 24 and weight 5 with minimum Hamming distance 4, against the table's
lower bound 1926 and the larger public value 1928, a margin of 2 words. This package contains one object only:
object/A-24-4-5-1930words.txt (one word per line as 24 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: Benjamin Meadows (@TheBenMeadows), pull request #1357 (open) (1928 words, https://github.com/elder-plinius/V3R1T4S/pull/1357) was the start code of an iterated local search
over the whole space of weight-5 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 1928 -> 1930. The object
shares 1713 of its 1930 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
1,861,485 pairs (with the full distance histogram), confirms the same by a second route (no 4-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(24,4,5) = A(24,4,19) | 1926 | 2011 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |
| V3R1T4S pull request #1357 (open), Benjamin Meadows | A(24,4,5) | 1928 | | https://github.com/elder-plinius/V3R1T4S/pull/1357 | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 1928. The d=4 table lists no upper bound; the Johnson bound is 2011.
- Only A(24,4,5) (and its complement cell A(24,4,19)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- Benjamin Meadows (@TheBenMeadows): the 1928-word code the search started from (https://github.com/elder-plinius/V3R1T4S/pull/1357).
- Lower bound in the table: Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
