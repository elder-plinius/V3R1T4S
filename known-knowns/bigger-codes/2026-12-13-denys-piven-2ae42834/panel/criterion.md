# CRITERION verdict: constant-weight-codes, cell A(31,6,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T07:33:00Z

## 1. Criterion clauses
C1 explicit list; C2 distinct; C3 length n=31; C4 weight w=5; C5 pairwise distance >= 6 (d even); C6 M=377 > live lower bound of A(31,6,5) and mirror A(31,6,26); C7 M > any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or newer papers; C8 M <= tabulated upper bound (415; the cell lists a printed upper bound).

## 2. Own checker output
Own C checker (all pairs, uint64_t, popcountll, cc -O3), on object/A-31-6-5-377words.txt (format: `#` description line, then 31-character 0/1 lines, character i = coordinate i):
- words=377, badformat=0, wrongweight=0, dups=0
- distance histogram: 6: 13597, 8: 29193, 10: 28086 (sum 70876 = 377*376/2); minimum distance 6, no odd distances
- sha256 of object: 2ae428343067e2a9802f963a32bf14de30167998b6bcaa4fc48a43d41508b262 (matches README/INDEX.csv)
- The package's own run_checks.sh, run on a copy outside the package: PASS (same histogram, route 2: 3770 3-subsets, 0 clashes, three planted bugs rejected).

Lineage checks (own Python, set computations):
- Table's code i31.5: `$EXEC cycle`, 12 rows of 31 chars; all cyclic shifts give 372 distinct words, all weight 5. Shared words with the object: 0 (claim confirmed).
- Seed (seed-A-32-6-5-404words.txt, hex, bit i = coordinate i): 404 distinct words, weight 5, length 32, distance histogram 6: 14668, 8: 33576, 10: 33162, min distance 6: a valid A(32,6,5) code. Ones per coordinate: coordinate 31 has 47 ones, the minimum (next smallest 61); confirmed.
- Shortening on coordinate 31 (words with a zero there, coordinate deleted): 357 words, valid (min distance 6). Words in common with the object: 294 (confirmed). Shared with table's A(31,6,5) code: 0.
- Table's code i32.5: 13 rows of 32 chars, shifts give 416 distinct words. Shared with the 404-word seed: 0 (confirmed).
- Smoke test: hunt3 built from the package's hunt3.c; run `taskpolicy -b ./hunt3 31 6 5 start.txt out.txt 30 1` from the 357 shortened words (not from the table's code): reached 377 after 10 s (357 -> 377, 43136 iterations in 30 s). The output (own run) is a valid code of 377 words (checker: min distance 6, weight 5, distinct). So the claimed lineage is reproducible in this run, from the seed and not from the table's code.

## 3. Live table
Fetched once with plain curl from https://aeb.win.tue.nl/codes/Andw.html at 2026-12-13T07:29:03Z; HTTP 200; Last-Modified Sat, 12 Dec 2026 21:11:27 GMT; Content-Length 132946; sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2 (identical to RECORD.md).
Cell under h3 "Values of A(n,6,5)" (line 1284), n=31: `<td><a href="cwc/d6/i31.5">372</a><sup>c</sup>-415</td>` -> lower 372 (label c), upper 415 (printed). The neighbour A(32,6,5) is `416 c - 486`. The mirror A(31,6,26) is not listed in this list; no other value for the cell seen. RECORD.md matches exactly (cell text, line number, labels, headers, sha256).
Upper bound check (own derivation, Johnson): A(n,6,3)=floor(n/3) -> A(29,6,3)=9; A(30,6,4) <= floor(30*9/4)=67; A(31,6,5) <= floor(31*67/5)=415, equal to the tabulated value. M=377 <= 415.

## 4. arXiv values
- arXiv:2608.13906 (Echols): abstract page and HTML text read. Its table of improved cells is rows of (n d w old new gain); rows with d=6, w=5 are n=21,43,44,54,55,56,58,59 only; no row for (31,6,5) or (31,6,26). No value for this cell.
- arXiv:2607.19550 (Lysenstoen): abstract and HTML text read. Cells A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); A(31,6,5) does not appear (only A(18,6,5) in an auxiliary argument). No value for this cell.
- Newer papers: one search of the arXiv API (latest results for "constant weight codes", fetched 2026-12-13) showed no new table-style constant weight code paper (the newest hits were unrelated or on other code families, e.g. 2612.10234 on even-distance codes, not opened). Coverage is limited to that one search; could not check all newer arXiv papers.
So no arXiv value for the cell found; 377 > all of them vacuously.

## 5. Statements in the package
- README "What" paragraph: object, sha256 prefix 2ae42834, 377 words, length 31, weight 5, min distance 6, complement A(31,6,26) >= 377, lower bound 372, upper bound 415, fetch time 2026-12-13T07:27:13Z: all confirmed (the fetch time is the package's own, earlier than mine; page sha256 identical). It is exactly as strong as the evidence. Margin 5 correct.
- Construction paragraph: seed, shortening on coordinate 31 (47 ones), 357 words, 294 shared, 357 -> 377 in one 300 s slice, no shared word with the table's cyclic codes, "does not descend from it": confirmed (the 300 s slice itself is only supported by the log; my 30 s run reached 377 in 10 s).
- "Compared to" table: 372/415, Last-Modified, URL, fetch time correct.
- "Not claimed" list: accurate, no overstatement.
- Checker description (all 70,876 pairs, histogram, second route, 3 planted bugs): matches the checker's output; the "few seconds" runtime was not timed.
- INDEX.csv: cell A(31;6;5), value 377, table_value 372, fetched 2026-12-13T07:27:13Z, file path, sha256 all match the object and RECORD.md.
- Minor inconsistency (not affecting the claim): the log header says that before 03:58 on 2026-12-13 "no code of ours reached" 372, and HOW_WE_FOUND_IT.md says earlier slices "never reached the table's 372", yet several log lines read "seed best reached 372" (11 Dec) and the 03:58 line shows "372 -> 377". The header explains 372 as the table's bound rather than a held code, but "reached 372" lines then read ambiguously. Cosmetic.
- The README names the claim "A(31,6,5) >= 377" and the count "a margin of 5 words"; both correct.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file lists 377 explicit words (0/1 strings after one `#` line) |
| C2 distinct | yes | own checker dups=0 |
| C3 length 31 | yes | badformat=0, all lines 31 characters |
| C4 weight 5 | yes | wrongweight=0 |
| C5 distance >= 6, d even | yes | min distance 6, histogram 6/8/10 all pairs; d=6 even |
| C6 > live lower bound (and mirror) | yes | 377 > 372 (live cell, fetched 2026-12-13T07:29:03Z); mirror cell not listed, no other value |
| C7 > arXiv values | yes | no value for the cell in 2608.13906 or 2607.19550; one search found no newer table paper (coverage limited) |
| C8 <= tabulated upper bound | yes | 377 <= 415 (printed; own Johnson derivation also 415) |

pass: true
