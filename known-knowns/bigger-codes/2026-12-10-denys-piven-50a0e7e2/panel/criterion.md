# CRITERION verdict: constant-weight-codes, cell A(57,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:14:14 UTC 2026

## 1. Criterion clauses

The bank criterion split into clauses, for this package (n = 57, d = 4, w = 5, claimed M = 75729):

- C1 explicit list of M vectors: object/A-57-4-5-75729words.txt, one word per line.
- C2 the M vectors are distinct.
- C3 every vector has length n = 57.
- C4 every vector has Hamming weight exactly w = 5.
- C5 all pairwise distances >= d = 4, and d is even.
- C6 M is strictly greater than the live lower bound of the cell A(57,4,5) and of its mirror A(57,4,52).
- C7 M is strictly greater than any value for this cell in arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper.
- C8 M does not exceed the upper bound of the cell.

## 2. Own checker output

My own checker, written for this review: C, uint64_t words, __builtin_popcountll, compiled with `cc -O3`, all pairs (i < j), no sampling. It reads the object file, skips the `#` header line, requires every other line to have exactly 5 characters (positions format), to use only the legal alphabet, (positions format: position < n, no repeated position within a word), to give weight exactly 5, then sorts the words to count duplicates, then computes the full distance histogram over all pairs.

```
sha256 of object file: 50a0e7e2ceb005bea1b7a42ac7c919d152a25a11f447adef51f10ad40f7221b2
format: positions, 5 characters per line, ones in strictly increasing order (confirmed), alphabet 0-9 A-Z a-z + /
header lines: 1 (description starting with #), bad lines: 0, words: 75729, file lines: 75730
duplicates: 0
distance histogram over all 2867402856 pairs: 4: 9438231, 6: 151097432, 8: 927361589, 10: 1779505604
pairs 2867402856  min_distance 4  odd_distances 0
```

- C1: 75729 words listed. C2: 0 duplicates. C3: all lines parse to coordinates < 57. C4: every word has weight exactly 5. C5: minimum distance 4, no odd distance, no distance below 4; d = 4 is even.
- The pair count 2867402856 equals M(M-1)/2 for M = 75729, which confirms that every pair was visited.
- The header line states "minimum distance 4" and positions in increasing order; both agree with the checker output.

## 3. Live table

- Fetched once with plain `curl -s https://aeb.win.tue.nl/codes/Andw.html` at 2026-12-10T22:08:47Z; HTTP 200, 132336 bytes, sha256 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed; header Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161" (a later HEAD request showed the same Last-Modified and ETag).
- The cell is in the page's list for longer codes under h3 "Bounds on A(n,4,5)" (marked "Lower bounds only"; a table alternating rows of lengths and rows of values), line 890 of the fetched page:

```
<td><a href="cwc/d4/a57.4.5.75727H">75727</a><sup>Piv</sup></td>
```

