# constant-weight-codes: A(25,6,11) >= 8905

## What

The file object/A-25-6-11-8905words.txt (sha256 f5f0dc18...) is a list of 8905 distinct binary words of length 25, each of weight 11, with minimum Hamming distance 6 (so A(25,6,14) >= 8905 by complement), which exceeds the lower bound 8867 and does not exceed the upper bound 24630 of the A(25,6,11) cell as recorded in https://aeb.win.tue.nl/codes/Andw.html fetched at 2027-01-01T12:20:06Z (Last-Modified 29 Dec 2026 18:43:25 GMT). It also exceeds every claim on this cell in this repository (the largest being 8894 words, pull request #1624 by Masoud Alipour, an open draft).

In numbers: 8905 words against the table's lower bound 8867 (label Mea: the contributor's own code, also the object of pull request #1567), a margin of 38 words, and 11 words more than the 8894-word claim of pull request #1624. The upper bound is 24630. This package contains one object: object/A-25-6-11-8905words.txt (one word per line as 25 characters 0/1, character i = coordinate i, after a one-line `#` comment).

How it was made, in short (details in how-we-built-it/COMMANDS.md): the search's only code inputs were four earlier codes of the same contributor, its recorded chain starting from an 8882-word code grown by ruin and recreate from the 8867-word code of #1567. An orbit search under an order-25 group of coordinate permutations gave an 8825-word invariant code, which was filled and improved by ruin and recreate to 8902 words; an exact one-orbit refill gave 8904 and an exchange search found a 72-for-71 exchange, giving 8905. No word was taken from the 8892-word or 8894-word codes of pull requests #1612 and #1624: those files were never inputs of the search. The object shares 7613 words with its 8882-word start code, 7638 with the 8867-word code and 7627 with the 8894-word code.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; one run took 6.19 seconds of wall time on a laptop (verify-it-yourself/RECEIPTS.md). It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 39645060 pairs, and compares the size with the table's bounds; then it runs three planted-bug copies (a pair moved to distance 4, a word of the wrong weight, a duplicated word), each of which must be rejected. Details: RUN_IT_YOURSELF.md.

## Compared to

| source | cell | lower bound / value | upper bound | URL | read (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Tue, 29 Dec 2026 18:43:25 GMT) | A(25,6,11) = A(25,6,14) | 8867 | 24630 | https://aeb.win.tue.nl/codes/Andw.html | 2027-01-01T12:14:45Z |
| claim, pull request #1624 (Masoud Alipour, opened 2026-12-28; open draft, not merged) | A(25,6,11) | 8894 | | https://github.com/elder-plinius/V3R1T4S/pull/1624 | 2027-01-01T12:16:37Z |
| claim, pull request #1612 (Masoud Alipour, opened 2026-12-27; closed without merging) | A(25,6,11) | 8892 | | https://github.com/elder-plinius/V3R1T4S/pull/1612 | 2027-01-01T12:16:37Z |
| claim, pull request #1567 (Benjamin Meadows, opened 2026-12-24; open draft, superseded by this claim) | A(25,6,11) | 8867 | | https://github.com/elder-plinius/V3R1T4S/pull/1567 | 2027-01-01T12:16:37Z |

The table's lower bound 8867 is the code of #1567 (the hosted file https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8867H is the same 8867 words). TROPHY_CASE.md lists A(25,6,11) >= 8718. Earlier claims on the cell (#1545, #1371, #567, #437) are closed and smaller. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code; the upper bound is 24630.
- Only A(25,6,11) (and its complement cell A(25,6,14)).
- Not a new method: orbit searches over groups of coordinate permutations, ruin and recreate with a maximum-independent-set re-solve, and exchange searches are known techniques; the programs here are our own implementations.
- No end-to-end replay of the search was run for this package (how-we-built-it/COMMANDS.md).
- Maximality of the object (whether a further word can be added) was not checked.
- The code was not in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is reviewed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- Warren Smith: the 8817-word code the table listed for this cell before 2026-12-28 (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H). It is the start code of pull request #1567, whose 8867-word code and 8125-word invariant code are ancestors of this object; the block structure and the group generators T and L used here were first read from his code.
- Masoud Alipour, pull requests #1612 and #1624 (8892 and 8894 words, grown from the 8867-word code of #1567): the largest claims on this cell before this one. They are compared against here; no word or file of them was an input of this search.
- Denys Piven, pull request #1364 of this repository: ruin and recreate for constant-weight codes, the method that rr.cpp follows in its own implementation.
- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171.
- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012): the swap moves of the independent-set searches.
- Benjamin Meadows, independent researcher (programs, search, checking and packaging).
