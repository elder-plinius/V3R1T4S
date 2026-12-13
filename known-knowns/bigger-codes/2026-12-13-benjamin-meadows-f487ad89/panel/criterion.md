# CRITERION verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T19:33:04Z

## 1. Bank entry

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-13T17:29:18Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A program compared its fields with the text quoted in the brief, character by character:

```
success_criterion identical: True len bank 582 len brief 582
verification_method identical: True len bank 413 len brief 413
```

## 2. My own all-pairs check

I wrote this check from the verification method before I opened verify-it-yourself/. Each word is stored as a Python int; it asserts length 27, the alphabet 0/1, popcount 12 for each word, that all words are distinct, and computes popcount(x ^ y) for every pair. Output on object/A-27-8-12-3401words.txt:

```
sha256 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35
header lines 1 word rows 3401
M 3401 all weight 12 all distinct
pairs 5781700 expected 5781700
min distance 8 ok
distribution 8:640861 10:308695 12:2417553 14:999161 16:1122065 18:240860 20:50318 22:899 24:1288
```

The distance distribution is the same as the one in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. Afterwards I read verify-it-yourself/check_cw.py and planted_bugs.py. The checker computes all pairs exactly, with no sampling, and it also printed PASS when I ran it.

## 3. Table cell, mirror cell, papers, pull requests

Table: one curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-13T17:29:39Z returned HTTP 200, sha256 1f16bb0927fb35e38885001b5ba8d3ef767f827117ba8cc58cc5834083bb6876, Last-Modified Sun, 13 Dec 2026 14:23:30 GMT and ETag "20886-66284ab575c03". This is the same page, byte for byte, that the-record-we-beat/RECORD.md records. In the section "Bounds on A(n,8,w)" the header row runs over w = 5..14, and in row n = 27 the column for w = 12 reads:

```
<a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup>
```

The page's labels read "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1". The numbers 3400 and 3401 do not appear anywhere on the page.
- M = 3401 > 3399 and 3401 <= 10460. d = 8 is even.
- Mirror cell A(27,8,15): the table shows w only up to 14 for d = 8, so A(27,8,15) has no separate entry and equals A(27,8,12) by complement. The package states this in README.md ("so also A(27,8,15) at least 3401 by complement") and in RECORD.md.
- Echols, arXiv:2608.13906 (abstract page and HTML v1, both HTTP 200). Table 1 has the row "27 8 12 3335 3337 +2", so 3337 is its value for this cell, as the package says. 3401 > 3337.
- Lysenstoen, arXiv:2607.19550 (abstract page and HTML v1, both HTTP 200). Every cell the text names has d = 6 (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8), and mentions of other d = 6 cells). It gives no d = 8 value and no value for A(27,8,12), as the package says.
- Newer arXiv papers: an arXiv API query for "constant weight codes", sorted by submission date (HTTP 200), listed one newer paper in this area, 2611.03682. Its abstract page (HTTP 200) is about kissing numbers built from weight-8, distance-8 codes and gives no value for A(27,8,12). The API listed the two papers above under other identifiers (2608.14437, 2608.05038) with the same titles; the identifiers the package cites resolve to those titles. I found no arXiv value of 3401 or more for this cell. This search is limited to that query.
- Pull requests, one API request each (all HTTP 200, 2026-12-13T17:31:11Z to 17:31:12Z), all by the same contributor:
  - #1262 "A(27,8,12) >= 3387 (table 3374)": closed 2026-11-28, not merged.
  - #1281 "A(27,8,12) >= 3393 (table 3387)": closed 2026-12-03, not merged.
  - #1347 "A(27,8,12) >= 3400 (table 3393)": merged 2026-12-13T13:32:50Z, merge commit 3885b25744c5a72f69606f1dd6b3ec8cdf2a2e94.

  3401 is greater than 3387, 3393 and 3400.
- The merged object of #1347, fetched raw at that merge commit (HTTP 200), has sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53. how-we-built-it/start-3400words.txt has the same sha256, so the two are identical byte for byte, as stated.

## 4. Package statements

Shared words, counted by my own script on the hosted files. Each was fetched once, HTTP 200, and its sha256 equals the one given in RECORD.md: 3399H c2828464..., 3387H 8e2143cf..., 3374H 91aff7ff...

```
object & start 3361
object & 3387H 3038
object & 3374H 2611
object & 3399H 6 reversed 3
start & 3399H 6 reversed 3
start & 3387H 3048 reversed 3
start & 3374H 2613
3387H & 3374H 2699
```

