# CRITERION verdict: constant-weight-codes, cell A(45,8,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 21:47:31 UTC 2026

## 1. Criterion clauses
- C1 explicit list of M words: object/A-45-8-8-8271words.txt, one word per line, after one `#` description line.
- C2 distinct.
- C3 length n = 45, character i = coordinate i.
- C4 weight w = 8 for every word.
- C5 all pairwise distances >= d = 8, d even.
- C6 M strictly greater than the live lower bound of A(45,8,8) and of the mirror cell A(45,8,37).
- C7 M strictly greater than any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= the tabulated upper bound. The list "Lower bounds for A(n,8,8) and kissing numbers" prints no upper bound, so the check is against the package's Johnson bound (derived below); it is not a tabulated value.

## 2. Own checker output
Own checker in C (uint64_t, __builtin_popcountll, cc -O3, all pairs, no sampling), run on the object file:
```
lines 8272 comment 1 words 8271 badlen 0 badchar 0 badweight 0
distinct 8271 (duplicates 0)
pairs 34200585 min_distance 8 histogram: 8:1002991 10:3510277 12:10628137 14:12826094 16:6233086
odd-distance pairs 0
```
- Every non-comment line has exactly 45 characters, all 0/1; every word has weight 8.
- sha256 of the object: cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396 (equals INDEX.csv and the README prefix cc06835f).
- The histogram equals the one in RUN_IT_YOURSELF.md and RECEIPTS.md.
- Johnson bound derivation, recomputed by hand: A(41,8,4) = floor(41/4) = 10; A(42,8,5) <= floor(42*10/5) = 84; A(43,8,6) <= floor(43*84/6) = 602; A(44,8,7) <= floor(44*602/7) = 3784; A(45,8,8) <= floor(45*3784/8) = 21285. M = 8271 <= 21285. This is a derived bound, not a tabulated value.
- Reproduction of the construction (no search in this package): downloaded https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H into a temp folder (10003 lines: `$BASE=16` plus 10002 hex words); its sha256 is 9d08089a788be4839fbf4fb5dd51415c2891e203b0251a1a9730bc5d8e6b4d96, equal to the sha256 recorded in COMMANDS.md. In a temp copy: `python3 -B how-we-built-it/shorten.py start.txt 46 out.txt` printed `coordinate 31 has 1731 ones; 8271 of 10002 words kept`; sha256 of out.txt = cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396, identical to the object.
- Own recomputation (separate code): all 10002 words have weight 8 and fit in 46 bits; ones per coordinate minimum 1731, attained only at coordinate 31 (next smallest 1732); words with a zero at coordinate 31, with that coordinate deleted, form a set of 8271 words that is equal as a set to the object's word set (printed `mine 8271 obj 8271 equal True`).
- Averaging claim: ceil(10002*38/46) = ceil(8262.5) = 8263, as README states.

## 3. Live table
- Fetched once with plain curl on 2026-12-10T21:42:45Z (this fetch was made once and is reported by this verdict as its own): HTTP 200, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161", Content-Length 132336, sha256 of the page 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- This sha256, Last-Modified, ETag and length are identical to what the package's RECORD.md records for its fetch (2026-12-10T21:29:22Z), so the page had not changed between the two fetches.
- The cell is in the list under h3 "Lower bounds for A(n,8,8) and kissing numbers" (page line 1993), n = 45 (page line 2033): `<td><a href="cwc/d8/a45.8.8.8258H">8258</a><sup>Hu</sup></td>`. Lower bound 8258, label Hu; no upper bound printed in this list. The neighbouring cell n = 46 is `<a href="cwc/d8/a46.8.8.10002H">10002</a><sup>Hu</sup>` as the package says.
- Mirror cell A(45,8,37): not on the page (the main d = 8 table stops at n = 26; no list covers w = 37).
- Label text on the page: "Hu: Guan-Ying Huang, emails 2026-10-20, 2026-11-22, 30 with 32+8+33 new codes." as quoted in the package.
- M = 8271 > 8258 (margin 13), as claimed.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells): read the abstract page and the HTML text including Table 1 (all 124 rows, columns n d w prior new gain). Table 1 has no row for (45,8,8); the nearest rows are (45,8,6) 489 -> 491, (45,8,7) 1867 -> 1885 and (45,10,7), different weights or distances. Its kissing-number table uses A(n,8,8) for n = 32, 33, 34, 37 only.
- arXiv:2607.19550 (Lysenstoen): read the abstract page and the HTML text. It treats A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) (d = 6) only; no value for A(45,8,8).
- Newer papers: I listed recent arXiv constant-weight code papers through the arXiv API (sorted by submission date, latest 2026-12-08) and read abstracts or text of 2611.24958 (thirteen improved codes; Table 1 read: rows (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5), (62,4,5)), 2610.24025 (d = 6 cells, abstract), 2611.03682 (kissing numbers in dimensions 32-39, abstract), 2612.10234 (asymptotic, abstract). 2611.03682 covers weight-8 distance-8 codes for kissing dimensions 32-39 only (by its abstract); none of the papers read mentions A(45,8,8).
- Coverage: abstract pages and HTML text only (no PDFs); the arXiv API listing is a keyword search, so a newer paper that does not use the words "constant weight" in its abstract could have been missed. No value for this cell was found in any paper read.

