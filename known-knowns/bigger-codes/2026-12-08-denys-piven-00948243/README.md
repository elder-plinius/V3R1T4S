# constant-weight-codes: A(25,6,11) >= 8761

## What

The file object/A-25-6-11-8761words.txt (sha256 00948243...) is a list of 8761 distinct binary words of length 25, each of weight 11, with minimum Hamming distance 6 (so also A(25,6,14) at least 8761 by complement), which exceeds the lower bound 8733 and does not exceed the upper bound 24630 of the A(25,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z, and exceeds the value 8734 in V3R1T4S pull request #567 (open).

In numbers: 8761 binary words of length 25 and weight 11 with minimum Hamming distance 6, against the table's
lower bound 8733 and the larger public value 8734, a margin of 27 words. This package contains one object only:
object/A-25-6-11-8761words.txt (one word per line as 25 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: DrZuzzjen (@DrZuzzjen), pull request #567 (open) (8734 words, https://github.com/elder-plinius/V3R1T4S/pull/567) was the start code of an iterated local search
over the whole space of weight-11 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 8734 -> 8741 -> 8747 -> 8760 -> 8761. The object
shares 8065 of its 8761 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
38,373,180 pairs (with the full distance histogram), confirms the same by a second route (no 9-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(25,6,11) = A(25,6,14) | 8733 | 24630 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |
| V3R1T4S pull request #567 (open), DrZuzzjen | A(25,6,11) | 8734 | | https://github.com/elder-plinius/V3R1T4S/pull/567 | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 8734. The upper bound is 24630.
- Only A(25,6,11) (and its complement cell A(25,6,14)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- DrZuzzjen (@DrZuzzjen): the 8734-word code the search started from (https://github.com/elder-plinius/V3R1T4S/pull/567).
- Lower bound in the table: Jiang Chang (label Cha in Brouwer's reference list), for the 8733 lower bound.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