- Live lower bound 75727 (label Piv). M = 75729 > 75727: margin 2.
- The list is marked "Lower bounds only" and prints no upper bound. The package uses the Johnson bound 79002 and derives it in RECORD.md: A(54,4,2) = 27, A(55,4,3) <= 495, A(56,4,4) <= 6930, A(57,4,5) <= 79002. I recomputed the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2) myself and got 79002 for n = 57. It is NOT a tabulated value; it is a derived valid upper bound, and M = 75729 is below it.
- The string "a57.4.5" occurs once in the page: the cell above. There is no second occurrence of the cell in the page.
- Mirror cell A(57,4,52): the page has no link or cell for it (a grep of the fetched page for the mirror cell's code-file name found no match). Nothing larger than 75727 is tabulated for it, so C6 holds for the mirror by absence; the mirror cell is the complement of this cell and the package claims it only by complement.
- Comparison with RECORD.md: RECORD.md states fetch time 2026-12-10T21:29:22Z, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161", Content-Length 132336, sha256 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed, line 890, cell string and bounds 75727 (upper bound Johnson 79002). All of this matches what I fetched (my page is byte-identical by sha256, so the table had not changed between the claimant's fetch and mine).
- Hosted start code a57.4.5.75727H (fetched by me): `$BASE=16` line and 75727 hex words, all of weight 5 within 57 bits. The object shares 74962 of its 75729 words with it, computed by me by set comparison; this equals the README's claim "74962". 75727 equals the table's lower bound 75727, so the start code is the table's code, and the object exceeds it by 2.

## 4. arXiv values

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"): abstract page and HTML text read. Its Table 1 has 124 rows (I parsed all 124), with d in {6, 8, 10, 12, 14}; there are no d = 4 rows, and the only A(n,6,6) rows are n = 30, 34, 35. No row for A(57,4,5). Value for this cell in the paper: none.
- arXiv:2607.19550 (Lysenstoen): abstract and HTML text read. It treats A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only. Value for this cell: none.
- Newer papers found via the arXiv search API (queries on "constant weight codes" and "constant-weight", newest first, 10 results each) and checked by HTML text search for this cell: 2611.24958 (thirteen improved cells, e.g. A(55,4,5) and A(62,4,5), none of them A(57,4,5)), 2610.24025 (A(n,6,w) with n <= 29), 2612.10234 (asymptotic extremal structure, no table of cells). No value for A(57,4,5) in any of them.
- Coverage statement: the three-paper check is by reading the full HTML text of each. The search for newer papers is not exhaustive (API title/abstract search, newest 10 per query; most recent paper seen dated 2026-12-07). I found no arXiv value for this cell. A paper giving a value >= 75729 for this cell was not found.

## 5. Statements in the package

- README "## What": "a list of 75729 distinct binary words of length 57, each of weight 5, with minimum Hamming distance 4 ... which exceeds the lower bound 75727 and does not exceed the Johnson bound 79002 of the A(57,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-10T21:29:22Z". Every element is confirmed by my checker and by the live table (identical page). It is time-stamped to the claimant's fetch, which matches my fetch byte for byte, and it does not claim optimality, novelty beyond the table, or acceptance by the table maintainer. The complement statement ("also A(57,4,52) at least 75729") is true by complementing every word, and is labelled as a consequence. The sentence is exactly as strong as the evidence.
- "In numbers: ... a margin of 2 words": correct (75729 - 75727).
- sha256 prefix: README says "50a0e7e2..."; the file's sha256 begins 50a0e7e2. Correct. INDEX.csv: target_id constant-weight-codes; cell A(57;4;5); value 75729; table_value 75727; table_fetched_utc 2026-12-10T21:29:22Z; file path; sha256 full 50a0e7e2ceb005bea1b7a42ac7c919d152a25a11f447adef51f10ad40f7221b2. All fields match the object, the file name and RECORD.md.
- Shared words: README claims 74962 shared with the start code; I computed 74962.
- "Compared to" table: the table row (75727, Johnson 79002, Last-Modified, fetch time) matches. The row for V3R1T4S pull request #1410 is described as the claimant's earlier package with value 75726: the public pull request is open and its title is "[claim] constant-weight-codes: A(57,4,5) >= 75726 (table 75700)", consistent. The row for the claimant's site: 75728 (earlier code; the site lists 75728 for this cell, which is what the README says).
- Labels and names: "Piv" is described on the page as Denys Piven (email 2026-12-10 with 28 codes); the README says the same. The statement that the table's code is the claimant's own is stated openly in the README ("That code is our own earlier one") and in Credits. The earlier table value (75700) in Credits matches the PR title.
- "Not claimed" list: not optimal (true), only this cell and its complement (true), no new method (true), not reproducible byte for byte (plausible; the search is wall-clock limited; not checked by me), not yet in the table (true at my fetch: the live cell still shows 75727). No overstatement found.
- Description of the checker: the README says the Python checker checks the sha256, length, alphabet, weight, distinctness and the minimum distance by neighbour lookup (for every word, every weight-5 word at distance below 4 from it is generated and looked up in the code) instead of all pairs because of the pair count of 2867402856, plus a second route ("no 4-subset of ones occurs in two words") and three planted bugs. The pair count 2867402856 is right (matches mine). For d = 4 and weight 5 a distance below 4 means distance 2, so the neighbour-lookup route is a complete test of the minimum distance; this is equivalent to all pairs and it is described honestly as not being an all-pairs run. I did not run the package checker itself (it is the reproduce role); I only read its description. Not run: planted bugs and the "about N seconds" timings.
- Construction paragraph: iterated local search from the table's code, sizes 75727 -> 75728 -> 75729, slices of 300 s on a laptop, no symmetry claimed. The size path and the 300 s slices are consistent with the progress log in how-we-built-it/logs, which I did not audit; the final size and the shared-word count are verified by me. The criterion does not depend on the construction.
- Credits: the 'Dilker' predecessor value matches the earlier table value in the PR title (75700); other credits (Andrade-Resende-Werneck moves, Masoud's candidate-bucket idea) not checkable by me and not criterion-relevant.
- Files: package folder contains README.md, INDEX.csv, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, object/, the-record-we-beat/, verify-it-yourself/, how-we-built-it/. One object only, as the README says.

## Clause-by-clause result

| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 75729 lines of words in object file after one `#` header; sha256 50a0e7e2ceb005be... |
| C2 distinct | yes | 0 duplicates after sorting 75729 words |
| C3 length 57 | yes | all positions < 57, so every word fits in 57 coordinates |
| C4 weight 5 | yes | every word has weight exactly 5 (checked per word) |
| C5 distance >= 4, d even | yes | all 2867402856 pairs checked, min distance 4, histogram 4: 9438231, 6: 151097432, 8: 927361589, 10: 1779505604, no odd distance; 4 is even |
| C6 M > live lower bound and mirror | yes | M = 75729 > 75727 (live cell, Piv, fetched 2026-12-10T22:08:47Z, sha256 8897f688...); mirror A(57,4,52) not tabulated |
| C7 M > arXiv values | yes (coverage limited) | no value for this cell in 2608.13906 (124 rows parsed), 2607.19550, or the newer papers read; search for newer papers not exhaustive |
| C8 M <= upper bound | yes | 75729 <= 79002 (Johnson bound, derived and re-derived; not a tabulated value) |

pass: true
