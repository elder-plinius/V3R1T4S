# CRITERION verdict: constant-weight-codes, cell A(31,8,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:01:10Z

## 1. Criterion clauses
Bank criterion split for this package (n=31, d=8, w=8, M=1375):
- C1 explicit list: the object file is an explicit list, one word per line, after one `#` description line (documented in the README).
- C2 distinct words.
- C3 every word has length n=31 (0/1 characters, character i = coordinate i).
- C4 every word has weight exactly 8.
- C5 all pairwise distances >= 8, d = 8 even.
- C6 M strictly greater than the live lower bound of the cell A(31,8,8) and of the mirror cell A(31,8,23).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound. This list of the page prints lower bounds only, so there is no tabulated upper bound for the cell; the package uses a Johnson-type bound 2638 and derives it in RECORD.md. It is not a tabulated value; I re-derived it myself (below).

## 2. Own checker output
My own C program (all pairs, no sampling; uint64_t, __builtin_popcountll, cc -O3), run on the object file:
```
sha256 a12994307162060957b61a04127d82992b24d31520bd83e29e406a37ade04fb1
n=31 d=8 w=8 words=1375 comment_lines=1 badlen/alphabet=0 wrongweight=0 duplicates=0 mindist=8
hist: 8:133690 10:136651 12:410899 14:196805 16:66580
odd distances present: 0
```
- 1375 words, all of length 31 over {0,1}, all weight 8, no duplicate, minimum distance 8, no odd distance. The histogram sums to 944625 = C(1375,2).
- The histogram is identical to the one in the package's RECEIPTS.md (I did not run the package's own Python checker; I compared its published output with mine).
- Lineage (the package says the object does not descend from the table's start code). I downloaded the table's hosted A(31,8,8) code (1366 words, $BASE=16 hex, bit i = coordinate i; valid by my checker, min distance 8) and recomputed: 0 words shared with the object, as claimed.
- I downloaded the table's hosted A(32,8,8) code (1713 hex words, bit i = coordinate i) and counted ones per coordinate: the minimum is 388, at coordinate 27 only (the others have 404 to 446). Shortening on coordinate 27 (keep the words with a zero there, delete the coordinate) gives 1325 words, as claimed; of these 1075 are words of the object, as claimed.
- smart_hunt.py (in the package) builds the "short0" seed as the words with a zero at the coordinate with the fewest ones of the length n+1 code, which is the same recipe. The log does not record the size of the short0 seed, and smart_hunt.py takes "the code held for the neighbouring cell", so the package's statement that this was the table's 1713-word code rests on the claimant's description; the recomputed 1075-word overlap (about 78 % of the object) and the zero overlap with the table's own code make the described lineage consistent with the object.
- Log: 20 slice lines, seconds sum to 6788, as COMMANDS.md says; sizes 1366 -> 1371 (a "seed short0" slice) -> 1374 ("seed best") -> 1375 ("seed best"), as README says. One slice lasted 918 s.
- Smoke test: `hunt3` built with cc -O3 -march=native from the package's own how-we-built-it/hunt3.c, started from the table's 1366-word code written as hex words (without the $BASE line): `./hunt3 31 8 8 start.txt out.txt 30 1` (background priority, 30 s). Output: "space 7888725, 106444 neighbours per word, start 1366, after fill 1366, profile 0, cache off" and "start 1366 best 1366 iters 2816"; no out.txt written (it writes only on growth). The program builds, runs and reads that start code; C(31,8) = 7888725 and 106444 neighbours per word (184 + 7084 + 99176) agree with the geometry. The 30 s run did not itself reproduce a gain, which COMMANDS.md says it would not.

## 3. Live table
- Fetched once with plain curl, https://aeb.win.tue.nl/codes/Andw.html, 2026-12-12T10:53:34Z, HTTP 200, Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, ETag "20654-6625b0571a7a5", Content-Length 132692, sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb. Same page (same sha256, same Last-Modified) as in RECORD.md (fetched 2026-12-11T21:11:47Z).
- The cell as printed (page line 2020): `<td><a href="cwc/d8/a31.8.8.1366H">1366</a><sup>Car</sup></td>`. Lower bound 1366 (label Car), no upper bound printed. It matches RECORD.md. Position: section "Lower bounds for A(n,8,8) and kissing numbers", list for longer codes (header row n = 29..38, value row below).
- Mirror cell A(31,8,23): not printed on the page; the mirror lower bound is the same 1366 by complement; M exceeds it.
- Labels on the page: "Car: Philip Carder, email 2026-12-01, 15 new bounds." and "Lin: Qihong Lin, email Oct. 2026, with 7 improved lower bounds for A(n,8,8), 32<=n<=39." Both match the README credits. The A(32,8,8) cell is printed as 1713, label Lin, with hosted code a32.8.8.1713H, as the package says.
- Upper bound by my own derivation (first Johnson bound recursion A(n,8,w) <= floor(n/w * A(n-1,8,w-1)), A(27,8,4) = floor(27/4) = 6, since distance 8 on weight 4 forces disjoint supports): A(28,8,5) <= floor(28*6/5) = 33; A(29,8,6) <= floor(29*33/6) = 159; A(30,8,7) <= floor(30*159/7) = 681; A(31,8,8) <= floor(31*681/8) = 2638. These are exactly the numbers in RECORD.md. It is a valid upper bound, not a tabulated value; M = 1375 is far below it, and any sharper true bound would have to stay at or above M for the claim to be consistent (a bound below 1375 would contradict the verified object).

## 4. arXiv values
- arXiv:2608.13906 (Echols): abstract page and HTML full text read; Table 1 parsed completely (124 rows, the stated number). It has a row (31,8,8): prior 1330, new 1352, gain +22. 1352 is below the table's current 1366 and below M = 1375. Its other A(n,8,8) rows are n = 27, 30, 32, 33, 34, 37, 38, 39; no (31,8,23). So C7 holds against it.
- arXiv:2607.19550 (Lysenstoen, A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)): abstract page and HTML full text read; no d=8 cell. No value for A(31,8,8).
- Newer papers: I searched the arXiv listing API three times (queries on "constant weight codes", constant-weight + Brouwer, constant weight + lower bounds, sorted by date; the newest hit dated 2026-12-07) and read the HTML text of 2603.00174, 2610.24025, 2611.24958, 2611.03682 (kissing numbers; its A(n,8,8) codes are for n = 32..39, none for 31) and 2612.10234. A regex search for (31,8,8) and (31,8,23) found nothing in any of them.
- Coverage: I could not read the PDFs (no PDF text tool); I relied on arXiv's HTML versions. The search is by keyword and cannot rule out a paper my queries did not surface. I could not check the code repositories attached to these papers.

