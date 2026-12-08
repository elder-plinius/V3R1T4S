# constant-weight-codes: A(28,8,10) >= 2177

## What

The file object/A-28-8-10-2177words.txt (sha256 5f115443...) is a list of 2177 distinct binary words of length 28, each of weight 10, with minimum Hamming distance 8 (so also A(28,8,18) at least 2177 by complement), which exceeds the lower bound 2167 and does not exceed the upper bound 7016 of the A(28,8,10) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z, and exceeds the value 2175 in V3R1T4S pull request #1346 (open).

In numbers: 2177 binary words of length 28 and weight 10 with minimum Hamming distance 8, against the table's
lower bound 2167 and the larger public value 2175, a margin of 2 words. This package contains one object only:
object/A-28-8-10-2177words.txt (one word per line as 28 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: Benjamin Meadows (@TheBenMeadows), pull request #1346 (open) (2175 words, https://github.com/elder-plinius/V3R1T4S/pull/1346) was the start code of an iterated local search
over the whole space of weight-10 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 2175 -> 2176 -> 2177. The object
shares 1953 of its 2177 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
2,368,576 pairs (with the full distance histogram), confirms the same by a second route (no 7-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(28,8,10) = A(28,8,18) | 2167 | 7016 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |
| V3R1T4S pull request #1346 (open), Benjamin Meadows | A(28,8,10) | 2175 | | https://github.com/elder-plinius/V3R1T4S/pull/1346 | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 2175. The upper bound is 7016.
- Only A(28,8,10) (and its complement cell A(28,8,18)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- Benjamin Meadows (@TheBenMeadows): the 2175-word code the search started from (https://github.com/elder-plinius/V3R1T4S/pull/1346).
- Lower bound in the table: Sma: Basma Smart (Iraq), with Claude (Anthropic), email 2026-11-24 with 21 new codes.
- Upper bound in the table: S: S(2,5,41), S(2,5,45), S(2,5,61), S(2,5,65).
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
