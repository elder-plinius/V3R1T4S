# CRITERION verdict: constant-weight-codes, cell A(28,8,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T03:24:41Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-08T03:21:12Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the brief, character by character:
  - `success_criterion identical: True len 582 582`
  - `verification_method identical: True len 413 413`

## 2. My own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script stores each word as a Python int, checks length 28 and alphabet 0/1, popcount == 11 for every word, that all words are distinct, and popcount(x ^ y) for all pairs. Output:

```
sha256 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7
formats {'bits'} lines 3838
M 3838 min distance 8 pairs 7363203
OK
```

A separate run gave the full distance distribution `8:412283 10:810268 12:1962612 14:2359385 16:1252274 18:488482 20:75248 22:2651` (7363203 pairs), identical to the expected output in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. After my own checks I read and ran the claimant's checker (check_cw.py and planted_bugs.py, by absolute path, from a folder outside the package): last lines `PASS`, and each of the three planted bugs was rejected.

An exhaustive search of my own (depth-first over coordinates, bit-sliced shared-ones counters, no use of the claimant's code) found 0 weight-11 words at distance at least 8 from every word of the object, so the object is a maximal code. The package does not claim this (HOW_WE_FOUND_IT.md says it was not checked), which is an understatement, not an overstatement.

## 3. The table cell, the mirror cell and the papers

- Fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-08T03:21:14Z: HTTP 200, 131793 bytes, sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, the same hash as recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.
- Section "Bounds on A(n,8,w)", row 28, column w = 11, as it appears in the page source: `<td><a href="cwc/d8/a28.8.11.3832H">3832</a><sup>Cha</sup>-11896<sup>KT</sup></td>`. Lower bound 3832 (label Cha), upper bound 11896 (label KT).
- 3832 < 3838 <= 11896: strict improvement by 6, not above the upper bound. d = 8 is even.
- Mirror cell A(28,8,17): the d = 8 table has columns w = 5 to 14 only (w <= n/2), so A(28,8,17) is the same cell under complement symmetry; no separate, larger value is listed. The package states this (README.md first paragraph, RECORD.md).
- Echols, arXiv:2608.13906 (fetched from arxiv.org/html at 2026-12-08T03:22:57Z, HTTP 200): Table 1 parsed by program, 124 entries; its n = 28, d = 8 entries are w = 6, 7, 9, 10 only; no entry for (28,8,11) or (28,8,17).
- Lysenstoen, arXiv:2607.19550 (fetched 2026-12-08T03:22:58Z, HTTP 200): the paper is about A(23,6,10) and A(24,6,10); no A(28,8,...) appears in its text.
- The package's statement that these two papers list no value for this cell above 3832 is true.
- Newer arXiv papers (the criterion's "any newer arXiv paper"): one arXiv API query for "constant weight codes", newest first (HTTP 200 at 2026-12-08T03:23:50Z). Of the results since 2026-07, the two that give new lower bounds for binary constant-weight codes, arXiv:2611.24958 and arXiv:2610.24025, were fetched once each (HTTP 200). Neither names the cell (28,8,11) or (28,8,17): the first lists 13 cells with d = 4 or 6; the second names 27 cells, of which the only d = 8 ones are A(28,8,6) and A(29,8,8). Upper bound papers in the list do not affect a lower-bound claim. This is one keyword search, not a complete survey of arXiv.

## 4. The package's statements

Read: README.md, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, INDEX.csv, how-we-built-it/COMMANDS.md, how-we-built-it/rebuild.sh, maxcheck.cpp, cwlib.hpp, both logs, the-record-we-beat/RECORD.md, verify-it-yourself/RECEIPTS.md.

Scope sentence (first paragraph under "## What"): it claims 3838 distinct weight-11 words of length 28 with minimum distance 8, hence also A(28,8,17) >= 3838 by complement, above the lower bound 3832 and not above the upper bound 11896 as fetched at 2026-12-08T02:56:59Z. Each part is established above; the sentence claims no more.

Facts checked against public pages, the object and the code:
- Start code https://aeb.win.tue.nl/codes/cwc/d8/i28.11, fetched once (HTTP 200, Last-Modified Mon, 19 Apr 2010 00:40:13 GMT, 199 bytes): sha256 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9, as stated. My own orbit expansion (my code, not orbit_rows.py) gives 2688 words with minimum distance 8 when the representative is numbered from the right, and 5376 words with minimum distance 4 when numbered from the left, as COMMANDS.md says. Written as rows with the coordinate order reversed, the sorted rows have sha256 a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540, the hash in the package. Those 2688 words are all in the object; the object has 1150 others.
- My exhaustive count of free words of the start code: 33348, matching both logs and the README.
- Table code https://aeb.win.tue.nl/codes/cwc/d8/a28.8.11.3832H, fetched once (HTTP 200): sha256 fd0a1aa4d38c3c609df058d68968f9f61dd52a6df8a14aee3052424660fdf741, as stated. It has 3832 distinct weight-11 words with minimum distance 8. It contains the same 2688 start words plus 1144 others, and shares 2735 words with the object (2688 + 47), as RECORD.md says. My exhaustive search found 0 weight-11 words that could be added to it, confirming "no further word can be added to it".
- The page quote on i28.11 ("yielded the entries for (n,w)=(28,11), (27,11)") and the definition of label g ("code with specified group of automorphisms") are on the page as quoted. The note names no person for i28.11.
- Program defaults (maxcheck.cpp line 28): seed 1, iters 200000, as COMMANDS.md says. Conflict rule (cwlib.hpp make_cell): t = w - d/2 + 1 = 8, so two words conflict when they share 8 or more ones, as stated. The tree mode is taken because C(28,11) > 1e6; the line `tree subsets nodes ... status 0` and `MODE tree complete 1` come from lines 217 and 219. The program reads no clock and uses no threads: no clock or thread calls in either file. The local search is (1,2)-swaps plus forced insertion of old non-solution vertices, with an undo to the best solution, as described (the undo at a gap of one word is random, a detail COMMANDS.md simplifies; not material).
- Counts: tree nodes 7448729, FREE 33348, added 1150, final 3838 are the same in how-we-built-it/logs/original-run.log, how-we-built-it/logs/rebuild-run.log, README.md, RUN_IT_YOURSELF.md, COMMANDS.md and HOW_WE_FOUND_IT.md. The difference `tree nodes` against `tree subsets nodes` is disclosed in COMMANDS.md.
- (b) Run times: README.md, RUN_IT_YOURSELF.md and COMMANDS.md all state 14.6 CPU seconds for the replay; rebuild-run.log says `CPU seconds of all steps (user+system): 14.6`. All three say the original run recorded no time; original-run.log has no time. rebuild.sh computes the figure from the children's line of `times`, so it covers download, expansion, compile and run, as stated.
- (a) No copy of someone else's code: the package files are the object, the docs, three program files, two logs, the checker files and RECORD.md. Neither i28.11 nor the 3832-word code is included; rebuild.sh downloads i28.11 by URL and checks its sha256 and the sha256 of the expanded rows.
- (c) Counts and iteration numbers agree with the logs and the source, as above.
- (d) No sentence describes a run, state or file outside this package or a public page. The original run is described only by its log in this package.
- (e) A case-insensitive scan of every file for AI systems, models and companies, local absolute paths, host names and e-mail addresses found none. The only hit was "Improved" matching a host-name pattern, a false positive.
- Banned words: no "solved", "first ever", "breakthrough" or "world record" in any file.

Credits (README.md "## Credits", RECORD.md):
- A. E. Brouwer's table credited as the source, with its URL.
- Lower bound 3832: label Cha, Jiang Chang. Of the items the page lists under Cha (arXiv:2611.00173 on A(19,6,8), the email of 2026-11-05 on upper bounds, and "Several upper and lower bounds ... email 2026-11-10"), the package names the 2026-11-10 email as the one with lower bounds. This matches the page.
- Upper bound 11896: label KT, Hyun Kwang Kim and Phan Thanh Toan, arXiv:1212.3467. This matches the page.
- Start code: label g, the hosted file i28.11, with the note that the page names no person. This matches the page.
- Method: Andrade, Resende and Werneck, J. Heuristics 18 (2012), for the swap moves and perturbation, with the note that this is a separate implementation.

## Problems found

None material. Minor, not affecting the verdict:
- COMMANDS.md says the original run used the "same start code, seed 1". original-run.log does not record its command line or input. The object's header line does record `--seed 1`, and the replay reproduces the object byte for byte from the pinned start code.
- The replay's platform details (Linux x86-64, g++ 14.2, Python 3.13) are not in rebuild-run.log, so I could not check them from the package. Nothing in the claim depends on them.
- The search for newer arXiv papers was one keyword query (section 3), not an exhaustive survey.

## Reasoning

The object is an explicit list of 3838 distinct binary vectors of length 28, each of weight exactly 11, with all pairwise distances at least 8 (d even), checked by my own all-pairs script. 3838 is strictly greater than the lower bound 3832 in the A(28,8,11) cell of the live page (unchanged since the claimant's fetch). The mirror cell A(28,8,17) is the same cell and gives no larger value. Echols and Lysenstoen give nothing for this cell, nor do the two newer lower-bound papers I found. 3838 does not exceed the upper bound 11896. The bank's success criterion and verification method match the quoted text exactly. Every checkable statement in the package (hashes, counts, run times, the relation to the start code and to the table's 3832-word code, credits) agrees with the object, the logs, the source code and the live pages. The scope sentence claims no more than is established.

pass: true
