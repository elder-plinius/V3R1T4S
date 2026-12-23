# CRITERION verdict: constant-weight-codes, cell A(25,6,9)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T08:19:06Z

## 1. Bank entry

- https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, fetched 2026-12-23T08:11:41Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. A program compared its fields with the text quoted in the brief: `success_criterion identical: True len 582 582`, `verification_method identical: True len 413 413`.
- The entry's pitfalls (even d, the mirror cell, the live page, Echols' table) are all covered below.

## 2. My own all-pairs check

I wrote this check (my scratch folder, mycheck.py) from the verification method before I read verify-it-yourself/. It stores each word as a Python int, asserts weight 9 and that all words are distinct, and takes popcount(x ^ y) for every pair. Output on object/A-25-6-9-4303words.txt:

```
sha256 45a040e18a067e4754b1f03aa3b617bd509ad47db673697936cb23898ac68c5d
M 4303 pairs 9255753 min distance 6 d even True
hist [(6, 272157), (8, 957831), (10, 2548037), (12, 3032767), (14, 1871192), (16, 521596), (18, 52173)]
OK
```

The distance distribution is the same as the one in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. I read verify-it-yourself/check_cw.py afterwards. It checks every pair with no sampling.

## 3. Table cell, mirror, papers, repository

- https://aeb.win.tue.nl/codes/Andw.html, fetched 2026-12-23T08:11:43Z with one plain curl request: HTTP 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, ETag "20ab5-6632ae7bd20d4", Content-Length 133813, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. This is byte for byte the page that RECORD.md records.
- The cell (section "Bounds on A(n,6,w)", row 25, column w = 9) reads `<td><span class="nw"><a href="cwc/d6/a25.6.9.4260H">4260</a><sup>sb</sup></span>-12620</td>`. So the lower bound is 4260 (label sb: "shortened code (from code of length n+1 and weight w), using explicit inspection") and the upper bound is 12620 (no label).
- Result: 4303 > 4260 (a margin of 43) and 4303 <= 12620. d = 6 is even.
- Mirror cell A(25,6,16): the table lists only w <= n/2, so A(25,6,16) has no cell of its own and equals A(25,6,9) by complement. The package says this.
- Echols, arXiv:2608.13906 (PDF fetched 08:16:17Z, HTTP 200): Table 1 lists 124 cells. Its only d = 6 rows have w = 5, 6 and 8. There is no row for (25,6,9) or (25,6,16).
- Lysenstoen, arXiv:2607.19550 (PDF fetched 08:16:18Z, HTTP 200): it names these d = 6 cells only: A(18,6,5/6/8/10), A(23,6,10/11), A(24,6,8/10/12) and A(25..28,6,8). There is no value for (25,6,9) or (25,6,16).
- Newer arXiv papers: one arXiv API query for "constant weight codes", newest first (08:17:01Z, HTTP 200), found two newer papers with code tables: 2610.24025 (Dzoba) and 2611.24958 (Iskandar). I read both. Neither gives a value for A(25,6,9) or A(25,6,16). The package does not mention these two papers, but it claims nothing about them.
- GitHub (read-only API, 08:15:16Z): one search of the repository's issues and pull requests for "A(25,6,9)" and one for "A(25,6,16)". Each returned total_count 0.
- TROPHY_CASE.md (fetched 08:15:27Z, HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113; main is at f74d96a764569e8c1b6c59984784c593bca07cc4, the commit RECORD.md names) has no row for either cell.
- The pull requests the package describes all match the API:
  - #1382: title as quoted, author DenysPiven, opened 2026-12-08T07:18:59Z, open, draft.
  - #352: DrZuzzjen, opened 2026-10-17T14:34:14Z, merged 2026-10-17T16:12:01Z.
  - #1364: DenysPiven, opened 2026-12-07. Its body describes ruin and recreate with removal by random coordinate pattern and an independent-set re-solve.
- In #1460, #1517, #1544 and #1545, the files rr.cpp and cwlib.hpp have git blob hashes 9d609a34... and 2ce9f88e..., the same as the package's files. So the "byte for byte" statement holds.
- Not re-checked by me: the "148 pull requests with constant-weight in the title" count, the INDEX.csv statement, and the shortening sizes of the neighbour codes. These are context, not part of this criterion.

