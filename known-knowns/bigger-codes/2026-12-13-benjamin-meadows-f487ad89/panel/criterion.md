# CRITERION verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T06:17:47Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-13T06:13:10Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A script in my scratch folder compared its `success_criterion` and `verification_method` with the text quoted in the brief, as strings: `success_criterion identical 582 582`, `verification_method identical 413 413`.

## 2. My own all-pairs check (written before I read verify-it-yourself/)

I wrote the script from the verification method: words read as Python ints, popcount == 12 for each word, all distinct, popcount(x ^ y) over all pairs. Output on object/A-27-8-12-3401words.txt:

```
sha256 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35
M 3401
all weights 12
distinct True
pairs 5781700 expected 5781700
distribution 8:640861 10:308695 12:2417553 14:999161 16:1122065 18:240860 20:50318 22:899 24:1288
min distance 8 ok
```

Every word has 27 characters, all 0 or 1. Then I read the claimant's checker. Run on its own, verify-it-yourself/check_cw.py gives the same sha256, pair count and distance distribution, ends in PASS, and took real 0.21 s. That fits RECEIPTS.md's 0.95 s for the full run_checks.sh, which runs the checker four times.

## 3. Table cell, papers, pull requests

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-13T06:13:11Z: HTTP 200, Last-Modified Sat, 12 Dec 2026 21:11:27 GMT, ETag "20752-66276407d33ac", content-length 132946, sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2. This is the same page as in the-record-we-beat/RECORD.md (same sha256, ETag and Last-Modified).
- In section "Bounds on A(n,8,w)", row n = 27, the column headers are w = 5..14, and the eighth cell (w = 12) reads `<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>`. So the lower bound is 3399 (label Fra), and the page's legend has "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes.". The upper bound is 10460, label KT (Hyun Kwang Kim & Phan Thanh Toan, arXiv:1212.3467v1).
- d = 8 is even, and 3399 < 3401 <= 10460. Margin over the lower bound: 2.
- Mirror cell A(27,8,15): the table lists only w <= 13 for n = 27, and no a27.8.15 code appears on the page. By complement, the same 3401 words give A(27,8,15) >= 3401, so the lower bound that applies to the mirror cell is the same 3399. The package states the mirror cell (README "What", RECORD.md).
- Echols, arXiv:2608.13906 (v1, 14 Aug 2026), HTML full text, Table 1 (columns n, d, w, Prior, New, Gain): the row reads `27 | 8 | 12 | 3335 | 3337 | +2`, and there is no 27/8/15 row. The paper lists 3337, as the package says, and 3401 > 3337.
- Lysenstoen (arXiv author field "Lysenstoeen, Christian"), arXiv:2607.19550: the abstract and full text cover A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) and other d = 6 cells, and no A(27,8,12) value. The package's statement that it lists no value is true.
- Newer arXiv papers: one arXiv API query for "constant-weight" / "constant weight code", newest first, 40 results. The two relevant constant-weight-code papers after Echols are 2611.24958 ("Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates") and 2610.24025 ("New lower bounds for binary constant-weight codes from prescribed-automorphism search, ..."). I read both full texts, and neither has a value for A(27,8,12) or A(27,8,15). (2611.03682, on kissing numbers, concerns A(n,8,8).) I found no arXiv value at or above 3401.
- Pull requests, each read once through the GitHub API at 2026-12-13T06:13:45Z (HTTP 200 each):
  - #1262: "[claim] constant-weight-codes: A(27,8,12) >= 3387 (table 3374)", closed 2026-11-28T13:36:23Z, not merged. Its description says 13 chained runs from the 3374-word code of Kerem Dilker, sharing 2699 words with it.
  - #1281: "... >= 3393 (table 3387)", closed 2026-12-03T19:43:38Z, not merged.
  - #1347: "... >= 3400 (table 3393)", open, draft, not merged, created 2026-12-04T15:06:09Z.
  - All three are by the same account. 3401 is greater than 3387, 3393 and 3400.
- Zenodo record 24890726 (API, HTTP 200): version 1.0.1, creator "Stapleton, M. Drake", title includes A(27,8,12)>=3396. This is as the package states, and 3401 > 3396.

## 4. Package statements

Shared-word counts. I fetched the hosted codes once each, all HTTP 200:
- 3399H: sha256 c28284644ef5b64a914b064ab62e77e257a30db4b307e00c20eae3bfbd4c86f9
- 3387H: sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe
- 3374H: sha256 91aff7ff2e09ed7449bd464412f5ceba1e37e02d5d2f08fc46ee89d835baf7a6

These match the sha256 values in RECORD.md and COMMANDS.md. My count:

```
object & start3400: 3361   object & reversed start3400: 3
object & h3399: 6   object & reversed h3399: 3
object & h3387: 3038   object & reversed h3387: 3
object & h3374: 2611   object & reversed h3374: 3
start3400 & h3399: 6   start3400 & reversed h3399: 3
start3400 & h3387: 3048
start3400 & h3374: 2613
h3387 & h3374: 2699
```

The package states 3361, 3038, 2611, 6 (3 reversed) and 2699. All agree.

(a) No copy of someone else's code.
- how-we-built-it/start-3400words.txt has sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53. It is byte for byte the object of #1347: I fetched it from the commit 0aa00e81fea143ffd1335996a4e8de046eda16ff named in the PR head, HTTP 200, and got the same sha256.
- It shares 6 words with Thibaud Francony's 3399-word code, so it is not a copy of it.
- It shares 3048 of 3387 words with the hosted 3387-word code. That code is the same contributor's: #1262 describes building it from the 3374-word code, #1347 describes it as theirs with table label Mea, and the page's legend has "Mea: Benjamin Meadows".
- The package contains no hosted code file.

