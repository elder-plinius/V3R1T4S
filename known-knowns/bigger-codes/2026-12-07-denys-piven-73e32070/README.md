# constant-weight-codes: A(26,6,11) >= 12544

## What

The file object/A-26-6-11-12544words.txt (sha256 73e32070...) is a list of 12544 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12544 by complement), which exceeds the lower bound 12504 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-07T20:27:55Z.

In numbers: 12544 binary words of length 26 and weight 11 with minimum Hamming distance 6, against the table's lower
bound 12504 (Benjamin Meadows, label Mea) and upper bound 42017 (Mounits, Etzion and Litsyn, label Mo), a margin of
40 words. This package contains one object only: object/A-26-6-11-12544words.txt (one word per line as 26
characters 0/1, character i = coordinate i, after a one-line description starting with `#`).

The construction, in words: the hosted 12504-word record code (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H)
is not maximal: the word 001F003F (ones at coordinates 0-5 and 16-20) is at distance at least 6 from all 12504
words, which gives 12505. From there a ruin-and-recreate search climbed to 12544 in two hours on one laptop:
each round removes the code words that match a random coordinate pattern (at most 10-15 % of the code; 569-1429
words in the logged chains), enumerates every weight-11 word compatible with the remaining code, re-solves that region as a maximum
independent set problem with an iterated local search for 10-20 seconds, and keeps the result when it is not
smaller. The final code shares 11817 of its 12544 words with the start code and is maximal: no weight-11 word can be
added. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; about 10 seconds on a laptop. It checks the object's sha256,
the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 78,669,696
pairs (with the full distance histogram), confirms the same by a second route (no 9-subset of ones occurs in two
words), and compares the size with the table's bounds; then it runs three planted-bug copies (a word at distance
2 from another, a word of the wrong weight, a duplicated word), each of which must be rejected. Details:
RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Mon, 07 Dec 2026 13:02:33 GMT) | A(26,6,11) = A(26,6,15) | 12504 | 42017 | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-07T20:27:55Z |
| this repository, TROPHY_CASE.md | A(26,6,11) | 12222 | | known-knowns/bigger-codes/codes/A26_6_11_12222.txt | |

The lower bound 12504 is Benjamin Meadows' code, emailed to the table in 2026-11/12 (earlier claims here: pull
requests #1276, 12335, and #1316, 12504). Details, including the page's sha256 and the extracted cell:
the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The upper bound is 42017.
- Only A(26,6,11) (and its complement cell A(26,6,15)).
- Not a new construction method: ruin and recreate with a standard local search, starting from Benjamin Meadows'
  code, which is credited below.
- Not reproducible byte for byte: the local search stops on wall-clock time (how-we-built-it/COMMANDS.md).
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer.

## Credits

- A. E. Brouwer, table of bounds on binary constant weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell
  compared against, and the hosted start code).
- Benjamin Meadows (@TheBenMeadows): the 12504-word code the search started from
  (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H, label Mea).
- B. Mounits, T. Etzion, S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195: the upper bound 42017.
- D. V. Andrade, M. G. C. Resende, R. F. Werneck, *Fast local search for the maximum independent set problem*,
  J. Heuristics 18 (2012): the swap moves of the local search.
- Denys Piven (@DenysPiven): search, checking and packaging. The search tools are also at
  https://github.com/DenysPiven/constant-weight-codes, with a browsable map of the whole table and of the codes
  that beat it: https://denyspiven.github.io/constant-weight-codes/
