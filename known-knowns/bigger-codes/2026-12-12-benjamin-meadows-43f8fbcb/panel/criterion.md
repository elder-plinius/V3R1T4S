# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T22:11:24Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-12T22:06:26Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. Program comparison against the text quoted in the brief: `success_criterion equal: True 582 582`, `verification_method equal: True 413 413` (identical, character by character).

## 2. My own all-pairs check (written before reading verify-it-yourself/)

A standard-library script in my scratch folder: skips the `#` header line, requires 26 characters of 0/1 per line, stores each word as a Python int, asserts popcount 11 for each, all distinct, and computes popcount(x ^ y) for every pair.

- object/A-26-6-11-12728words.txt: `sha256 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161`, `M 12728 lines 12728 min_distance 6 pass True`.
- Distance distribution by a second script of mine: 80994628 pairs, 6:986289 8:4583293 10:14695843 12:24441146 14:21989411 16:11131896 18:2807875 20:345144 22:13731. This matches RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md, which I read only afterwards.
- how-we-built-it/start-12717words.txt: sha256 6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b (the value pinned in rebuild.sh), M 12717, minimum distance 6.

## 3. Table cell, mirror cell, papers, other claims

- https://aeb.win.tue.nl/codes/Andw.html, one curl at 2026-12-12T22:06:28Z: HTTP 200, sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2. This is the same sha256 RECORD.md gives for its fetch at 2026-12-12T21:58:55Z.
- Section d=6, header columns w = 4..13, row n = 26, column w = 11: `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`. The labels read "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes." and Mo = Mounits, Etzion and Litsyn ("show ... A(26,6,11) ≤ 42017").
- 12728 > 12724 and 12728 ≤ 42017. d = 6 is even. The table lists only w ≤ n/2 (columns run up to 13 for n = 26), so it shows no separate A(26,6,15) cell; the complement of every word gives the same distances. The package states the mirror cell (README "What" and "Not claimed", RECORD.md).
- arXiv:2608.13906 (Echols), PDF fetched, HTTP 200. I parsed 124 table rows (the paper's count). Its d = 6 rows are (21,5), (43,5), (44,5), (54,5), (55,5), (56,5), (58,5), (59,5), (30,6), (34,6), (35,6), (20,8), (22,8). Its n = 26 rows all have d = 8 or 10. It has no value for A(26,6,11) or A(26,6,15).
- arXiv:2607.19550 (Lysenstøen), PDF fetched, HTTP 200. Its new cells are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). Its only n = 26 mention is A(26,6,8). It has no value for this cell. The package says these papers "list no value for this cell above 12504", which is true: they list none.
- Newer arXiv papers: an arXiv API query for "constant weight codes", sorted by date (HTTP 200), listed 2611.24958 and 2610.24025 as later lower-bound papers. I fetched both PDFs (HTTP 200). Neither gives a value for A(26,6,11). 2610.24025 mentions n = 26 only for A(26,6,9).
- Pull requests, read through the GitHub API (HTTP 200 each):
  - #1364: DenysPiven, opened 2026-12-07T20:39:27Z, closed 2026-12-10T08:53:46Z, not merged, 12544 words. Comment: "Superseded by #1396 (a larger code for the same cell)."
  - #1384: DenysPiven, opened 2026-12-08T07:19:09Z, closed 2026-12-10T08:53:49Z, not merged, 12723 words. Same comment.
  - #1396: masoud-al, opened 2026-12-09T09:13:53Z, open draft, 12724 words.
  - #1425: TheBenMeadows, opened 2026-12-11T00:09:24Z, open draft, 12726 words.
  - #1439: DenysPiven, opened 2026-12-12T11:11:56Z, open draft, 12727 words.
  - 12728 exceeds every one of these sizes.

## 4. Package statements

Checked true:

- **Scope sentence.** The first paragraph under "## What" says M = 12728 exceeds the table's 12724, stays within 42017, and exceeds the open claims 12724 (#1396), 12726 (#1425) and 12727 (#1439). The closed claims (12544, 12723) are below the table bound and are listed in RECORD.md. The sentence claims nothing beyond what I established.
- **What the rebuild replays.** The README paragraph says plainly that rebuild.sh replays stage 3 only and that stages 1 and 2 are not replayed by this package. It points to the public replay in the package of #1425. I fetched that log once (HTTP 200). It shows every tabu output "as recorded" with the chain.tsv hashes, tabu step 1 with "steps 0" (the added word had no conflict), and stage-2 output sha256 771ca80c...29f2. I confirmed that 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2 is the sha256 of start-12717words.txt with `--rounds 20000` changed to `--rounds 19932` in its header.
- **Hosted 12504-word code.** Fetched once: HTTP 200, sha256 3a9312aa...c130 as stated. Its rows, converted as in seed_to_rows.py, have sha256 0fa179065ba2c50bf5c9d05dc8c9fbfcb091adbe322ee491ec30e86a1241d462 as stated. The word 0x001F003F has weight 11, is not in that code, and is at distance at least 6 (minimum 6) from all 12504 words. So #1364's observation that one more word can be added holds.
- **Hosted 12724-word code.** Fetched once: HTTP 200, sha256 b83cad4c...d59b as stated. It is word for word the same set as the object of #1396 (sha256 641631525334...18d7).
- **Shared-word counts** (my own count; in parentheses the same count for start-12717words.txt):
  - object and hosted 12504-word code: 10134 (10216)
  - object and hosted 12724-word code / #1396: 9097 (9159)
  - object and #1425: 12510 (12225)
  - object and #1439: 25 as written, 9043 after reversing the coordinate order (9108)
  - All the object's counts agree with README and RECORD.md.