All the counts the package states (3361, 3038, 2611, 6 and 3 reversed, 2699, and 3048 in #1347) are correct.

(a) No copy of someone else's code. The start file shares only 6 words with the 3399-word code of the Fra label (3 with its coordinates reversed), so it cannot be a copy of that code. It shares 3048 words with the hosted 3387-word code, which is the contributor's own code: the page has a label "Mea: Benjamin Meadows" with emails dated 2026-11-26 to 2026-12-01, and #1281 and #1347 describe the 3387-word code as his. The start file is byte for byte the merged object of #1347. Neither hosted code is copied into the package.

(b) Run times:
- 4775.8 CPU s is the sum of logs/original-runs.tsv. The first 13 runs sum to 3776.3, and #1347 states 3776.
- 999.5 s and 42004113 steps for run 14 match original-runs.tsv, chain.tsv and logs/runs-at-3401-and-3402.tsv, where the run finished 2026-12-12T18:59:03Z.
- The rebuild log's times line, 33m54.24s user + 0.24s system, gives 2034.5 CPU s, which is about 2.0 times 999.5 (2.04).
- The log's wall time is 04:51:52 to 05:25:47 UTC, about 34 minutes.
- 0.95 s in README.md matches RECEIPTS.md.
- The per-step CPU seconds in the COMMANDS.md table match original-runs.tsv, and its step counts match chain.tsv.

(c) Counts:
- From logs/runs-at-3401-and-3402.tsv:
  - At 3401 there were 101 runs: 20 with a 120 s limit (seeds 1001-1020), 80 with a 1200 s limit and penalty 2, and one FOUND (seed 5081). The 1200 s seeds run without gaps from 5001 to 5081.
  - At 3402 there were 107 runs (20 + 87), all at penalty 2.
  - These match HOW_WE_FOUND_IT.md.
- Sample size: in cwbst.cpp, C(27,12) = 17383860 <= 5e7, but 17383860 x 3400 > 4e9, so the random-sample branch runs with k = (long)min(2e6, 4e9/3400) = 1176470. This matches the stated 1,176,470.
- The move description (one 1 moved from a position where both words have a 1 to a position where both have a 0, penalty sum of 8 minus distance, tabu with aspiration, restart after restart_after steps) matches the code.
- One detail: sampled words already in the start code are drawn but skipped (`if (!ss.count(x))`). This does not change any stated number.

(d) The rebuild scope is stated plainly in README.md ("What the rebuild replays"), RUN_IT_YOURSELF.md and COMMANDS.md: run 14 is replayed; runs 1 to 13 are not, and their replay is pointed to in the public merged package of #1347. No sentence promises a later addition to the package or a later action; a word scan for future-tense promises found none. Two sentences name things a reader cannot inspect, but they disclaim rather than claim:
- HOW_WE_FOUND_IT.md: "the other codes found along the way are not part of this claim".
- COMMANDS.md: run 14 started from the output file of run 13, "after a different one-line # description".

Neither supports any claim, so I judge them not material.

(e) A scan of every file for names of AI systems, models or companies, host names and local absolute paths found none (the only hits were inside ordinary words such as "improvement").

Wording: "solved", "first ever", "breakthrough" and "world record" do not appear.

Scope sentence: the first paragraph under "## What" claims only that the code has the stated properties, that it exceeds the table's lower bound 3399 and is within the upper bound 10460, and that it exceeds every claim on the cell in the repository, including the merged 3400. All of this is established above.

Credits:
- A. E. Brouwer is credited with the table page as source.
- Thibaud Francony is credited accurately with label Fra.
- Kerem Dilker is credited with label Di; the page's label text matches.
- KT is credited correctly.
- Rosin is credited with arXiv:2603.00174 and the CWBC repository; the MIT notice is in how-we-built-it/LICENSE-CWBC.
- Echols is credited for the seeded variant.
- "## Not claimed" states plainly that the code is a local-search improvement of the contributor's own 3400-word code (#1347), which came from the hosted 3387-word code.

Checkable side statements:
- Zenodo record 24890726: API HTTP 200, creator Stapleton, M. Drake, version 1.0.1, title includes A(27,8,12)>=3396.
- DenysPiven/constant-weight-codes codes/d8: the API listing (HTTP 200) has a27.8.12.3399 and a27.8.12.3400. Read as hexadecimal with coordinates reversed, they equal the hosted 3399-word code (3399 of 3399 words) and the start file of #1347 (3400 of 3400 words).

## Problems found

None material. Minor:
- Two sentences mention files or codes that are not in the package (see (d)). Both are scope disclaimers, not claims.
- The sample of 1,176,470 counts draws, and draws that hit words already in the start code are skipped. No stated number is affected.

## Reasoning

The object is an explicit list of 3401 distinct weight-12 words of length 27 with minimum distance 8, checked exhaustively by my own script. 3401 is strictly greater than the lower bound 3399 in the live table cell, which is byte-identical to the claimant's snapshot, and not above the upper bound 10460. The mirror cell is the same cell by complement and is not listed separately. 3401 is strictly greater than Echols's 3337. Lysenstoen gives no value for the cell, and I found no newer arXiv value. 3401 is strictly greater than the merged 3400 of #1347 and the closed 3387 and 3393. The bank text matches the brief exactly. Every checkable count, time, hash and credit in the package agrees with the object, logs, code and live pages.

pass: true