## 4. Start code, attribution, lineage

- I fetched each hosted file once:
  - a25.6.9.4260H: 08:12:34Z, HTTP 200, sha256 549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f, Content-Length 34089, Last-Modified Sun, 18 Apr 2010 16:21:55 GMT.
  - a26.6.9.5760H: 08:12:35Z, HTTP 200, sha256 47697f5b9adfb7da4225531499766738e0ff89a222e55e72504fd9880c85a457, Content-Length 46089, Last-Modified Sun, 18 Apr 2010 16:18:02 GMT.
  - These values are the same as in COMMANDS.md and RECORD.md.
- My decoder (my scratch folder, short.py) output: `shortened at 2^25: 4260 set equal True same order True`. The best other bit keeps at most 3768 words. The 4260-word code has weight 9 and minimum distance 6. So the 4260-word code is exactly the stated shortening of the 5760-word code.
- Archived copies (one request each, all HTTP 200: 20110414125540, 20120502083530, 20200527170020) all show `<td class="nw"><a href="cwc/d6/a26.6.9.5760H">5760</a>-16122</td>`. The page's style rule `td.nw { background-color: #ffffb0; }` is the light yellow background. All three copies contain the quoted sentence "For n ≤ 28, the lower bounds first given here are shown with a light yellow background." In these copies the A(25,6,9) cell 4260 sb is also class nw. In the current page it is `span.nw`, shown in yellow, and the current page says "the lower bounds first given here are shown with a yellow background".
- Attribution: unmarked lower bounds for n <= 28 are credited to BSSS (A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, 1990). The yellow marking separates the 5760 and 4260 entries from those: by the page's own text, they were first given on the table. The page names no other contributor for them, while contributed codes carry labels. So the attribution of both codes to A. E. Brouwer follows from what the page says. The package says this and credits the page as the source. One small leftover uncertainty: "first given here" means first given on his table, which is not quite the same as "constructed by him". The package words it as "first given on A. E. Brouwer's table" before it concludes that the codes are his. I do not count this as an overstatement.
- Structure counts, from my own program (my scratch folder, struct.py), all match how-we-built-it/logs/structure-of-start-code.txt:
  - T keeps 4230 words and B keeps 4206.
  - (g,j+g) keeps 2430, (g,j+g^2) keeps 0, (g,2j) keeps 2435, (g,-j) keeps 2420 and the reversal keeps 4200.
  - The 24 non-trivial translations keep 4200 to 4230 words.
  - The groups generated by T alone and by B alone each have 4200 words in full orbits.
  - The start code contains exactly 168 full orbits of the group G generated by T and B (4200 words, all orbits of size 25).
  - There are 81719 weight-9 orbits, of which 80615 are self-compatible.
- g25.txt holds exactly T and B in the stated coordinate convention.
- The object shares 3837 of its 4303 words with the start code (character i = coefficient of 2^(24-i)). The object is not invariant under G: it contains 138 full G-orbits.
- Not checked by me: that stage 1's 4250-word code contains 153 of the incumbent orbits (3825 words). This needs stage 1's output file, which is not in the package.
- No copy of the start code: I scanned every file of the package for start-code words, both as hexadecimal numbers and as 0/1 rows. Every file has 0, except the object itself, which holds the 3837 shared words as part of the new code. The package states that overlap openly.
- The package says that the start code is hosted on A. E. Brouwer's site with no licence statement, and that rebuild.sh downloads it.

## 5. Package text against logs and code