- **(a) No copied code.** The package contains no file holding another contributor's code; the hosted codes are not included. The 12717-word start file shares only 10216 words with the 12504-word code and 9159 with the 12724-word code, so it is a copy of neither. The object of #1425 is the claimant's own earlier code: its header is `--seed 4 --rounds 9751`, the same run.
- **(b) Run times.** rebuild-run.log runs from 14:19:59Z to 19:59:41Z (5.66 h; stated "about 5.7 hours"). Its times line is 339m25.906s user plus 0m13.897s system = 20379.803 s (stated 20379.8 s). The tabu CPU seconds 7.9, 501.7, 519.1 and 9.9 and the 1200 s limit match logs/original-tabu-runs.tsv. The 11.87 s checker time matches RECEIPTS.md.
- **(c) Counts and code behaviour.**
  - cwbst.cpp samples min(2e6, 4e9/M) words because C(26,11) × M exceeds 4e9. I computed 319897, 319872, 319846 and 319820 for M = 12504..12507, as stated.
  - rr.cpp ruin: between fmin = 0.03 and fmax = 0.12 of the code, capped at 2e7/ball (ball = 5941, computed by ball_size). It uses 1 to 8 coordinates (`1 + rng() % min(8, n)`) or the "ball" of shared ones. The independent-set search runs 20000 iterations (`--iters`); it uses (1,2)-swaps and forced insertion of the oldest of four random non-solution vertices, and it undoes when the walk is 2 or more below the best, or 1 below with probability 1/2. A region is replaced when the new set is not smaller.
  - `--rounds` only bounds the loop and is printed in the header and the RESULT line.
  - Every IMPROVE line and every progress line up to round 18600 of rebuild-run.log equals original-rr-seed4-run.log. Stage 2 reaches 12717 at round 19932, and stage 3 reaches 12726/12727/12728 at rounds 9751/16891/18662, as stated.
- **Credits.**
  - The table is credited to A. E. Brouwer, with the page as source, and the labels Ali and Mo are given correctly.
  - #1364, #1384, #1396, #1425 and #1439 are credited with correct authors, dates, sizes and states. The README groups #1364 and #1384 under the Denys Piven entry, and RECORD.md names him explicitly.
  - #1364's observation (001F003F) and its ruin-and-recreate method (coordinate-pattern ruin, maximum-independent-set re-solve) are credited, and their wording matches #1364's description.
  - The package says plainly that its programs are its own implementations and that its search started from its own 12508-word code.
  - The method sources are credited: Schrimpf et al., Andrade/Resende/Werneck, Rosin (arXiv:2603.00174, title confirmed on arXiv, HTTP 200; MIT notice included as LICENSE-CWBC) and Echols.
- **Wording.** No "solved", "first ever", "breakthrough" or "world record" appears. The only "first" is the credit to #1364 for the first public observation.
- **(d) Runs and files described.** Every run and file described is in the package or on a public page: the replay in #1425's public package, and earlier readings of the public table page. No later addition to the package is promised. The sentence that the code "is to be sent to A. E. Brouwer" states an intended action outside the package, not a package addition.
- **(e) Names, hosts and paths.** A case-insensitive grep found no AI system, model or company name, host name or local absolute path in any package file. The only hit was "mpro" inside "IMPROVE".

## Problems found

None material. Two informational notes:

- ruin_pattern returns the closest draw when none of 400 tries lands in [3%, 12%], so a round can remove slightly fewer than 3%. The sampled progress lines all lie in range (minimum R 381, maximum R 1391).
- The scope sentence lists only the open claims; the closed claims 12544 and 12723 are below the table bound and are reported in RECORD.md.

## Reasoning

The object is a valid (26,6,11) constant-weight code of 12728 words by my own exhaustive check. It is strictly above the live table's lower bound 12724 for the cell (and the mirror cell, which by complement is the same cell). It is not above the upper bound 42017. It exceeds every value in the two named papers, which give none for this cell, and in the newer arXiv papers I found. It also exceeds every claim on the cell in the repository. The bank's criterion and verification method match the brief exactly. Every checkable statement in the package agrees with the object, the logs, the source and the live pages, and the package does not overstate its scope or its rebuild.

pass: true
