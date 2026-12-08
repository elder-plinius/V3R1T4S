# constant-weight-codes: A(26,6,11) >= 12723

## What

The file object/A-26-6-11-12723words.txt (sha256 ef919dfa...) is a list of 12723 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12723 by complement), which exceeds the lower bound 12504 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z, and exceeds the value 12544 in V3R1T4S pull request #1364 (open; to be closed in favour of this package) and the value 12548 in the claimant's constant-weight-codes repository.

In numbers: 12723 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's
lower bound 12504 and the larger public value 12548, a margin of 175 words. This package contains one object only:
object/A-26-6-11-12723words.txt (one word per line as 26 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: our own 12548-word code (descended from the table's 12504-word code by Benjamin Meadows; an earlier 12544-word version is pull request #1364, to be closed in favour of this package) (12548 words, https://github.com/DenysPiven/constant-weight-codes/blob/aa65193/codes/d6/a26.6.11.12548.txt) was the start code of an iterated local search
over the whole space of weight-11 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 12548 -> 12668 -> 12693 -> 12709 -> 12723. The object
shares 9594 of its 12723 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
80,931,003 pairs (with the full distance histogram), confirms the same by a second route (no 9-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(26,6,11) = A(26,6,15) | 12504 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |
| V3R1T4S pull request #1364 (open; to be closed in favour of this package), Denys Piven | A(26,6,11) | 12544 | | https://github.com/elder-plinius/V3R1T4S/pull/1364 | |
| constant-weight-codes repository, Denys Piven | A(26,6,11) | 12548 | | https://github.com/DenysPiven/constant-weight-codes/blob/aa65193/codes/d6/a26.6.11.12548.txt | |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 12548. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- Benjamin Meadows (@TheBenMeadows): the table's 12504-word code (label Mea), from which our 12548-word start code descends.
- Lower bound in the table: Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01).
- Upper bound in the table: Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-19
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
