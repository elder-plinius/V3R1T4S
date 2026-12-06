# constant-weight-codes: A(24,4,5) >= 1928

## What

The file object/A-24-4-5-1928words.txt (sha256 16fb39ef...) is a list of 1928 distinct binary words of length 24, each of weight 5, with minimum Hamming distance 4 (so also A(24,4,19) at least 1928 by complement), which exceeds the lower bound 1926 of the A(24,4,5) cell as recorded in the-record-we-beat/RECORD.md from the table fetched at 2026-12-06T13:54:15Z and does not exceed the Johnson bound 2011.

In numbers: 1928 binary words of length 24 and weight 5 with minimum Hamming distance 4, against the table's lower bound 1926, a margin of 2 words (no upper bound is printed in the d = 4 section of the table; the Johnson bound is 2011). This package contains one object only: object/A-24-4-5-1928words.txt (one word per line as 24 characters 0/1, after a one-line comment starting with `#` that the program that wrote it added).

The construction, in words: six stages, starting from the 7891-word A(25,4,6) code of the merged claim known-knowns/bigger-codes/2026-12-04-benjamin-meadows-644da944 in this repository (same contributor). (1) That code is rebuilt by its recorded search from the 7800-word code Brouwer hosts for A(25,4,6) (label Ad, Peter Adel). (2) Shortening it at coordinate 18 (keep the words with a 1 there, delete the coordinate) gives 1900 words of length 24 and weight 5. (3) Five exchanges that remove one word and add two give 1905 words. (4) An independent-set walk (add every free word; swap in a word blocked by a single code word; tabu lists) reached 1915 words at its iteration 366. (5) A fixed-size search that holds 1935 words and minimises the number of pairs at distance 2 reached 7 such pairs, all disjoint, at iteration 300088 of its thread 0. (6) Deleting one word of each of these pairs (a minimum vertex cover) leaves 1928 words. The final code shares 1600 of its words with the 1900-word shortened code and 66 with the 1926-word code the table hosts for this cell (decoded with bit i of each hexadecimal value as coordinate i); it was not built from that code. The search is deterministic given its random seeds and the recorded start seconds: how-we-built-it/rebuild.sh downloads the published start data, replays every stage and reproduces the object file byte for byte. No symmetry group is claimed.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python 3 standard library; seconds on a laptop. It checks the object's sha256, the word length, the alphabet, the weight of every word, distinctness and the Hamming distance of all 1857628 pairs, and compares the size with the bounds; then it runs three planted-bug copies (a pair moved to distance 2, a word of the wrong weight, a duplicated word), each of which must be rejected. To rebuild the object from published data: `sh how-we-built-it/rebuild.sh` (curl, Python 3.10 or later and GCC with libstdc++; one core; about six minutes (344 s in the replay recorded in verify-it-yourself/RECEIPTS.md)). Details: RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md.

## Compared to

| source | cell | lower bound | upper bound | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Brouwer's table (Last-Modified Sun, 06 Dec 2026 10:58:03 GMT) | A(24,4,5) = A(24,4,19) | 1926 | not printed (Johnson bound 2011) | https://aeb.win.tue.nl/codes/Andw.html | 2026-12-06T13:54:15Z |

The table's lower bound 1926 carries label Mea: Benjamin Meadows, the contributor of this claim: his 1926-word code, sent to A. E. Brouwer by email on 2026-11-28 and hosted as https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1926H; the table's reference list entry for Mea cites his emails of 2026-11-26, 2026-11-27, 2026-11-28 and 2026-12-01. Echols (arXiv:2608.13906) and Lysenstoen (arXiv:2607.19550) list no value for this cell; arXiv:2611.24958 (Peter Rafat Adel Iskandar) lists none either. Details, including the page's sha256 and the extracted cell: the-record-we-beat/RECORD.md.

## Not claimed

- Not an optimal code: only a code larger than the table's lower bound. The Johnson bound is 2011.
- Only A(24,4,5) (and its complement cell A(24,4,19)). Each cell has its own package.
- Not a new construction method: the code comes from shortening an A(25,4,6) code (a local-search improvement of the code Brouwer hosts for A(25,4,6), credited below) followed by local search.
- Maximality of the code was not checked.
- The code was not yet in Brouwer's table at the fetch above; it is to be sent to A. E. Brouwer after this claim is filed.

## Credits

- A. E. Brouwer, table of bounds on binary constant-weight codes: https://aeb.win.tue.nl/codes/Andw.html (the cell compared against, and the hosted A(25,4,6) code that stage 1 starts from).
- Peter Adel (Peter Rafat Adel Iskandar, arXiv:2611.24958): the 7800-word code for A(25,4,6) that stage 1 starts from (email to A. E. Brouwer of 2026-11-09, as credited in the table with label Ad; hosted as https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H).
- Benjamin Meadows: the 7891-word A(25,4,6) code of the merged claim known-knowns/bigger-codes/2026-12-04-benjamin-meadows-644da944 (rebuilt here as stage 1), and the 1926-word A(24,4,5) code behind the table's current lower bound (email to A. E. Brouwer of 2026-11-28, label Mea), compared against.
- The search programs are the contributor's own; their moves are ordinary local-search moves for an independent set in the graph of words at distance 2, and no published method is claimed to be followed exactly.
- William Echols, arXiv:2608.13906, Christian Lysenstøen, arXiv:2607.19550, and Peter Rafat Adel Iskandar, arXiv:2611.24958: compared against for this cell.
- Benjamin Meadows (search, checking and packaging).
