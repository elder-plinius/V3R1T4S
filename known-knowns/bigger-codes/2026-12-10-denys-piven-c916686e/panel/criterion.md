# CRITERION verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:14:14 UTC 2026

## 1. Criterion clauses

The bank criterion split into clauses, for this package (n = 49, d = 6, w = 6, claimed M = 10136):

- C1 explicit list of M vectors: object/A-49-6-6-10136words.txt, one word per line.
- C2 the M vectors are distinct.
- C3 every vector has length n = 49.
- C4 every vector has Hamming weight exactly w = 6.
- C5 all pairwise distances >= d = 6, and d is even.
- C6 M is strictly greater than the live lower bound of the cell A(49,6,6) and of its mirror A(49,6,43).
- C7 M is strictly greater than any value for this cell in arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper.
- C8 M does not exceed the upper bound of the cell.

## 2. Own checker output

My own checker, written for this review: C, uint64_t words, __builtin_popcountll, compiled with `cc -O3`, all pairs (i < j), no sampling. It reads the object file, skips the `#` header line, requires every other line to have exactly 49 characters (0/1 format), to use only the legal alphabet, (positions format: position < n, no repeated position within a word), to give weight exactly 6, then sorts the words to count duplicates, then computes the full distance histogram over all pairs.

```
sha256 of object file: c916686efdab93d29c8eabe44cf7e619f7521483200bea4f4ddc8196604e8854
format: 0/1, 49 characters per line, character i = coordinate i
header lines: 1 (description starting with #), bad lines: 0, words: 10136, file lines: 10137
duplicates: 0
distance histogram over all 51364180 pairs: 6: 1036294, 8: 6700424, 10: 21302736, 12: 22324726
pairs 51364180  min_distance 6  odd_distances 0
```

- C1: 10136 words listed. C2: 0 duplicates. C3: all lines parse to coordinates < 49 (49 characters each). C4: every word has weight exactly 6. C5: minimum distance 6, no odd distance, no distance below 6; d = 6 is even.
- The pair count 51364180 equals M(M-1)/2 for M = 10136, which confirms that every pair was visited.
- The header line states "minimum distance 6" and "character i = coordinate i"; both agree with the checker output.

## 3. Live table

- Fetched once with plain `curl -s https://aeb.win.tue.nl/codes/Andw.html` at 2026-12-10T22:08:47Z; HTTP 200, 132336 bytes, sha256 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed; header Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161" (a later HEAD request showed the same Last-Modified and ETag).
- The cell is in the page's list for longer codes under h3 "Values of A(n,6,6)" (a table alternating rows of lengths and rows of values), line 1392 of the fetched page:

```
<td><a href="cwc/d6/a49.6.6.10135H">10135</a><sup>Piv</sup>-13793</td>
```

