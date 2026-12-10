# CRITERION verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 21:47:31 UTC 2026

## 1. Criterion clauses
- C1 explicit list of M words: object/A-41-4-5-19568words.txt, one word per line, after one `#` description line.
- C2 distinct.
- C3 length n = 41, character i = coordinate i.
- C4 weight w = 5 for every word.
- C5 all pairwise distances >= d = 4, d even.
- C6 M strictly greater than the live lower bound of A(41,4,5) and of the mirror cell A(41,4,36).
- C7 M strictly greater than any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= the tabulated upper bound. The list "Bounds on A(n,4,5)" says "Lower bounds only" and prints no upper bound, so the check is against the package's Johnson bound (derived below); it is not a tabulated value.

## 2. Own checker output
Own checker in C (uint64_t, __builtin_popcountll, cc -O3, all pairs, no sampling), run on the object file:
```
lines 19569 comment 1 words 19568 badlen 0 badchar 0 badweight 0
distinct 19568 (duplicates 0)
pairs 191443528 min_distance 4 histogram: 4:1704077 6:18169051 8:75304561 10:96265839
odd-distance pairs 0
```
- Every non-comment line has exactly 41 characters, all 0/1 (badlen 0, badchar 0); every word has weight 5 (badweight 0).
- sha256 of the object: 9931d773d29ddd9cbf0e22f741c663c49f31572f5948cc0ecc136e0c31879f7e (equals INDEX.csv and the README prefix 9931d773).
- The histogram equals the one in RUN_IT_YOURSELF.md and RECEIPTS.md.
- Johnson bound derivation, recomputed by hand: A(38,4,2) = 19; A(39,4,3) <= floor(39*19/3) = 247; A(40,4,4) <= floor(40*247/4) = 2470; A(41,4,5) <= floor(41*2470/5) = 20254. M = 19568 <= 20254. This is a derived bound, not a tabulated value.
- Start code: downloaded https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H (17504 hex words after `$BASE=16`). Read as words of length 41 (coordinate 40 zero) it shares 17059 words with the object, as claimed; all start words have weight 5.
- Smoke test: hunt3 built from the package's hunt3.c; `./hunt3 41 4 5 start.txt out.txt 30 1` from the hex words of that start code. It printed `start 17504 best 19556 iters 179200` (best 19556 reached about 21 s into the run); out.txt, converted to 0/1 and checked with my checker, has 19556 distinct weight-5 words with minimum distance 4. This reproduces a code above 19258 from the stated start, in the same range as the claimed 19568 (a different run, not byte for byte, as the package says).

## 3. Live table
- Fetched once with plain curl on 2026-12-10T21:42:45Z (this fetch was made once and is reported by this verdict as its own): HTTP 200, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161", Content-Length 132336, sha256 of the page 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- This sha256, Last-Modified, ETag and length are identical to what the package's RECORD.md records for its fetch (2026-12-10T21:29:22Z), so the page had not changed between the two fetches.
- The cell is in the list under h3 "Bounds on A(n,4,5)" (page line 837), in the row of lengths 41 to 52 (page line 867): `<td>19258<sup>p</sup></td>`, so lower bound 19258, label p ("using partitions"), no link to a code. The list prints no upper bound.
- Mirror cell A(41,4,36): not in the page; the main d = 4 table covers weights 3 to 15 only, and no list covers w = 36. So there is no mirror value to exceed other than the equal one by complement.
- The neighbouring cell A(40,4,5) is `<a href="cwc/d4/a40.4.5.17504H">17504</a><sup>Piv</sup>` as the package says. Label texts on the page: "Piv: Denys Piven, email 2026-12-10 with 28 codes." and "p: using partitions." as quoted in the package.
- M = 19568 > 19258 (margin 310), as claimed in README and INDEX.csv.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells): read the abstract page and the HTML text including Table 1 (all 124 rows, columns n d w prior new gain). Table 1 has no row for (41,4,5) and no row with d = 4 at all.
- arXiv:2607.19550 (Lysenstoen): read the abstract page and the HTML text. It treats A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) (d = 6) only; no value for A(41,4,5).
- Newer papers: I listed recent arXiv constant-weight code papers through the arXiv API (sorted by submission date, latest 2026-12-08) and read abstracts or text of 2611.24958 (thirteen improved codes; Table 1 read: rows (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5), (62,4,5)), 2610.24025 (d = 6 cells, abstract), 2611.03682 (kissing numbers in dimensions 32-39, abstract), 2612.10234 (asymptotic, abstract). 2611.24958 has no row for n = 41; none of the others mentions A(41,4,5).
- Coverage: abstract pages and HTML text only (no PDFs); the arXiv API listing is a keyword search, so a newer paper that does not use the words "constant weight" in its abstract could have been missed. No value for this cell was found in any paper read.

