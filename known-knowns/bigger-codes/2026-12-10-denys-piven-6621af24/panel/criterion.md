# CRITERION verdict: constant-weight-codes, cell A(63,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:14:14 UTC 2026

## 1. Criterion clauses

The bank criterion split into clauses, for this package (n = 63, d = 4, w = 5, claimed M = 115339):

- C1 explicit list of M vectors: object/A-63-4-5-115339words.txt, one word per line.
- C2 the M vectors are distinct.
- C3 every vector has length n = 63.
- C4 every vector has Hamming weight exactly w = 5.
- C5 all pairwise distances >= d = 4, and d is even.
- C6 M is strictly greater than the live lower bound of the cell A(63,4,5) and of its mirror A(63,4,58).
- C7 M is strictly greater than any value for this cell in arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper.
- C8 M does not exceed the upper bound of the cell.

## 2. Own checker output

My own checker, written for this review: C, uint64_t words, __builtin_popcountll, compiled with `cc -O3`, all pairs (i < j), no sampling. It reads the object file, skips the `#` header line, requires every other line to have exactly 5 characters (positions format), to use only the legal alphabet, (positions format: position < n, no repeated position within a word), to give weight exactly 5, then sorts the words to count duplicates, then computes the full distance histogram over all pairs.

```
sha256 of object file: 6621af24065c148922f710159e26a1feae2591fb1d3290fd732c98b564913979
format: positions, 5 characters per line, ones in strictly increasing order (confirmed), alphabet 0-9 A-Z a-z + /
header lines: 1 (description starting with #), bad lines: 0, words: 115339, file lines: 115340
duplicates: 0
distance histogram over all 6651484791 pairs: 4: 16192773, 6: 291557450, 8: 2008001527, 10: 4335733041
pairs 6651484791  min_distance 4  odd_distances 0
```

- C1: 115339 words listed. C2: 0 duplicates. C3: all lines parse to coordinates < 63. C4: every word has weight exactly 5. C5: minimum distance 4, no odd distance, no distance below 4; d = 4 is even.
- The pair count 6651484791 equals M(M-1)/2 for M = 115339, which confirms that every pair was visited.
- The header line states "minimum distance 4" and positions in increasing order; both agree with the checker output.

## 3. Live table

- Fetched once with plain `curl -s https://aeb.win.tue.nl/codes/Andw.html` at 2026-12-10T22:08:47Z; HTTP 200, 132336 bytes, sha256 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed; header Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161" (a later HEAD request showed the same Last-Modified and ETag).
- The cell is in the page's list for longer codes under h3 "Bounds on A(n,4,5)" (marked "Lower bounds only"; a table alternating rows of lengths and rows of values), line 896 of the fetched page:

```
<td><a href="cwc/d4/a63.4.5.115337H">115337</a><sup>Piv</sup></td>
```