(b) Run times.
- README, RUN_IT_YOURSELF.md, COMMANDS.md and RECEIPTS.md give 2034.5 CPU s, 33m54.24s user + 0m0.24s system, a RESULT line with cpu 2033.3, and start/finish times 04:51:52Z and 05:25:47Z. All of these match logs/rebuild-run.log (33m54.24s + 0.24s = 2034.48 s). 2034.5 / 999.5 is about 2.0.
- 999.5 s and 18:59:03Z for run 14 match logs/original-runs.tsv and logs/runs-at-3401-and-3402.tsv.
- The chain CPU total from original-runs.tsv is 4775.8, as HOW_WE_FOUND_IT.md states.
- The per-run CPU column in COMMANDS.md and the object's header line match original-runs.tsv.
- chain.tsv and original-runs.tsv agree on size, seed and steps for all 14 rows.

(c) Counts.
- In cwbst.cpp, C(27,12) = 17383860 <= 5e7, but C(27,12) x 3400 > 4e9, so the program takes the random-sample branch. That branch draws `(long)min(2e6, 4e9/basem)` words = 1,176,470 for basem = 3400. This matches the README and COMMANDS.md.
- The code also matches the described behaviour:
  - the move is taken over both words of a conflicting pair, moving a 1 from a position where both words have a 1 to one where both have a 0;
  - the penalty is the sum of d − distance;
  - tabu moves are skipped unless aspiration applies;
  - a restart reuses the same sample;
  - the clock is used only for the CPU limit.
- The runs log tallies: at 3401, 20 runs with the 120 s limit and 80 with the 1200 s limit end NOT_FOUND at penalty 2, and 1 run (seed 5081) is FOUND. At 3402, 20 + 87 = 107 runs, all at penalty 2, the last finishing at 04:07:34Z, before the stated read time 04:58:31Z. The 1200 s seeds run 5001..5081 and 5001..5087 with no gaps. No run exceeds its limit.
- 42004113 steps match all logs.
- The 13 step lines of #1347's replay log (fetched once, HTTP 200) match runs 1 to 13 of chain.tsv in seed and steps, and that log ends `search output equals the object (without its first line), byte for byte` / `PASS`, as COMMANDS.md says.
- cwbst.cpp has sha256 b3dd92ea...c36a, the same as the #1347 copy I fetched.

(d) No unbacked runs, files or promises. No sentence promises a later addition or action (I searched for "later", "will add", "future", "soon" and found none). Two sentences mention material outside the package; neither carries any claim:
- HOW_WE_FOUND_IT.md: "the other codes found along the way are not part of this claim".
- COMMANDS.md: the pool's own run-13 output file with a different header line, whose 3400 words are those of start-3400words.txt.

(e) No AI names, host names or paths. A word-bounded scan of all package files for AI system, model and company names, host names, absolute paths and e-mail addresses found nothing. "solved", "first ever", "breakthrough" and "world record" do not occur.

Scope and credits.
- The first paragraph under "## What" states 3401 words, length 27, weight 12, distance 8, more than the lower bound 3399, not above 10460. It names the fetch time, and it states that 3401 exceeds every claim on the cell in the repository (3400, 3393, 3387). It claims no more than I established.
- "What the rebuild replays" says plainly that run 14 is replayed and runs 1 to 13 are not, and it points to the #1347 package for the replay of runs 1 to 13. That package is public and holds the files the sentence names.
- Credits name:
  - A. E. Brouwer's table with the page URL as source;
  - Thibaud Francony for the 3399-word code (label Fra), accurately;
  - Kerem Dilker (label Di, legend text matches the page);
  - Kim and Toan for the upper bound;
  - Rosin (arXiv:2603.00174, title "Automated Discovery of Improved Constant Weight Binary Codes", author "Rosin, Christopher D."; MIT licence included as LICENSE-CWBC);
  - Echols and Lysenstoen.
- "## Not claimed" states plainly that the code is a local-search improvement of the contributor's own 3400-word code (#1347), which came from the hosted 3387-word code, which in turn came from Kerem Dilker's 3374-word code.
- The README statement about the DenysPiven/constant-weight-codes repository is true. In codes/d8/ (listing via the GitHub API, HTTP 200), a27.8.12.3399.txt and a27.8.12.3400.txt (hex, fetched once each, HTTP 200) equal the hosted 3399-word code and start-3400words.txt as word sets, read with the opposite bit order.

## Problems found

None material. Minor notes:
- HOW_WE_FOUND_IT.md says even seeds used "no restarts". cwbst.cpp also restarts when no move is allowed (best_c < 0). With restart_after = 10^9 this is close enough, and it is not material.
- COMMANDS.md says original-runs.tsv omits "the runs that found nothing". HOW_WE_FOUND_IT.md mentions other codes found along the way, which original-runs.tsv also does not list. This affects no claimed number.

## Reasoning

The object is an explicit list of 3401 distinct weight-12 words of length 27 with all pairwise distances >= 8 (d even), checked by my own independent all-pairs script. 3401 is strictly greater than the lower bound 3399 in the A(27,8,12) cell, and A(27,8,15) is equal to it by complement. 3401 is not above the upper bound 10460. It is greater than Echols's 3337, and Lysenstoen gives no value for the cell. Neither of the newer arXiv constant-weight-code papers I found gives a value for it. 3401 is also above all three earlier claims on the cell in the repository. Every package statement I could check against the object, the logs, the source code and the live pages is true, and the package overstates nothing.

pass: true
