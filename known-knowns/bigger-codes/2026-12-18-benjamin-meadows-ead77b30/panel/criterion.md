# CRITERION verdict: constant-weight-codes, cell A(26,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T17:40:50Z

## 1. Bank entry

- https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json fetched once at 2026-12-18T17:36:23Z, HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry has id constant-weight-codes. A program compared its success_criterion (582 characters) and verification_method (413 characters) with the text quoted in the review brief: both are identical, character for character.

## 2. My own all-pairs check

I wrote this check from the verification method before reading anything in verify-it-yourself/ (my scratch folder, mycheck.py: Python ints, popcount by bin().count, every pair checked, standard library only).

Output on object/A-26-8-12-3140words.txt:

```
sha256 ead77b301474eb032d0e3c60c9dfa96150ac5804eac87427e3acaf517264d8e3
header lines 1
M 3140 distinct 3140 all weight 12
pairs 4928230 expected 4928230
min distance 8
dist hist 8:582227 10:291683 12:2101916 14:883108 16:848019 18:196105 20:23822 24:1350
PASS
```

Every line has 26 characters 0/1, every word has weight 12, all 3140 are distinct, and the minimum distance over all pairs is 8 = d (d even). The distance distribution equals the one printed in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## 3. The table cell, the mirror cell, the papers and the repository

Table: https://aeb.win.tue.nl/codes/Andw.html fetched once with curl at 2026-12-18T17:36:44Z, HTTP 200, Last-Modified Fri, 18 Dec 2026 15:22:49 GMT, ETag "20a73-662ea14b47885", Content-Length 133747, sha256 e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2. These are the same bytes as in the-record-we-beat/RECORD.md.

- I parsed the section "Bounds on A(n,8,w)" by program. Its columns are w = 5 to 14. The row n = 26 has entries up to w = 13. The cell w = 12 reads lower bound 3108 (linked to cwc/d8/a26.8.12.3108H, label Šim), upper bound 6741 (label S).
- Label Šim on the page: "Filip Šimerda, emails 2026-12-06, shows A(24,10,9) ≥ 60, and email 2026-12-07 with 7 new codes." Label S: Alexander Schrijver, "New code upper bounds from the Terwilliger algebra and semidefinite programming", IEEE Trans. Inform. Theory 51 (2005) 2859-2866. Both match the package's text.
- Mirror cell A(26,8,14): the table lists w only up to n/2, so A(26,8,14) has no cell of its own and its value is that of A(26,8,12). No other line of the page mentions A(26,8,12), A(26,8,14), 26.8.12 or 26.8.14. The package states this (RECORD.md, "the mirror cell A(26,8,14) is not listed separately"; README scope sentence).
- 3140 > 3108 (margin 32) and 3140 ≤ 6741. The strict improvement holds and the size does not exceed the upper bound.

Papers named by the criterion (each PDF fetched once at 2026-12-18T17:37:25Z, HTTP 200):
- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search", v1, 14 Aug 2026; PDF sha256 915cfa5ebbcdb1cda97bd7c9bb2038a9bc42188538ffd0a4eca409f13c7fcf50). Its table parses to 124 rows (the "124 improved cells"). The rows with n = 26 are (26,8,7), (26,10,8), (26,10,13), (26,8,9) and (26,8,11). There is no row for (26,8,12) or (26,8,14).
- arXiv:2607.19550 (Lysenstøen, v1, 21 Jul 2026; PDF sha256 68db592694b9eea0717d1b56909539b760b4da52fff0dfca69c1e693142c52fa). It names only d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) and some d = 6 cells it did not improve). It has no value for A(26,8,12) or A(26,8,14).
- Newer papers ("any newer arXiv paper"): one arXiv API query for recent constant-weight papers (HTTP 200, 17:37:50Z) listed newer lower-bound papers 2611.24958 (13 improved codes, cyclic orbits) and 2610.24025 (prescribed-automorphism search), and also 2608.20287 (upper-bound framework). I fetched each PDF once (HTTP 200) and searched its text. None names A(26,8,12) or A(26,8,14): 2611.24958 has only d = 4 and d = 6 rows, and 2610.24025 has d = 6 rows and A(29,8,8). The package's statement that Echols and Lysenstøen list no value for this cell is true.