- Live lower bound 115337 (label Piv). M = 115339 > 115337: margin 2.
- The list is marked "Lower bounds only" and prints no upper bound. The package uses the Johnson bound 119133 and derives it in RECORD.md: A(60,4,2) = 30, A(61,4,3) <= 610, A(62,4,4) <= 9455, A(63,4,5) <= 119133. I recomputed the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2) myself and got 119133 for n = 63. It is NOT a tabulated value; it is a derived valid upper bound, and M = 115339 is below it.
- The string "a63.4.5" occurs once in the page: the cell above. There is no second occurrence of the cell in the page.
- Mirror cell A(63,4,58): the page has no link or cell for it (a grep of the fetched page for the mirror cell's code-file name found no match). Nothing larger than 115337 is tabulated for it, so C6 holds for the mirror by absence; the mirror cell is the complement of this cell and the package claims it only by complement.
- Comparison with RECORD.md: RECORD.md states fetch time 2026-12-10T21:29:22Z, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161", Content-Length 132336, sha256 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed, line 896, cell string and bounds 115337 (upper bound Johnson 119133). All of this matches what I fetched (my page is byte-identical by sha256, so the table had not changed between the claimant's fetch and mine).
- Hosted start code a63.4.5.115337H (fetched by me): `$BASE=16` line and 115337 hex words, all of weight 5 within 63 bits. The object shares 114886 of its 115339 words with it, computed by me by set comparison; this equals the README's claim "114886". 115337 equals the table's lower bound 115337, so the start code is the table's code, and the object exceeds it by 2.

## 4. arXiv values

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"): abstract page and HTML text read. Its Table 1 has 124 rows (I parsed all 124), with d in {6, 8, 10, 12, 14}; there are no d = 4 rows, and the only A(n,6,6) rows are n = 30, 34, 35. No row for A(63,4,5). Value for this cell in the paper: none.
- arXiv:2607.19550 (Lysenstoen): abstract and HTML text read. It treats A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only. Value for this cell: none.
- Newer papers found via the arXiv search API (queries on "constant weight codes" and "constant-weight", newest first, 10 results each) and checked by HTML text search for this cell: 2611.24958 (thirteen improved cells, e.g. A(55,4,5) and A(62,4,5), none of them A(63,4,5)), 2610.24025 (A(n,6,w) with n <= 29), 2612.10234 (asymptotic extremal structure, no table of cells). No value for A(63,4,5) in any of them.
- Coverage statement: the three-paper check is by reading the full HTML text of each. The search for newer papers is not exhaustive (API title/abstract search, newest 10 per query; most recent paper seen dated 2026-12-07). I found no arXiv value for this cell. A paper giving a value >= 115339 for this cell was not found.

## 5. Statements in the package

- README "## What": "a list of 115339 distinct binary words of length 63, each of weight 5, with minimum Hamming distance 4 ... which exceeds the lower bound 115337 and does not exceed the Johnson bound 119133 of the A(63,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-10T21:29:22Z". Every element is confirmed by my checker and by the live table (identical page). It is time-stamped to the claimant's fetch, which matches my fetch byte for byte, and it does not claim optimality, novelty beyond the table, or acceptance by the table maintainer. The complement statement ("also A(63,4,58) at least 115339") is true by complementing every word, and is labelled as a consequence. The sentence is exactly as strong as the evidence.
- "In numbers: ... a margin of 2 words": correct (115339 - 115337).
- sha256 prefix: README says "6621af24..."; the file's sha256 begins 6621af24. Correct. INDEX.csv: target_id constant-weight-codes; cell A(63;4;5); value 115339; table_value 115337; table_fetched_utc 2026-12-10T21:29:22Z; file path; sha256 full 6621af24065c148922f710159e26a1feae2591fb1d3290fd732c98b564913979. All fields match the object, the file name and RECORD.md.
- Shared words: README claims 114886 shared with the start code; I computed 114886.
- "Compared to" table: the table row (115337, Johnson 119133, Last-Modified, fetch time) matches. The row for V3R1T4S pull request #1412 is described as the claimant's earlier package with value 115336: the public pull request is open and its title is "[claim] constant-weight-codes: A(63,4,5) >= 115336 (table 115322)", consistent. The row for the claimant's site: 115339 (same 115339 words: the site copy of the code, taken from the repository file, has exactly the object's words; checked by set comparison).
- Labels and names: "Piv" is described on the page as Denys Piven (email 2026-12-10 with 28 codes); the README says the same. The statement that the table's code is the claimant's own is stated openly in the README ("That code is our own earlier one") and in Credits. The earlier table value (115322) in Credits matches the PR title.
- "Not claimed" list: not optimal (true), only this cell and its complement (true), no new method (true), not reproducible byte for byte (plausible; the search is wall-clock limited; not checked by me), not yet in the table (true at my fetch: the live cell still shows 115337). No overstatement found.
- Description of the checker: the README says the Python checker checks the sha256, length, alphabet, weight, distinctness and the minimum distance by neighbour lookup (for every word, every weight-5 word at distance below 4 from it is generated and looked up in the code) instead of all pairs because of the pair count of 6651484791, plus a second route ("no 4-subset of ones occurs in two words") and three planted bugs. The pair count 6651484791 is right (matches mine). For d = 4 and weight 5 a distance below 4 means distance 2, so the neighbour-lookup route is a complete test of the minimum distance; this is equivalent to all pairs and it is described honestly as not being an all-pairs run. I did not run the package checker itself (it is the reproduce role); I only read its description. Not run: planted bugs and the "about N seconds" timings.
- Construction paragraph: iterated local search from the table's code, sizes 115337 -> 115338 -> 115339, slices of 300 s on a laptop, no symmetry claimed. The size path and the 300 s slices are consistent with the progress log in how-we-built-it/logs, which I did not audit; the final size and the shared-word count are verified by me. The criterion does not depend on the construction.
- Credits: the 'Dilker' predecessor value matches the earlier table value in the PR title (115322); other credits (Andrade-Resende-Werneck moves, Masoud's candidate-bucket idea) not checkable by me and not criterion-relevant.
- Files: package folder contains README.md, INDEX.csv, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, object/, the-record-we-beat/, verify-it-yourself/, how-we-built-it/. One object only, as the README says.

## Clause-by-clause result

| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 115339 lines of words in object file after one `#` header; sha256 6621af24065c1489... |
| C2 distinct | yes | 0 duplicates after sorting 115339 words |
| C3 length 63 | yes | all positions < 63, so every word fits in 63 coordinates |
| C4 weight 5 | yes | every word has weight exactly 5 (checked per word) |
| C5 distance >= 4, d even | yes | all 6651484791 pairs checked, min distance 4, histogram 4: 16192773, 6: 291557450, 8: 2008001527, 10: 4335733041, no odd distance; 4 is even |
| C6 M > live lower bound and mirror | yes | M = 115339 > 115337 (live cell, Piv, fetched 2026-12-10T22:08:47Z, sha256 8897f688...); mirror A(63,4,58) not tabulated |
| C7 M > arXiv values | yes (coverage limited) | no value for this cell in 2608.13906 (124 rows parsed), 2607.19550, or the newer papers read; search for newer papers not exhaustive |
| C8 M <= upper bound | yes | 115339 <= 119133 (Johnson bound, derived and re-derived; not a tabulated value) |

pass: true
