# CRITERION verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-15T01:43:34Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-15T01:38:44Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id `constant-weight-codes`. A program compared its fields with the text quoted in the brief: `success_criterion equal: True 582 582`, `verification_method equal: True 413 413` (identical character for character).

## 2. Own all-pairs check of the object

I wrote my own check from the verification method before reading verify-it-yourself/. It parses the 0/1 rows as Python ints, asserts popcount == 6 for every word and that all words are distinct, and takes popcount(x ^ y) over every pair.

```
sha256 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b
header lines 1
M 7956
pairs 31644990 dist [(4, 510010), (6, 3402407), (8, 10430823), (10, 12441788), (12, 4859962)] min 4
```

Every row has length 25 and uses only 0 and 1. M = 7956, all words have weight 6, all are distinct, and the minimum distance is 4 = d (d is even). Later I read verify-it-yourself/check_cw.py and RECEIPTS.md: the distance distribution printed there matches mine exactly.

## 3. Table cell, bounds, mirror cell, papers, other claims

- Fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-15T01:38:45Z: HTTP 200, sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d, Last-Modified Sun, 13 Dec 2026 21:22:48 GMT, ETag "208ee-6628a86df06be". The hash and headers match the-record-we-beat/RECORD.md.
- Section "Bounds on A(n,4,w)", which states "For now, lower bounds only.", row 25, column 6: `<td><a href="cwc/d4/a25.4.6.7954H">7954</a><sup>Ali</sup></td>`. The lower bound is 7954, label Ali ("Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."), and no upper bound is printed. The table only has columns w <= n/2, so the mirror cell A(25,4,19) is the same cell, and the page has no other a25.4.* entry. The package states the complement cell A(25,4,19) explicitly.
- I recomputed the Johnson bound as J(n,4,w) = floor(n/w * J(n-1,4,w-1)): J(25,4,6) = 8379. 7954 < 7956 <= 8379, so M is strictly above the lower bound and does not exceed the upper bound.
- Echols, arXiv:2608.13906 (PDF fetched, HTTP 200): Table 1 has no d = 4 rows (its rows start at d = 6), so it gives no value for A(25,4,6). Lysenstoen, arXiv:2607.19550 (HTTP 200): treats d = 6 cells only, so no value for this cell either. The package says they "list no value for this cell above the table's", which is true. Adel (Iskandar), arXiv:2611.24958, Table 1 lists 25 4 6 with 7,787 -> 7,800. A web search turned up no newer arXiv value for this cell.
- Pull requests, read once each through the GitHub API (HTTP 200):
  - #1394 "[claim] constant-weight-codes: A(25,4,6) >= 7954": opened by Masoud Alipour's account 2026-12-09T09:12:58Z, open. The object has sha256 14236bae...; its word set equals the table's hosted 7954-word code (checked by program: True).
  - #1375 "... >= 7951 ...": Denys Piven, opened 2026-12-08T07:18:24Z, closed 2026-12-10T08:53:51Z, not merged. The object has 7951 words.
  - #1348 "... >= 7891 (table 7800)": the contributor, opened 2026-12-04T15:06:14Z, merged 2026-12-05T13:15:12Z. The object has 7891 words.
  - A repository search for PRs mentioning "25,4,6" returned exactly #1394, #1375, #1357 (an A(24,4,5) claim) and #1348, which matches RECORD.md.
  - 7956 is above 7954, 7951 and 7891.

## 4. Package text against object, logs, sources and live pages

### Scope sentence