V3R1T4S repository:
- One pull-request search for "A(26,8,12)" (HTTP 200) and one for "A(26,8,14)" (HTTP 200) each returned total_count 0. A control search for "A(27,8,10)" in the same form returned 1 (pull request 438), so the search form does find cells.
- A title search for "constant-weight" pull requests returned total_count 140 (two pages, 140 distinct). No title or body names 26,8,12 or 26,8,14 in any common spelling. This matches the package's "140 pull requests" statement.
- The main branch is at commit f74d96a764569e8c1b6c59984784c593bca07cc4, the commit RECORD.md names. TROPHY_CASE.md on main (HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113) has no row for A(26,8,12) or A(26,8,14). No claim on this cell exists to compare M against.
- Other public places RECORD.md names: the file trees of DenysPiven/constant-weight-codes, thibaud360/constant-weight-codes, RafaTyro/Constant-weight-code-records and masoud-al/constant-weight-codes (GitHub API, HTTP 200 each, not truncated) contain no file for this cell. A Zenodo search for "A(26,8,12)" (HTTP 200) returned 0 records.

## 4. The package's statements

Table code and ancestry:
- https://aeb.win.tue.nl/codes/cwc/d8/a26.8.12.3108H fetched once at 2026-12-18T17:36:45Z: HTTP 200, Last-Modified Mon, 07 Dec 2026 08:51:57 GMT, Content-Length 24873, sha256 b83c891fd8e019615f76063d587ae8a21739efecf1ada472f78137176db67ece. All of these match RECORD.md. The file holds 3108 distinct weight-12 words, minimum distance 8.
- Written as 26-digit binary rows in the same order, it has sha256 365f7616c4602570c7c2df738f09c566239ad87c3a474e7b402d9c116ef6cc57. This equals the start file in how-we-built-it/logs/lineage.tsv and in RECORD.md.
- My shared-word counts (my scratch folder, shared.py): object vs table code 2643; object vs table code with coordinates reversed 0; object vs how-we-built-it/start-3139words.txt 2997; start code vs table code 2651; start code vs reversed table code 0. All five equal the package's numbers. The start file has sha256 3c5917fab2d11d6a73ec2586c9ad6ec70dae34c132c3b8e10f84ba73b82dedc6, 3139 distinct weight-12 words, minimum distance 8.
- lineage.tsv: every file named in any header row is itself a row (checked by program). The rows without a header are the converted table code and a copy of it. The start file's first line equals the lineage row for data/c8pop/r4-mosaic.txt, and the object's first line equals the row for data/c8pop/r4-a-s9008.txt. The round sizes in README (3109, 3112, 3114, 3116, 3118, 3134 at scan arity 4; then 3136 and 3138 at arity 8; then 3139 from a recombination of three 3138-word codes; then 3139, 3139, 3140) agree with the sizes and arguments in the lineage rows.

Logs and run times:
- rebuild-run.log: started 17:20:05Z and finished 17:21:39Z, which is 94 s of wall time. The `times` line gives 136.99 s user and 0.98 s system CPU, which is 137.97 s (rounded to 138.0). These match README, RUN_IT_YOURSELF.md, COMMANDS.md and RECEIPTS.md. The checker's run time (real 0.78 s, user 0.72 s, sys 0.04 s) matches RECEIPTS.md, its stated source.
- The 11 lines from the search lanes in rebuild-run.log are all lines of original-run.log (checked by program).
- original-run.log holds two runs as COMMANDS.md describes. In the first, the recombination's second argument is cells/cw-26-8-12.txt, the scan kept 58582, and the search printed only its first line. In the second, the argument is data/c8pop/r3-mosaic.txt and the output matches the replay.
- Scan numbers: 9657700 = C(26,12). The histogram sums to 9657700. Arities 1 to 8 minus the 3139 code words gives 59532 kept, and the arity-1 count is 7292 − 3139 = 4153. Graph 62671 vertices (3139 + 59532) and 49486297 edges, seeds 9006 to 9008, iteration 5137, 16000 iterations: all agree with the logs.

