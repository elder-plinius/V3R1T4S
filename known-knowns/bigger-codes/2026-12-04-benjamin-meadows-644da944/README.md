# constant-weight-codes: A(25,4,6) >= 7891

## What

The file object/A-25-4-6-7891words.txt (sha256 644da944...) is a list of 7891 distinct binary words of length 25, each of weight 6, with minimum Hamming distance 4 (so also A(25,4,19) at least 7891 by complement), which exceeds the lower bound 7800 of the A(25,4,6) cell as recorded in RECORD.md from the table fetched at 2026-12-04T13:38:53Z and does not exceed the Johnson bound 8379.

In numbers: 7891 binary words of length 25 and weight 6 with minimum Hamming distance 4, against the table's lower bound 7800, a margin of 91 words (no upper bound is printed in the d = 4 section of the table; the Johnson bound is 8379). This package contains one object only: object/A-25-4-6-7891words.txt (one word per line as 25 characters 0/1, after a one-line comment starting with `#` that the search program wrote).

The construction, in words: one run of a guided exchange walk, started from the 7800-word code Brouwer hosts for A(25,4,6) (https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H, label Ad, credited in the table to Peter Adel). The walk keeps a valid code at every step: it samples words that differ from a current word in one 1 moved to a 0 position, inserts one that is at distance 2 from only one current word (occasionally two or three) after removing those words, makes the removed words tabu for a while, and adds back every word that has become free. It reached 7891 words after 1696699 iterations (231 s of one core). These exchanges change words, so the final code shares 6454 of its 7891 words with the start code. The search is deterministic given its random seeds and the recorded start seconds: how-we-built-it/rebuild.sh downloads the published start data, replays the run (1696699 iterations, about 231 CPU seconds in the original) and reproduces the object file byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 31129995 pairs, and compares the size with the bounds; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from published data: `sh how-we-built-it/rebuild.sh` (curl, Python 3 and GCC with libstdc++; one core, about the original 231 s). Details: RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(25,4,6) = A(25,4,19) | 7800 | not printed (Johnson bound 8379) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-04T13:38:53Z |

The table's lower bound 7800 carries label Ad: Peter Adel, email 2026-11-09 with 13 new codes. Peter Rafat Adel Iskandar, arXiv:2611.24958 (Table 1), gives 7800 for this cell, the table's current lower bound. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The Johnson bound is 8379.
- Only A(25,4,6) (and its complement cell A(25,4,19)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of the code hosted for the cell (https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H), which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted start code).
- Peter Adel (Peter Rafat Adel Iskandar, arXiv:2611.24958): the 7800-word code for A(25,4,6) that the search started from (email to A. E. Brouwer of 2026-11-09, as credited in the table with label Ad).
- The search program is the contributor's own; its moves are ordinary local-search exchanges for an independent set in the graph of words at distance 2, and no published method is claimed to be followed exactly.
- William Echols, arXiv:2608.13906, and Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