The first paragraph under "## What" states M = 7956, d = 4, w = 6 and the complement cell. It names the table lower bound 7954 with its fetch time and the Johnson bound 8379 (with the note that no upper bound is printed). It then says plainly that M exceeds every claim on the cell (#1394 at 7954, #1375 at 7951, #1348 at 7891), with correct states. It claims nothing beyond what I established.

### Shared-word counts

I downloaded each named code once and counted shared words myself:

| code | size | shared with object | shared, coordinates reversed |
|---|---|---|---|
| table a25.4.6.7954H (HTTP 200, sha256 82ca0052..., the same as RECORD.md) | 7954 | 7504 | 6720 |
| #1394 object | 7954 | 7504 | 6720 |
| #1394 start code (work/a25-4-6/start.txt) | 7951 | 7376 | 6740 |
| #1375 object (sha256 28fc8df7...) | 7951 | 6740 | 7376 |
| #1348 object (sha256 644da944...) | 7891 | 6737 | 7214 |
| table a25.4.6.7800H (sha256 b5884b82..., the same as RECORD.md) | 7800 | 6477 | 6477 |

- The start code of #1394 is exactly #1375's code with its coordinates reversed (checked: True). This confirms the package's statement about orientation.
- Every count given in README.md, RECORD.md and Credits (7504, 6740/7376, 6737, 6477) agrees with my counts.

### Construction counts

I compiled how-we-built-it/chainarw.cpp in my scratch folder and replayed steps 1 and 3 (about 3 CPU seconds each). The printed lines are identical to logs/original-step1-b_100_3.err and logs/original-step3-ch25tabd.err. The word hashes are dcd8bf3d... (step 1 best) and 8c764615... (step 3 final), equal to those pinned in rebuild.sh.

With my own bipartite merge (Kuhn augmenting paths, independent of merge2.py):

- table + step-1 code: `core 6496 Aex 1458 Bex 1453 edges 5979 matching 1452 alpha 7955`. This matches COMMANDS.md and the log.
- table + 7891-word code: alpha 7954, which confirms HOW_WE_FOUND_IT.md's "no gain (7954 words)".
- step-2 code (made with merge2.py) + step-3 code: `core 7468 Aex 487 Bex 486 edges 1683 matching 485 alpha 7956`. The object lies inside that union (True).

Other counts:

- The step-3 final code shares 7708 words with the table's code (README.md says 7708) and 7627 with the object (COMMANDS.md says 7627). It is not equal to the table's code.
- The step parameters in README.md, COMMANDS.md and HOW_WE_FOUND_IT.md match the code: drop 100, dropevery 1, lossallow 3 for step 1, and lossallow defaulting to 0 for step 3 in chainarw.cpp.
- The ILS description in COMMANDS.md matches cwlib.hpp: one forced insertion, or with probability 1/16 two to four; oldest of four random outside vertices; undo when two or more below, otherwise with probability 1/2. One detail is left out: an undo also happens when the log exceeds 200000 entries. This does not affect any claim.
- HOW_WE_FOUND_IT.md's 5 x 5 affine statement checks out: 400 maps, minimum overlap 6430 (>= 6000), largest non-identity overlap 6973.

### Times

- README.md and RUN_IT_YOURSELF.md give 20.6 CPU seconds, compiling included. logs/rebuild-run.log's last `times` line is 20.03 s user + 0.55 s sys for the child processes, which is cumulative and so includes the compile.
- The stated 01:28:16Z to 01:28:38Z matches the log.
- The checker time of 4.66 s matches verify-it-yourself/RECEIPTS.md.
- rebuild.sh says "about 20 seconds", which is consistent.

### Credits

- Brouwer's table is credited with the page URL as source.
- Alipour is credited with label Ali, the hosted code and #1394. #1394's own credits say the code came from DenysPiven/constant-weight-codes PR #4. That PR is by the same account as #1394 and says it started from the 7951-word code, which is what the package states.
- Piven is credited for #1375.
- Adel (Peter Rafat Adel Iskandar, arXiv:2611.24958, label Ad) is credited for the 7800-word code. That code is a cyclic-orbit construction, so the lineage ends there.
- The contributor is credited for #1348. Its object, start-own-7891words.txt, is byte for byte the file I downloaded from #1348's merged head (cmp: identical).
- The method is credited to Andrade, Resende and Werneck, J. Heuristics 18 (2012).
- Dates, sizes and states of all three PRs match the API.
- cwlib.hpp is byte for byte the cwlib.hpp of PR #1448 (same sha256 fb12f3d5..., cmp identical). That PR is by the same contributor, closed and not merged; the package does not state its state.

### Checks (a) to (e)

- (a) No third-party code is copied into the package. The table code is downloaded by rebuild.sh. The included 7891-word file is the contributor's own merged #1348 object.
- (b) and (c) All times and counts agree, as shown above.
- (d) No promise of later additions. COMMANDS.md refers to the original intermediate files only through the hashes rebuild.sh checks, and says the merge printouts were not kept. HOW_WE_FOUND_IT.md marks its extra runs as not part of the claim.
- (e) A scan for AI system, model and company names found none; the one hit was the loop variable `ai` in chainarw.cpp. No host names or e-mail addresses. The only absolute path is `/work/data/adj_25_6.bin`, a program constant for an optional adjacency cache with no user name in it. The package states it openly, and the cache stores only computed data. I judge it neutral, not a leak.
- No "solved", "first ever", "breakthrough" or "world record". "Record" appears only in the template file name and title the-record-we-beat/RECORD.md.

## Problems found

None material.

- Minor: the first line of each chainarw log, "seed 7891" / "seed 7954", prints the size of the seed code, not the random seed (chainarw.cpp prints `cur.size()`). COMMANDS.md does not explain this, but no package statement depends on it.

## Reasoning

- The object is a valid (25,4,6) constant-weight code of 7956 words. The table's lower bound read at check time is 7954, no arXiv source gives more, and every repository claim on the cell is at most 7954.
- 7956 is at most the Johnson bound 8379, d is even, and the mirror cell is covered.
- The bank criterion quoted in the brief is the live text.
- Every checkable statement in the package agrees with my own recomputation, the replayed steps, the source code or the live pages. Credits trace the full ancestry of both start codes.

pass: true
