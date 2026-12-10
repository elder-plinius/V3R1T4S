# constant-weight-codes: A(45,8,8) >= 8271

## What

The file object/A-45-8-8-8271words.txt (sha256 cc06835f...) is a list of 8271 distinct binary words of length 45, each of weight 8, with minimum Hamming distance 8 (so also A(45,8,37) at least 8271 by complement), which exceeds the lower bound 8258 and does not exceed the Johnson bound 21285 of the A(45,8,8) cell as recorded in RECORD.md from the table fetched at 2026-12-10T21:29:22Z.

In numbers: 8271 binary words of length 45 and weight 8 with minimum Hamming distance 8, against the table's
lower bound 8258, a margin of 13 words. This package contains one object only:
object/A-45-8-8-8271words.txt (one word per line as 45 characters 0/1, character i = coordinate i, after a one-line description starting
with `#`).

The construction, in words: the table's record code of the neighbouring cell A(46,8,8) (10002 words, label Hu, Guan-Ying Huang:
https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H ) shortened on coordinate 31, the coordinate with the fewest ones (1731 words have a one there): the 8271 words with a zero in
that coordinate, with the coordinate deleted. No search was run; `how-we-built-it/shorten.py` reproduces the object
byte for byte from the hosted file. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`; about 80 seconds on a laptop. Python 3 standard library (3.10 or later for int.bit_count). It checks the
object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all
34,200,585 pairs (with the full distance histogram), confirms the same by a second route (no 5-subset of
ones occurs in two words), and compares the size with the bounds; then it runs three planted-bug copies (a word at
distance 2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 10 Dec 2026 20:15:31 GMT) | A(45,8,8) = A(45,8,37) | 8258 | 21285 (Johnson) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-10T21:29:22Z |

Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound 8258 (label Hu, Guan-Ying Huang). This list of the table gives no upper bound; the Johnson bound is 21285.
- Only A(45,8,8) (and its complement cell A(45,8,37)).
- Not a new construction method and not a search result: one shortening step applied to a published code. Averaging alone already gives 8263.
- The construction is deterministic, but it depends on the hosted file of the A(46,8,8) code staying as it was at packaging time.
- Not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Label Hu in the table (the cell's lower bound and the start code): Guan-Ying Huang, emails 2026-10-20, 2026-11-22, 30 with 32+8+33 new codes.
- Denys Piven (@DenysPiven): the shortening, checking and packaging. Tools and a browsable map of the whole table: https://github.com/DenysPiven/constant-weight-codes, https://denyspiven.github.io/constant-weight-codes/