Program sources compared with COMMANDS.md:
- iters × 8/5 for 3 lanes: `if(lanes==3)laneiters=(laneiters*8)/5`, so 10000 gives 16000.
- Seeds: seed0 + i, each lane with its own mt19937_64.
- Perturbation probabilities: hyperppm per million; 2 to 4 forced insertions with probability 1/16.
- Undo rule: undo when 2 or more below, with probability 1/2, or when the log holds more than 200000 entries.
- Anchors: lanes 0 and 2 draw arity-1 candidates weighted by owner incidence. Lane 1 takes the oldest of 20 draws, arity 1 with probability 55/100.
- Batch lengths: maxlen, and max(8, 20·3/5) = 12 for lane 1.
- Growth score: 1 − new owners + compatible arity-1 leaves.
- Fill weights: 100/50/20/8/2 by arity, 8 for code words.
- Output files: a lane writes at each new best and once at the end, and the winner goes to the outprefix file.
- Thread timing: the only static state is a binomial table filled before the threads start and a thread_local scratch vector, and printing is under a mutex. A lane's result does not depend on thread timing.
- No clock: no chrono, clock, time or random_device call appears in the sources.
- plowscan: compiled without OpenMP in rebuild.sh, scans fixed contiguous ranges in Gosper order, and has a 7-argument usage. Matches COMMANDS.md.

Scope, wording, credits, identity:
- The scope sentence (README, first paragraph under "## What") claims an explicit 3140-word code, the complement statement, the comparison with the table cell's bounds at a stated fetch time, and that it exceeds every claim in the repository and every public code found. Each part is established above.
- "## Not claimed" disclaims optimality, maximality, a symmetry group, any other cell, independence from Filip Šimerda's code, and a replay of the earlier rounds.
- None of "solved", "first ever", "breakthrough" or "world record" appears. "record" appears only in the panel's folder name the-record-we-beat and in "as recorded".
- Credits: Brouwer's table with its URL; Filip Šimerda for the start code with its URL and label; Andrade, Resende and Werneck for the local-search scheme; Schrijver for the upper bound. The table code is the only third-party code in the ancestry, and it is credited.
- Sentences about runs and files outside the package: the earlier rounds in COMMANDS.md are under a section that says "what follows is the contributor's record". HOW_WE_FOUND_IT.md is headed "contributor text, unverified", and its later searches are marked "none part of this claim". No sentence promises a later addition.
- A grep of every package file for names of AI systems, models or companies, for host names and for user names found none.

## Problems found

No material problems. These are minor:
1. how-we-built-it/COMMANDS.md ("The rounds before the last one") quotes the search environment's absolute input-path prefix (the path ../inputs/starts/ without its two leading dots). It does so only to say that it was rewritten as a relative path. The fragment names no user, host or personal folder, but it is literally an absolute path. Rewording it as "an absolute input path" would remove it.
2. Two method descriptions are slightly stronger than the code:
   - COMMANDS.md says of batch completion that "every candidate whose owners are all already covered is added". README says batches are completed "exactly". In the code, only candidates compatible with the batch are eligible. The completion is an exact maximum independent set only when the region has at most 64 words; above that it is a greedy independent subset (lowest degree first).
   - This concerns how the code was found, not the object, and does not affect the claim.
3. In how-we-built-it/logs/lineage.tsv, the row data/ch2612/ch-r1.low has a header naming the output data/scan0/26-8-12.low. Its sha256 equals that row, so it is an unexplained copy. This is trivial.
4. I did not check these independently: the 2937 words shared by lane 9006's code and the object, the 3299674-byte size of the original candidate file, the compiler version and nice level of the replay machine, and the file time 2026-12-15T02:48:44Z. Each is either an output of the replay (the reproduce role's subject) or labelled as the contributor's record. None is needed by the success criterion.

## Reasoning

The criterion asks for six things:
- an explicit list of M distinct weight-w vectors of length n with all pairwise distances ≥ d, d even. My independent all-pairs check confirms this for M = 3140, n = 26, w = 12, d = 8.
- M strictly greater than the lower bound shown at verification time. My own fetch of the table, about three minutes after the package's fetch and with the same sha256, shows 3108.
- the mirror cell checked. A(26,8,14) is not tabulated separately and equals the same cell.
- M strictly greater than any value in the two named papers and any newer arXiv paper. None of them lists the cell.
- M not above the tabulated upper bound 6741.
- M above every claim in the repository. There is none for this cell or its mirror.

The bank text matches the brief exactly. The package's factual statements that I could check against the object, the logs, the sources and the live pages are true. The scope sentence claims no more than is established. The findings above are minor and none overstates the result.

pass: true
