# CRITERION verdict: constant-weight-codes, cell A(51,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 21:15:23 UTC 2026

## 1. Criterion clauses
C1 explicit list; C2 distinct; C3 length n=51; C4 weight w=5; C5 pairwise distance >= 4 (d=4 even); C6 M=47797 > live lower bound of A(51,4,5) and mirror A(51,4,46); C7 M > any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or newer papers; C8 M <= tabulated upper bound. The list "Bounds on A(n,4,5)" says "Lower bounds only", so no upper bound is tabulated for this cell; the package uses the Johnson bound 49980 and derives it in RECORD.md. I re-derived it: A(48,4,2)=24, A(49,4,3)<=floor(49*24/3)=392, A(50,4,4)<=floor(50*392/4)=4900, A(51,4,5)<=floor(51*4900/5)=49980. This is a derived bound, not a tabulated value. (The second Johnson part would need an upper bound for A(50,4,5), which the page does not give; not checked.)

## 2. Own checker output
Own C checker (uint64_t, __builtin_popcountll, cc -O3, all pairs, no sampling), run on object/A-51-4-5-47797words.txt (positions format, w characters per line, alphabet 0-9, A-Z, a-z, +, /):
- sha256 of the object: 5cc97ceb2427fa854f76a4bc1e0cf41a5c48e0e9d3fbff6239700edaf052bf8a (matches README prefix and INDEX.csv)
- words: 47797 data lines (the one line starting with # skipped); characters outside the alphabet or position >= 51 or repeated position in a word: 0; lines of length other than 5: 0; words of weight other than 5: 0
- duplicates: 0, distinct: 47797
- distance histogram over all 1142252706 pairs: d=4: 5261465; d=6: 73649354; d=8: 396973662; d=10: 666368225 (sum 1142252706; nothing at d=2 or odd). Minimum distance 4.
- shared words (object converted to hex, bit i = coordinate i): with the table's A(51,4,5) code (47460 words, a51.4.5.47460H): 3564; with the table's A(50,4,5) code (43960 words, a50.4.5.43960H; the largest word in it has bit length 50, so coordinate 50 is zero when read as length 51): 42216. Both match the README, COMMANDS.md and HOW_WE_FOUND_IT.md.
- Smoke test: built hunt3 from how-we-built-it/hunt3.c and ran ./hunt3 51 4 5 start.txt out.txt 30 1 from the table's code written as hex words. It ran ("space 2349060, 230 neighbours per word, start 47460 ... best 47460 iters 294080"), no gain in 30 s, no out.txt written. That agrees with the log, where all the slices started from the table's code gained nothing; the gain came from the ext0 seed. This does not reproduce the gain and was not expected to.
- Lineage: the log shows 7 early slices from the table's code with +0, then ext0 slices at 14:46 (47460 -> 47729) and 18:33 (47786 -> 47791 from the A(50,4,5) seed), then 47794, 47797 from the best held. This is consistent with the HOW_WE_FOUND_IT.md description and with 42216 shared words with the A(50,4,5) code. The log itself I can only read, not re-verify.

## 3. Live table
Fetched once with plain curl on 2026-12-11T21:13:34Z (Date header Fri, 11 Dec 2026 21:13:34 GMT). HTTP 200, Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, ETag "20654-6625b0571a7a5", Content-Length 132692, sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb (identical to RECORD.md).
Cell: section h3 "Bounds on A(n,4,5)" ("Lower bounds only."), row of lengths 41..52, value row has at position n=51: <td><a href="cwc/d4/a51.4.5.47460H">47460</a><sup>Can</sup></td>. Neighbours: n=50 43960 Di, n=52 51572 Ra2. Live lower bound 47460 (label Can), as in RECORD.md. The mirror cell A(51,4,46) is not listed anywhere on the page (no n-w/46 occurrence found); the string 47797 does not occur on the page. M=47797 > 47460, margin 337.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells): abstract page and HTML text read; no occurrence of A(51,4,5), (51,4 or d=4 patterns, and neither 47460 nor 47797. Full table content of the HTML was searched by text only, not by reading every row.
- arXiv:2607.19550 (Lysenstoen): abstract page and HTML read; it concerns A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); no A(51,4,5).
- Newer papers found by web search, HTML text searched: arXiv:2611.24958 (A(55,4,5), A(62,4,5) and others, not n=51), arXiv:2610.24025 (d=6), arXiv:2603.00174; no A(51,4,5) value, no 47460/47797 found by text search. Coverage: this is not an exhaustive search of arXiv; the arXiv listing API returned nothing and only one web search was done. So C7 is met on the papers named and the ones I could find, not proven for all later papers.

## 5. Statements in the package
- README "## What": 47797 distinct words, length 51, weight 5, min distance 4, also A(51,4,46) by complement, exceeds 47460, does not exceed the Johnson bound 49980, table fetched at 2026-12-11T21:11:47Z. Every part is supported by my checks (complement claim is standard and trivially true). It is exactly as strong as the evidence; it claims nothing about the arXiv papers or the mirror cell being in the table, and says the bound is Johnson.
- Margin 337 = 47797 - 47460: correct. sha256 prefix 5cc97ceb: correct. Labels: Can (47460) and Di (43960) match the page; Ra2 etc. not used.
- "Compared to" table: lower bound 47460, upper "49980 (Johnson)", Last-Modified header, URL: correct. The second row (own site, no fetched time) is a self-reference with an empty fetched cell; not a defect.
- "Not claimed" list: accurate (no optimality claim, not a new method, not byte-reproducible, not yet in Brouwer's table; at my fetch the cell still read 47460).
- Construction paragraph: sizes 43960 -> 47791 -> 47794 -> 47797 and 3564 / 42216 shared counts match the log and my counts. The sentence "was the first start code of the search on this cell" matches the log (7 slices +0 from it). The README says the object descends from the A(50,4,5) code; the log supports this only through the description of the second ext0 slice. One imprecision: "one slice from the zero-extended A(50,4,5) code to 47791" omits that this slice also took place after the best code held was 47786 (log line 18:33, 47786 -> 47791), which the other files state correctly; not an overstatement.
- Checker description: README says it does not test all pairs but looks up every weight-5 word at distance below 4 from each word, plus a second route via 4-subsets. That is accurate and honest; my all-pairs run (min distance 4, 0 pairs below) confirms the result independently. I did not run the package's own run_checks.sh.
- INDEX.csv: cell A(51;4;5), value 47797, table_value 47460, table_fetched_utc 2026-12-11T21:11:47Z, file path, sha256 all agree with the object and RECORD.md.
- Overstatement found: none.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 47797 lines in object, positions format with documented alphabet |
| C2 distinct | yes | 0 duplicates (sorted comparison of 64-bit words) |
| C3 length 51 | yes | all positions < 51, 5 characters per line |
| C4 weight 5 | yes | 0 words of weight other than 5 |
| C5 distance >= 4, d even | yes | all-pairs histogram: min 4, only even distances 4..10 |
| C6 > live lower bound, cell and mirror | yes | 47797 > 47460 (live page, fetched 2026-12-11 about 21:13Z); mirror A(51,4,46) not listed on the page |
| C7 > arXiv values | yes (limited coverage) | no value for this cell in 2608.13906, 2607.19550 or the newer papers found; not exhaustive |
| C8 <= upper bound | yes | no upper bound tabulated (lower bounds only list); Johnson bound 49980 re-derived, 47797 <= 49980 |

pass: true
