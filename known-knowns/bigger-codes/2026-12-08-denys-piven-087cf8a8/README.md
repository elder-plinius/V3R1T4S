# constant-weight-codes: A(23,6,11) >= 3650

## What

The file object/A-23-6-11-3650words.txt (sha256 087cf8a8...) is a list of 3650 distinct binary words of length 23, each of weight 11, with minimum Hamming distance 6 (so also A(23,6,12) at least 3650 by complement), which exceeds the lower bound 3649 and does not exceed the upper bound 7953 of the A(23,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z.

In numbers: 3650 binary words of length 23 and weight 11 with minimum Hamming distance 6, against the table's
lower bound 3649, a margin of 1 word. This package contains one object only:
object/A-23-6-11-3650words.txt (one word per line as 23 characters 0/1, character i = coordinate i, after a one-line description
starting with `#`).

The construction, in words: the table's record code (label Mi) (3649 words, https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3649H) was the start code of an iterated local search
over the whole space of weight-11 words (moves of Andrade, Resende and Werneck: free insertions, (1,2)-swaps and
forced insertions of words with one or two conflicts, with one conflict counter per word of the space). It ran in
slices of 120-300 seconds within one overnight run over the whole table on one laptop; sizes 3649 -> 3650. The object
shares 3491 of its 3650 words with the start code. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library (3.10 or later for int.bit_count). It checks the object's
sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
6,659,425 pairs (with the full distance histogram), confirms the same by a second route (no 9-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 21:39:50 GMT) | A(23,6,11) = A(23,6,12) | 3649 | 7953 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-08T06:52:24Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the best value we found, 3649. The upper bound is 7953.
- Only A(23,6,11) (and its complement cell A(23,6,12)).
- Not a new construction method: a standard local search for independent sets, started from the code credited below.
- Not reproducible byte for byte: the search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Lower bound in the table (3649, the start code): Moshe Milshtein's code, label Mi, from his 2026 emails to Brouwer with d=6 codes. The reference entry in full: "Mi: Moshe Milshtein, A new binary (17,4,5) constant weight code, Cryptography and Communications 15 (2023) 443–453, shows A(17,4,5) ≥ 444. Email 2026-10-23, shows A(20,6,8) ≥ 597. Email 2026-10-31, shows A(24,6,12) ≥ 5617, recovering the last "lost code". Email 2026-11-19 with five more codes with d=6, n=21,22. Email 2026-12-02 with four more codes with d=6, n=23,24."
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*, J. Heuristics 18 (2012): the moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