## 5. Statements in the package
- README "## What": every statement is backed by my run: 8271 distinct words, length 45, weight 8, minimum distance 8, above 8258 and not above the Johnson bound 21285, table fetched 2026-12-10T21:29:22Z (my fetch shows the identical page). It says "Johnson bound ... as recorded in RECORD.md", not a tabulated bound. It is exactly as strong as the evidence.
- "so also A(45,8,37) at least 8271 by complement": true by complement; that cell is not on the page.
- "margin of 13 words": 8271 - 8258 = 13, correct.
- Construction paragraph: "shortened on coordinate 31, the coordinate with the fewest ones (1731 words have a one there): the 8271 words with a zero in that coordinate, with the coordinate deleted ... `how-we-built-it/shorten.py` reproduces the object byte for byte from the hosted file": confirmed by my run and by my own recomputation. "No search was run" is consistent with the package (no hunt3, no log).
- "Averaging alone already gives 8263": correct (see above).
- "The construction is deterministic, but it depends on the hosted file ... staying as it was": accurate; the hosted file's sha256 matched COMMANDS.md when I fetched it.
- Pair count 34,200,585 and histogram: confirmed. Route-2 count 463176 = 8271 * C(8,5) = 8271 * 56, consistent with "no 5-subset of ones occurs in two words" (d = 8, w = 8: distance < 8 exactly when two words share at least 5 ones).
- Description of the checker: matches the code (strips lines, so trailing blanks would be tolerated; the object has none).
- "Compared to" and RECORD.md: lower bound 8258, Last-Modified, fetch time, page sha256, quote of the cell (line 2033) and label all match the live page.
- "Not claimed" list: accurate ("not a new construction method and not a search result: one shortening step applied to a published code").
- Small wording point: HOW_WE_FOUND_IT.md calls the script "a 20-line script"; shorten.py is about 25 lines. Immaterial. HOW_WE_FOUND_IT.md says the implications were run "over every cell of the fetched table"; I could not check that statement (it is labelled contributor text, unverified), and it does not affect the criterion.
- INDEX.csv: cell A(45;8;8), value 8271, table_value 8258, fetched time, file, sha256: all agree with the object and RECORD.md.
- Folder contents: there is no log, as expected for a package without a search; no defect found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 8271 explicit words in the object file |
| C2 distinct | yes | own checker: distinct 8271, duplicates 0 |
| C3 length 45 | yes | all 8271 lines have exactly 45 characters 0/1 |
| C4 weight 8 | yes | badweight 0 |
| C5 distance >= 8, d even | yes | all 34200585 pairs, minimum 8, no odd-distance pair |
| C6 M > live lower bound and mirror | yes | 8271 > 8258 (live page, label Hu); mirror A(45,8,37) not listed |
| C7 M > arXiv values | yes | no value for this cell in 2608.13906, 2607.19550 or the newer papers read; coverage stated in section 4 |
| C8 M <= upper bound | yes | no tabulated upper bound in this list; Johnson bound 21285 derived and checked by me; 8271 <= 21285 |

pass: true