- Scope sentence (README, first paragraph under "## What"): it claims only the size, length, weight and distance of the code, the comparison with the cell as recorded, and the negative searches. Each part is established above. It claims nothing more.
- "What the rebuild replays" states plainly that all three stages are replayed from the downloaded start code, and lists the seed, the thread count and the round counts. These agree with rebuild.sh.
- (a) Times and memory:
  - CPU time: 45m33.05s user + 55.94s system is 2789.0 CPU seconds (computed: 2788.99). This agrees with the last `times` line of logs/rebuild-run.log.
  - Wall time: 06:51:46Z to 08:08:04Z is 1:16:18, which is the stated "1 hour 16 minutes".
  - Check run: 1.44 s, as in RECEIPTS.md.
  - Memory: the 1.4 GB peak is not printed in any log. It does agree with the logged graph: 2 × 175621340 edges × 4 bytes = 1404970720 bytes, about 1.405 GB for the adjacency array of orb3. The comment at the top of how-we-built-it/rebuild.sh says "about 1.5 GB" instead. This is a minor inconsistency.
  - "nice 12" and "taskset" in COMMANDS.md are also not in the log. They describe the run setup only.
- (b) Counts against logs and code:
  - In logs/rebuild-run.log, the stage 1 lines are the original orb3 log's lines in another order (same hash after sorting). Its stage 2 and stage 3 lines are equal to the original logs up to rounds 1301 and 1357 (48 and 19 lines).
  - rr.cpp, ruin size: lo = fmin·M and hi = min(fmax·M, 2e7/ball). The cap 2e7/4465 = 4479 is above 3% of the code (129), so it does not bind. The logs show regions of 24 to 129 words.
  - rr.cpp, pattern ruin: patterns use 1 to 8 coordinates, the first of up to 400 draws, or the closest draw cut to hi.
  - rr.cpp, re-solve: exact when the region has at most 64 vertices (`g.V <= 64`). Otherwise the iterated local search runs `--iters` (50000), stopping early only when every vertex is in the solution. The fill step uses 10 × iters.
  - rr.cpp, other points: no threads and no clock. `--rounds` only bounds the loop and is written into the header, so the rebuild's lower round counts change only the header.
  - orb3.cpp: seeds are mt19937_64(S·1000003 + t). With `--start both`, even threads start from the incumbent and odd threads from empty. 200000 iterations in chunks of 20000 gives 10 chunks, which matches the logs.
  - All seeds, rounds and sizes in README.md, COMMANDS.md and HOW_WE_FOUND_IT.md agree with the logs, including 4304 at round 3626 and 4305 at round 5841 in the original stage 3 log.
  - Minor imprecision: COMMANDS.md says the local search makes "a return to the best solution when the walk falls below it". In cwlib.hpp it returns when it is 2 or more below the best, with probability 1/2 when it is 1 below, or when the undo log exceeds 200000 entries. It always returns the best solution at the end.
- (c) The other runs are described only in HOW_WE_FOUND_IT.md, which is labelled contributor text, unverified. COMMANDS.md gives sha256 values for the original runs' output files and for the original orb3.cpp, which differs only in comments. These files are not included, but they belong to the three logged runs and are described as such. No sentence promises a later addition to the package. "It is to be sent to A. E. Brouwer after this claim is reviewed" is a statement about the table, not about the package.
- (d) Grep of every file except the object: no AI system, model or company name, no host name, no local absolute path and no e-mail address. None of the words "solved", "first ever", "breakthrough" or "world record" appear.
- Credits: the table and its author are credited with the page as source. The method sources are credited: pull request #1364, Schrimpf et al. 2000 for ruin and recreate, and Andrade, Resende and Werneck 2012 for the independent-set search.

## Problems found

- Minor: README.md, RUN_IT_YOURSELF.md and COMMANDS.md say the peak memory of stage 1 is about 1.4 GB, but no log in how-we-built-it/logs/ records it. rebuild.sh's header comment says about 1.5 GB. The 1.4 GB figure agrees with the logged edge count.
- Minor: COMMANDS.md simplifies the local search's undo rule, as described in (b) above.
- Neither point touches the code, the cell comparison or the scope of the claim.

## Reasoning

The object is an explicit list of 4303 distinct weight-9 words of length 25 with minimum distance 6 (d even). 4303 is strictly greater than the live lower bound 4260 and not above the upper bound 12620. The mirror cell is the same cell by complement. No value at or above 4303 is given in Echols, in Lysenstoen, in the two newer arXiv papers I found, or in the repository's issues, pull requests and TROPHY_CASE.md. The criterion holds. The package's statements of fact that I could check are true. The start code's origin and attribution follow from the hosted files and the archived pages. The package overstates nothing material.

pass: true