## 5. Statements in the package
- README "## What" (the confirmed-scope sentence): 1375 distinct words of length 31, weight 8, minimum distance 8, so also A(31,8,23) >= 1375 by complement; exceeds 1366 and "does not exceed the Johnson bound 2638 of the A(31,8,8) cell as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z". The object, the 1366 and the derivation of 2638 are all confirmed. One wording point: the phrase "as recorded in RECORD.md from the table fetched" can be read as if the table printed 2638; the table prints no upper bound here (RECORD.md, the "Compared to" row marked "(Johnson)" and "Not claimed" say so correctly). The sentence is otherwise exactly as strong as the evidence; it does not claim strictness against arXiv.
- Margin 9 = 1375 - 1366: correct. sha256 prefix a1299430...: correct. INDEX.csv (cell A(31;8;8), value 1375, table_value 1366, fetched 2026-12-11T21:11:47Z, file, full sha256): all fields match the object and RECORD.md.
- Construction paragraph: "seed = table's A(32,8,8) code (1713, label Lin) shortened on coordinate 27, the coordinate with the fewest ones: 1325 words; 1075 of the object's words are words of that shortened code": all three numbers recomputed. "The object ... shares no word with [the 1366 code]": recomputed (0). "The table's A(31,8,8) code was the first start code of the search on this cell": consistent with the first log line (seed best, 1366 -> 1366). The sentence that the later gains (1374, 1375) came from slices that started from the best code held matches the log. This lineage text is therefore accurate and not overstated; the one thing I could not check is the actual file used as the short0 seed (see section 2).
- Counts: "944,625 pairs" correct; "a few seconds" agrees with RECEIPTS.md (2 s); "no 5-subset of ones occurs in two words" is the right rule (t = w - d/2 = 4) and 77000 subsets = 1375 * C(8,5), consistent with no duplicates; description of the checker matches check_cw.py and the three planted bugs match planted_bugs.py. "Slices of 300 seconds": the logged slices are 305-312 s, with one of 918 s; minor.
- Statement not true at the time of this check: the "Compared to" table says the earlier V3R1T4S pull request #1430 (1374 words) was "closed on 2026-12-12". When I looked (2026-12-12, about 10:59 UTC, via the public GitHub CLI) it was still OPEN. The claimant announced it will be closed once this package is filed, so this is a statement about a future event written in the past tense; it has to be true when the package is filed.
- "Not yet in Brouwer's table at the fetch above": true (live lower bound still 1366).
- RECORD.md location sentence (list for longer codes headed "Lower bounds for A(n,8,8) and kissing numbers", n = 31; main d=8 table stops at smaller n) is correct for this cell.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file, one word per line (one `#` line, documented) |
| C2 distinct | yes | own checker: 0 duplicates among 1375 |
| C3 length 31 | yes | own checker: 0 bad length or alphabet |
| C4 weight 8 | yes | own checker: 0 wrong weight |
| C5 distance >= 8, d even | yes | own checker, all 944625 pairs: min distance 8, no odd distance |
| C6 M > live lower bound and mirror | yes | 1375 > 1366 (live cell, fetched 2026-12-12T10:53:34Z, same page as RECORD.md); mirror A(31,8,23) not printed on the page |
| C7 M > arXiv values | yes (coverage limits stated in section 4) | 2608.13906 Table 1 has (31,8,8) = 1352 < 1375; nothing for this cell in 2607.19550 or the newer papers I could read |
| C8 M <= upper bound | yes, against a derived (not tabulated) bound | the list prints no upper bound; Johnson-type bound 2638 re-derived by me; 1375 <= 2638 |

Criterion met. One statement ("closed on 2026-12-12" for the earlier pull request) was not yet true at my check and must be true at filing; the "What" sentence should be read with the note that 2638 is derived, not printed. Neither touches the object or any numeric claim.

pass: true