## 5. Statements in the package
- README "## What": every statement in it is backed by my own run: 19568 distinct words, length 41, weight 5, minimum distance 4, above 19258, not above the Johnson bound 20254, table fetched at 2026-12-10T21:29:22Z (and my fetch of the same page shows the same sha256). The sentence says "does not exceed the Johnson bound ... of the A(41,4,5) cell as recorded in RECORD.md", i.e. it does not call 20254 a tabulated value. It is exactly as strong as the evidence.
- "so also A(41,4,36) at least 19568 by complement": true by complement; that cell is not in the table.
- "margin of 310 words": 19568 - 19258 = 310, correct.
- "(17504 words, label Piv) ... shares 17059 of its 19568 words with the start code": confirmed (17059).
- Pair count 191,443,528 and the histogram: confirmed. The route-2 count of 97840 4-subsets equals 19568 * 5, consistent with the claim that no 4-subset occurs twice (for d = 4, w = 5 two words are at distance < 4 exactly when they share at least 4 ones).
- Description of the checker (README, check_cw.py docstring): matches what the code does (alphabet, length, weight, distinctness, all-pairs histogram, second route, bounds). It strips each line, so trailing blanks would be tolerated; the object has none (my checker is strict and found none).
- "Compared to" table and RECORD.md: lower bound 19258, Last-Modified, fetch time, sha256 of the page, line 867 quote and labels all match what I saw on the live page. RECORD.md says line 867 of the fetched page; I found the cell at line 867 of the same page.
- "Not claimed" list: accurate; it says the Johnson bound is derived, not tabulated, and that it is not byte-for-byte reproducible. Not overstated.
- Construction paragraph: "It ran in slices of 300 seconds ... sizes 17504 -> 19568" is slightly broader than the log (the log has 3 slices; only the first, 302 s, improved, and its printed "before" size is 18860, which COMMANDS.md explains as an older code not used by the slice). HOW_WE_FOUND_IT.md and COMMANDS.md say this correctly (one slice). Minor wording point, not an overstatement of the result; the 17059 shared words and my 30 s smoke test support the start-code claim.
- Statements about third-party history (the 17504-word code from pull request #1405, grown from a 17495-word code of label Di): the label Di and Piv entries exist on the page, but the pull request and the 17495 size could not be checked by me. They do not affect the criterion.
- INDEX.csv: target_id constant-weight-codes, cell A(41;4;5), value 19568, table_value 19258, fetched 2026-12-10T21:29:22Z, file path, sha256: all agree with the object (word count 19568, sha256 above) and with RECORD.md.
- Folder contents: object, README, INDEX.csv, RECORD.md, receipts, scripts, log; no defect found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 19568 explicit words in the object file |
| C2 distinct | yes | own checker: distinct 19568, duplicates 0 |
| C3 length 41 | yes | all 19568 lines have exactly 41 characters 0/1 |
| C4 weight 5 | yes | badweight 0 |
| C5 distance >= 4, d even | yes | all 191443528 pairs, minimum 4, no odd-distance pair |
| C6 M > live lower bound and mirror | yes | 19568 > 19258 (live page, label p); mirror A(41,4,36) not listed |
| C7 M > arXiv values | yes | no value for this cell found in 2608.13906, 2607.19550 or the newer papers read; coverage stated in section 4 |
| C8 M <= upper bound | yes | no tabulated upper bound in this list; Johnson bound 20254 derived and checked by me; 19568 <= 20254 |

pass: true
