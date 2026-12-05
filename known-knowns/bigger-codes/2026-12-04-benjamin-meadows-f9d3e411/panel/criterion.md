# CRITERION verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T13:58:28Z

## 1. Bank entry

Fetched once with curl at 2026-12-04T13:56:05Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, sha256 `7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2`.

A script in my scratch folder found exactly one entry with id `constant-weight-codes` and compared its two fields with the text quoted in the brief by string equality:

```
found 1
success_criterion identical: True len 582 582
verification_method identical: True len 413 413
```

## 2. Own all-pairs check (written from the verification method before reading verify-it-yourself/)

My script reads each non-comment line, asserts 22 characters of 0/1, stores the word as a Python int, asserts popcount 7, asserts all distinct, and computes popcount(x ^ y) for every pair. Output on object/A-22-4-7-8348words.txt:

```
sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
M 8348 distinct 8348
pairs 34840378 min_distance 4
Johnson J(22,7) = 10032
```

The sha256 equals the one in the claim and in INDEX.csv. d = 4 is even. Afterwards I read and ran the claimant's verify-it-yourself/check_cw.py and planted_bugs.py: PASS, same pair count, minimum distance 4, distance distribution 4:513974 6:3166851 8:9837367 10:12834306 12:7171698 14:1316182; all three planted bugs rejected.

Johnson bound: A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) with A(m,4,1) = 1 gives 17/2 -> 8, 48, 228, 912, 3192, 10032. So 8348 <= 10032.

## 3. The table cell and its mirror

Fetched once with curl at 2026-12-04T13:56:06Z: https://aeb.win.tue.nl/codes/Andw.html, HTTP 200, Last-Modified `Thu, 03 Dec 2026 01:01:20 GMT`, sha256 `6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7` (identical to the sha256 recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch).

Section "Bounds on A(n,4,w)" ("For now, lower bounds only."), row 22 reads `73.`, `385.s`, `1386.s`, `3927s`, `8338p`, `16527p`, ... for w = 3, 4, 5, 6, 7, ...; the cell for w = 7 is `<td>8338<sup>p</sup></td>`. The table lists w <= n/2 only, so the mirror cell A(22,4,15) is this same cell; no separate value for w = 15 exists on the page. The only other occurrence of A(22,4,7) on the page is inside an HTML comment (an older value 8252 from Etzion and Östergård), below 8338.

8348 > 8338 (margin 10), 8348 <= 10032. No upper bound is printed in the d = 4 section, so the Johnson bound is the applicable check, and it holds.

## 4. arXiv papers

- arXiv:2608.13906 (Echols), HTML version fetched once, HTTP 200: Table 1 lists 124 cells with d in {6, 8, 10, 12, 14}; no d = 4 row, no A(22,4,7).
- arXiv:2607.19550 (Lysenstøen), abstract page HTTP 200: title names only A(23,6,10) and A(24,6,10).
- Newer papers: one arXiv API query (abstracts containing "constant weight" and "code*", newest first, HTTP 200) listed, after 2608.13906: 2610.24025 (d = 6 cells only, per abstract), 2611.00173 (an upper bound for A(19,6,8)), 2611.03682 (weight-8, distance-8 codes for kissing numbers), 2611.24958 (thirteen codes; HTML fetched once, HTTP 200: its Table 1 has d = 4 rows only for w = 5, 6, 7 at n = 16, 20, 25, 29, 36, 38, 39, 44, 54, 55, 60, 62, none at n = 22). No paper found gives a value for A(22,4,7).

## 5. Package statements

Scope sentence (first paragraph under "## What"): 8348 distinct words, length 22, weight 7, minimum distance 4, complement gives A(22,4,15) >= 8348, exceeds 8338 as recorded at 2026-12-04T13:38:53Z, does not exceed the Johnson bound 10032. Every part was confirmed above. It claims no more than is established.

Other checkable facts:
- 34840378 pairs: confirmed.
- One `#` comment line, then one word per line: confirmed (8349 lines, 8348 words).
- The 8338-word start code built from four partition files Brouwer hosts: I fetched the four files once each (each HTTP 200); their sha256 values equal those in RECORD.md. Running how-we-built-it/construct_product.py on them gave an 8338-word file with sha256 `02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0` (the value in how-we-built-it/rebuild.sh). My checker on it: 8338 distinct words, minimum distance 4.
- "shares 8060 of its 8348 words with the 8338-word start code": confirmed, 8060.
- "shares 8090 with the 8347-word code of stage 2": not checked (that needs the stage-2 replay, outside this role); it does not affect the criterion.
- Label p and the [BSSS] and Brouwer-Etzion citations match the page text.

Credits: A. E. Brouwer for the table and the partition files; Brouwer, Shearer, Sloane and Smith ([BSSS]) and Brouwer and Etzion for the partition-product construction behind label p and the start code; Echols and Lysenstøen as compared sources; the contributor for the search. Start code, table entry and method authors are all credited.

Wording: a search of README.md, HOW_WE_FOUND_IT.md, RUN_IT_YOURSELF.md, RECORD.md, RECEIPTS.md and COMMANDS.md for "solved", "first ever", "breakthrough", "world record", "new record", "best known", "state of the art" found nothing; "optimal" appears only in the negations "Not an optimal code" and "Not optimal". "## Not claimed" correctly rules out optimality, maximality, other cells and a new method.

## Problems found

None that affects the verdict. Two minor notes:
- README.md "Compared to" names only the two arXiv papers given in the criterion. The criterion also asks for any newer arXiv paper; I checked the newer ones listed in section 4 and none gives a value for this cell, so the condition holds, but the package does not record that check.
- HOW_WE_FOUND_IT.md refers to "The novelty review in panel/", a folder that is not in the package as reviewed.

## Reasoning

Every element of the bank's success criterion holds for this object and cell: an explicit list of M = 8348 distinct length-22 weight-7 vectors, all pairwise distances >= 4 (d even), M strictly greater than the lower bound 8338 shown now in the (22,4,7) cell (whose mirror A(22,4,15) is the same cell), greater than any value in the named and newer arXiv papers (none gives one), and not above the Johnson bound 10032. The verification method was followed with my own script. The package's scope sentence and other checked statements are true, the required authors are credited, and nothing material is overstated.

pass: true
