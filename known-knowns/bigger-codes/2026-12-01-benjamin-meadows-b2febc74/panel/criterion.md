# CRITERION verdict: constant-weight-codes, cell A(31,14,14)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:09Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T05:08:58Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Entry id constant-weight-codes found. A program in my scratch folder compared its `success_criterion` and `verification_method` fields with the text quoted in the brief: `success_criterion equal: True 582 582`, `verification_method equal: True 413 413` (equal strings, same lengths).

## 2. Own all-pairs check (written before reading verify-it-yourself/)

My own script (Python standard library, words stored as Python ints, popcount by `bin(x).count('1')`, all pairs) on object/A-31-14-14-75words.txt:

- sha256 b2febc74f97e8de2741e56c428e7cff314a6418e41c623fe9c9c0ef4d274d302 (matches the claim and INDEX.csv)
- one `#` header line, 75 data rows, each 31 characters of 0/1
- `headers 1 M 75 pairs 2775 min_dist 14 all weights 14 distinct True ok True`
- complement code: `complement weights {17} min_dist 14`, so A(31,14,17) >= 75 also holds
- distance distribution: (14, 1971), (16, 222), (18, 135), (20, 420), (26, 1), (28, 26), the same as printed in RUN_IT_YOURSELF.md

Only afterwards I ran the claimant's verify-it-yourself/check_cw.py; it ended `minimum distance: 14`, `margin over the lower bound 9`, `PASS`, agreeing with my check.

## 3. Brouwer table, read myself

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T05:09:17Z: HTTP 200, Last-Modified Mon, 30 Nov 2026 16:59:23 GMT, ETag "1feb5-6618154ef9d4e", Content-Length 130741, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. This is the same page (same sha256, ETag, Last-Modified) that the-record-we-beat/RECORD.md records from the claimant's fetch.
- Section "Bounds on A(n,14,w)", header columns w = 8..16, row n = 31 reads 5, 10, 31, 35, 45, 60, 66, 72 for w = 8..15. The w = 14 cell in the source: `<td><a href="cwc/d14/i31.14">66</a><sup>c</sup>-167<sup>L</sup></td>`. Lower bound 66, upper bound 167.
- Legend lines: `c: circulant, or code with cyclic group.` and `L: Delsarte linear programming bound.` The label c names no author.
- Mirror cell A(31,14,17): the table lists only w <= n/2 for n = 31 (row ends at w = 15), so the mirror is the same cell; there is no separate, different value to compare against.
- d = 14 is even. 75 > 66 (strict), 75 <= 167. As an extra sanity check, a recursive Johnson bound I computed gives A(31,14,14) <= 2196; 75 is under it.

### arXiv papers named in the criterion, and newer ones

- arXiv:2608.13906 (Echols), HTML full text, HTTP 200 at 2026-12-01T05:09:48Z: Table 1 parsed to exactly 124 rows; its d = 14 rows are (29,14,13), (30,14,13), (34,14,14), (38,14,14); its n = 31 rows are (31,8,7), (31,8,8), (31,10,14), (31,12,10). No value for A(31,14,14) or A(31,14,17).
- arXiv:2607.19550 (Lysenstoen), HTML full text, HTTP 200 at 2026-12-01T05:10:03Z: cells named are all d = 6 (A(18..28,6,w)); nothing for this cell.
- arXiv API search on abstracts containing "constant weight", newest first, HTTP 200 at 2026-12-01T05:10:10Z (60 entries). The newer relevant papers I read in HTML full text: 2611.24958 (thirteen improved codes, d = 4 and d = 6 rows only), 2610.24025 (prescribed-automorphism search, d = 6 and d = 8 cells only), 2611.03682 (kissing numbers). None contains a (31,14,14) or (31,14,17) value. The table's own Last-Modified (30 Nov 2026) is later than all of these, and its legend already credits Echols, Lysenstøen and Rosin.

The criterion holds: M = 75 is strictly greater than the table's lower bound 66 at check time and than any value for this cell in the named or newer arXiv papers I found, and does not exceed the upper bound 167.

## 4. Package wording

- Scope sentence (first paragraph under "## What"): every factual element checks out: 75 distinct words, length 31, weight 14, minimum distance 14, the complement statement for A(31,14,17), lower bound 66 and upper bound 167 as in RECORD.md from the fetch at 2026-12-01T03:19:18Z (same page bytes as my fetch). It claims no more than is established.
- Start code: fetched https://aeb.win.tue.nl/codes/cwc/d14/a30.14.13.46 once at 2026-12-01T05:10:36Z, HTTP 200, sha256 892ec73137a83c55a5265dc7e029a9a5bc4becbc004905b2e401afe3edcc6722, Last-Modified Sun, 02 Aug 2026 11:05:45 GMT, Content-Length 1426, all matching RECORD.md. It has 46 words of length 30 and weight 13; the table cell for A(30,14,13) is `46` with label E, and the legend gives `E:` as William Echols, arXiv:2608.13906. Lengthening by a 1 column and intersecting with the object gives 8 shared words, as the README states.
- Run log: how-we-built-it/logs/original-runs.tsv has 9 rows with CPU seconds summing to 331.5 (README rounds to 332; consistent). The header line's "first grew the start to 67 words" matches 46 + 21 and chain.tsv step 1 (size 67).
- Credits: Brouwer (table and hosted start code), William Echols (start code author and the seeded variant), the table's lower bound entry (label c, correctly described as naming no author, with its hosted file cwc/d14/i31.14), Christopher D. Rosin (bit-swap tabu search, arXiv:2603.00174), Christian Lysenstøen (compared against). Start-code author, table-entry author and method authors are all credited.
- "## Not claimed" says not optimal, only this cell and its complement, not a new method, maximality not checked, not yet in Brouwer's table. All accurate.
- Banned words: a case-insensitive grep of the package's .md, .csv and .txt files for solved, first ever, breakthrough, world record, record-breaking, best known, new record and optimal found only the two "Not optimal" disclaimers. The folder name the-record-we-beat/ and the heading "The record we beat" use "record" for the table entry, not "world record"; I do not count that as an overstatement.

## Problems found

None material. Minor wording only:
- HOW_WE_FOUND_IT.md says "9 run(s) reached 75 words"; the runs form a chain of which only the last reached 75. Its next sentence and chain.tsv make this clear.
- HOW_WE_FOUND_IT.md refers to "the novelty review in panel/", a folder not present in the package at the time of my review.

## Reasoning

The bank text matches the brief exactly; my own all-pairs check confirms 75 distinct weight-14 words of length 31 with minimum distance 14; the live table at check time shows 66 as the lower bound and 167 as the upper bound for this cell (mirror considered); no named or newer arXiv paper I could find lists a value for this cell; and the package's statements I could check against the object and the live pages are true, with the required credits present and no overstated wording.

pass: true
