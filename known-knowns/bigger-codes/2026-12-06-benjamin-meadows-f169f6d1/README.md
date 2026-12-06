# constant-weight-codes: A(22,4,8) >= 16545

## What

The file object/A-22-4-8-16545words.txt (sha256 f169f6d1...) is a list of 16545 distinct binary words of length 22, each of weight 8, with minimum Hamming distance 4 (so also A(22,4,14) at least 16545 by complement), which exceeds the lower bound 16527 of the A(22,4,8) cell as recorded in the-record-we-beat/RECORD.md from the table fetched at 2026-12-06T13:54:15Z and does not exceed the Johnson bound 20674.

In numbers: 16545 binary words of length 22 and weight 8 with minimum Hamming distance 4, against the table's lower bound 16527, a margin of 18 words (no upper bound is printed in the d = 4 section of the table; the Johnson bound is 20674). This package contains one object only: object/A-22-4-8-16545words.txt (one word per line as 22 characters 0/1, after a one-line comment starting with `#` that the program that wrote it added).

The construction, in words: three stages. (1) A partition product of 16527 words (the size of the table's bound, label p), built from five partition files Brouwer hosts (https://aeb.win.tue.nl/codes/partitions/, length 22 = 10 + 12) and round-robin 1-factorizations of K10 and K12. (2) A fixed-size search at 16529 words (start from the 16527 words plus two random words; repeatedly replace a word that has a neighbour at distance 2 by a free word with the fewest such neighbours, with tabu lists, perturbations and restores) removed the last conflict after 84294 iterations (7.4 s of one core). (3) The same search at 16545 words from that code removed the last conflict after 329047 iterations (17.2 s). The final code shares 15251 of its 16545 words with the 16527-word start code and 15246 with the 16529-word code of stage 2. The search is deterministic given its random seeds and the recorded start seconds: how-we-built-it/rebuild.sh downloads the published start data, replays every stage and reproduces the object file byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 136860240 pairs, and compares the size with the bounds; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from published data: `sh how-we-built-it/rebuild.sh` (curl, Python 3 and GCC with libstdc++; one core; under a minute (15 s in the replay recorded in verify-it-yourself/RECEIPTS.md)). Details: RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sun, 06 Dec 2026 10:58:03 GMT) | A(22,4,8) = A(22,4,14) | 16527 | not printed (Johnson bound 20674) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-06T13:54:15Z |

The table's lower bound 16527 carries label p: using partitions, see [BSSS] (A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, IEEE Trans. Inform. Theory 36 (1990) 1334-1380). Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell; arXiv:2611.24958 (Peter Rafat Adel Iskandar) lists none either. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The Johnson bound is 20674.
- Only A(22,4,8) (and its complement cell A(22,4,14)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a partition-product code built by the construction behind the table's label p, which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, A new table of constant weight codes, IEEE Trans. Inform. Theory 36 (1990) 1334-1380 ([BSSS]), and A. E. Brouwer and T. Etzion, Some new distance-4 constant weight codes, Advances in Mathematics of Communications 5 (2011) 417-424: the partition-product construction behind the table's lower bound and the start code.
- A. E. Brouwer: the partition files part10.4/a.pk, part10.4/d.pk, part12.4/ag.pk, part12.4/ap.pk and part12.6/j.pk at https://aeb.win.tue.nl/codes/partitions/ (Last-Modified dates and sha256 in the-record-we-beat/RECORD.md), used for the start code.
- Casey Lee Race, https://github.com/Calera-Labs/bt011-constant-weight-codes: the original stage-1 run used that repository's 1-factorization builder and `.pk` reader and read two of Brouwer's partition files from its copy of Brouwer's archive (byte-identical to the hosted files). None of its code is in this package; the package script builds the same start code from the files on Brouwer's site.
- The search programs are the contributor's own; their moves are ordinary local-search moves for an independent set in the graph of words at distance 2, and no published method is claimed to be followed exactly.
- William Echols, arXiv:2608.13906, Christian Lysenstøen, arXiv:2607.19550, and Peter Rafat Adel Iskandar, arXiv:2611.24958: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