- Live lower bound 10135 (label Piv). M = 10136 > 10135: margin 1.
- The cell prints an upper bound, 13793 (`10135<sup>Piv</sup>-13793`). My own Johnson-type recursion A(n,6,w) <= floor(n/w * A(n-1,6,w-1)) from A(m,6,3) = floor(m/3) also gives 13793, so the printed value is consistent; M = 10136 is below it.
- The string "a49.6.6" occurs once in the page: the cell above. There is no second occurrence of the cell in the page.
- Mirror cell A(49,6,43): the page has no link or cell for it (a grep of the fetched page for the mirror cell's code-file name found no match). Nothing larger than 10135 is tabulated for it, so C6 holds for the mirror by absence; the mirror cell is the complement of this cell and the package claims it only by complement.
- Comparison with RECORD.md: RECORD.md states fetch time 2026-12-10T21:29:22Z, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161", Content-Length 132336, sha256 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed, line 1392, cell string and bounds 10135-13793. All of this matches what I fetched (my page is byte-identical by sha256, so the table had not changed between the claimant's fetch and mine).
- Hosted start code a49.6.6.10135H (fetched by me): `$BASE=16` line and 10135 hex words, all of weight 6 within 49 bits. The object shares 9850 of its 10136 words with it, computed by me by set comparison; this equals the README's claim "9850". 10135 equals the table's lower bound 10135, so the start code is the table's code, and the object exceeds it by 1.

## 4. arXiv values

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"): abstract page and HTML text read. Its Table 1 has 124 rows (I parsed all 124), with d in {6, 8, 10, 12, 14}; there are no d = 4 rows, and the only A(n,6,6) rows are n = 30, 34, 35. No row for A(49,6,6). Value for this cell in the paper: none.
- arXiv:2607.19550 (Lysenstoen): abstract and HTML text read. It treats A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only. Value for this cell: none.
- Newer papers found via the arXiv search API (queries on "constant weight codes" and "constant-weight", newest first, 10 results each) and checked by HTML text search for this cell: 2611.24958 (thirteen improved cells, e.g. A(55,4,5) and A(62,4,5), none of them A(49,6,6)), 2610.24025 (A(n,6,w) with n <= 29), 2612.10234 (asymptotic extremal structure, no table of cells). No value for A(49,6,6) in any of them.
- Coverage statement: the three-paper check is by reading the full HTML text of each. The search for newer papers is not exhaustive (API title/abstract search, newest 10 per query; most recent paper seen dated 2026-12-07). I found no arXiv value for this cell. A paper giving a value >= 10136 for this cell was not found.

## 5. Statements in the package

- README "## What": "a list of 10136 distinct binary words of length 49, each of weight 6, with minimum Hamming distance 6 ... which exceeds the lower bound 10135 and does not exceed the upper bound 13793 of the A(49,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-10T21:29:22Z". Every element is confirmed by my checker and by the live table (identical page). It is time-stamped to the claimant's fetch, which matches my fetch byte for byte, and it does not claim optimality, novelty beyond the table, or acceptance by the table maintainer. The complement statement ("also A(49,6,43) at least 10136") is true by complementing every word, and is labelled as a consequence. The sentence is exactly as strong as the evidence.
- "In numbers: ... a margin of 1 word": correct (10136 - 10135).
- sha256 prefix: README says "c916686e..."; the file's sha256 begins c916686e. Correct. INDEX.csv: target_id constant-weight-codes; cell A(49;6;6); value 10136; table_value 10135; table_fetched_utc 2026-12-10T21:29:22Z; file path; sha256 full c916686efdab93d29c8eabe44cf7e619f7521483200bea4f4ddc8196604e8854. All fields match the object, the file name and RECORD.md.
- Shared words: README claims 9850 shared with the start code; I computed 9850.
- "Compared to" table: the table row (10135, upper bound 13793, Last-Modified, fetch time) matches. The row for V3R1T4S pull request #1406 is described as the claimant's earlier package with value 10135: the public pull request is open and its title is "[claim] constant-weight-codes: A(49,6,6) >= 10135 (table 10134)", consistent. The row for the claimant's site: 10136 (same 10136 words: the site copy of the code, taken from the repository file, has exactly the object's words; checked by set comparison).
- Labels and names: "Piv" is described on the page as Denys Piven (email 2026-12-10 with 28 codes); the README says the same. The statement that the table's code is the claimant's own is stated openly in the README ("That code is our own earlier one") and in Credits. The earlier table value (10134) in Credits matches the PR title.
- "Not claimed" list: not optimal (true), only this cell and its complement (true), no new method (true), not reproducible byte for byte (plausible; the search is wall-clock limited; not checked by me), not yet in the table (true at my fetch: the live cell still shows 10135). No overstatement found.
- Description of the checker: the README says the Python checker checks the sha256, length, alphabet, weight, distinctness and the Hamming distance of all 51364180 pairs, plus a second route ("no 4-subset of ones occurs in two words") and three planted bugs. The pair count 51364180 is right (matches mine). The histogram given in RUN_IT_YOURSELF.md, {6: 1036294, 8: 6700424, 10: 21302736, 12: 22324726}, equals mine. Not run: planted bugs and the "about N seconds" timings.
- Construction paragraph: iterated local search from the table's code, sizes 10135 -> 10136, slices of 300 s on a laptop, no symmetry claimed. The size path and the 300 s slices are consistent with the progress log in how-we-built-it/logs, which I did not audit; the final size and the shared-word count are verified by me. The criterion does not depend on the construction.
- Credits: the 'Dilker' predecessor value matches the earlier table value in the PR title (10134); other credits (Andrade-Resende-Werneck moves, Masoud's candidate-bucket idea) not checkable by me and not criterion-relevant.
- Files: package folder contains README.md, INDEX.csv, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, object/, the-record-we-beat/, verify-it-yourself/, how-we-built-it/. One object only, as the README says.

## Clause-by-clause result

| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 10136 lines of words in object file after one `#` header; sha256 c916686efdab93d2... |
| C2 distinct | yes | 0 duplicates after sorting 10136 words |
| C3 length 49 | yes | all lines parse to 49 characters of 0/1 |
| C4 weight 6 | yes | every word has weight exactly 6 (checked per word) |
| C5 distance >= 6, d even | yes | all 51364180 pairs checked, min distance 6, histogram 6: 1036294, 8: 6700424, 10: 21302736, 12: 22324726, no odd distance; 6 is even |
| C6 M > live lower bound and mirror | yes | M = 10136 > 10135 (live cell, Piv, fetched 2026-12-10T22:08:47Z, sha256 8897f688...); mirror A(49,6,43) not tabulated |
| C7 M > arXiv values | yes (coverage limited) | no value for this cell in 2608.13906 (124 rows parsed), 2607.19550, or the newer papers read; search for newer papers not exhaustive |
| C8 M <= upper bound | yes | 10136 <= 13793 (tabulated, printed in the cell) |

pass: true
