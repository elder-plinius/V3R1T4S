# constant-weight-codes: A(22,4,7) >= 8348

## What

The file object/A-22-4-7-8348words.txt (sha256 f9d3e411...) is a list of 8348 distinct binary words of length 22, each of weight 7, with minimum Hamming distance 4 (so also A(22,4,15) at least 8348 by complement), which exceeds the lower bound 8338 of the A(22,4,7) cell as recorded in RECORD.md from the table fetched at 2026-12-04T13:38:53Z and does not exceed the Johnson bound 10032.

In numbers: 8348 binary words of length 22 and weight 7 with minimum Hamming distance 4, against the table's lower bound 8338, a margin of 10 words (no upper bound is printed in the d = 4 section of the table; the Johnson bound is 10032). This package contains one object only: object/A-22-4-7-8348words.txt (one word per line as 22 characters 0/1, after a one-line comment starting with `#` that the search program wrote).

The construction, in words: three stages. (1) A partition product of 8338 words (the size of the table's bound, label p), built from four partition files Brouwer hosts (https://aeb.win.tue.nl/codes/partitions/, length 22 = 10 + 12). (2) An iterated local search (remove 8 to 40 random words, refill greedily over all weight-7 words in a shuffled order, keep the result if not smaller) reached 8347 words after 5773 iterations. (3) A fixed-size search at 8348 words (start from the 8347 words plus one random word; repeatedly replace a word that has a neighbour at distance 2 by a free word with the fewest such neighbours, with tabu lists) removed the last conflict after 9402 iterations. The final code shares 8060 of its 8348 words with the 8338-word start code and 8090 with the 8347-word code of stage 2. The search is deterministic given its random seeds and the recorded start seconds: how-we-built-it/rebuild.sh downloads the published start data, replays the runs of stages 2 and 3 (about 80 s and 2 s of one core) and reproduces the object file byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 34840378 pairs, and compares the size with the bounds; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from published data: `sh how-we-built-it/rebuild.sh` (curl, Python 3 and GCC with libstdc++; one core, under two minutes). Details: RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Thu, 03 Dec 2026 01:01:20 GMT) | A(22,4,7) = A(22,4,15) | 8338 | not printed (Johnson bound 10032) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-04T13:38:53Z |

The table's lower bound 8338 carries label p: using partitions, see [BSSS] (A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, IEEE Trans. Inform. Theory 36 (1990) 1334-1380). Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The Johnson bound is 10032.
- Only A(22,4,7) (and its complement cell A(22,4,15)). Each cell has its own package.
- Not a new construction method: the code is a local-search improvement of a partition-product code built by the construction behind the table's label p, which is credited below.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against).
- A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, A new table of constant weight codes, IEEE Trans. Inform. Theory 36 (1990) 1334-1380 ([BSSS]), and A. E. Brouwer and T. Etzion, Some new distance-4 constant weight codes, Advances in Mathematics of Communications 5 (2011) 417-424: the partition-product construction behind the table's lower bound and the start code.
- A. E. Brouwer: the partition files at https://aeb.win.tue.nl/codes/partitions/ used for the start code.
- The search programs are the contributor's own; their moves are ordinary local-search moves for an independent set in the graph of words at distance 2, and no published method is claimed to be followed exactly.
- William Echols, arXiv:2608.13906, and Christian Lysenstøen, arXiv:2607.19550: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
