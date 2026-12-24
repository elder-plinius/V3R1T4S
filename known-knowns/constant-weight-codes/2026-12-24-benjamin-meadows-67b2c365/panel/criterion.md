# CRITERION verdict: constant-weight-codes, cell A(25,6,9)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-24T08:39:33Z

## 1. Bank entry

`curl` of https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-24T08:33:44Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry with id constant-weight-codes. Compared by program with the brief's quoted text:

```
success_criterion equal 582 582
verification_method equal 413 413
```

## 2. My own all-pairs check (written from the verification method before I read verify-it-yourself/)

Script in my scratch folder: each word read as a Python int, popcount == 9 asserted for every word, distinctness asserted, popcount(x ^ y) over all pairs.

```
sha256 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f
M 4308
all weight 9
all distinct
min distance 6 pairs 9277278
PASS
```

The distance distribution I computed, [(6, 272498), (8, 960598), (10, 2554055), (12, 3039050), (14, 1876135), (16, 522547), (18, 52395)], matches RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md exactly. d = 6 is even. The object file is 4308 lines of 25 characters 0/1 plus one `#` header line.

## 3. Table cell, mirror cell, papers, repository

The table, https://aeb.win.tue.nl/codes/Andw.html, fetched with one curl at 2026-12-24T08:34:11Z: HTTP 200, 133813 bytes, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. That is the same sha256 as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch. Row 25, column w = 9 of "Bounds on A(n,6,w)":

```
<td><span class="nw"><a href="cwc/d6/a25.6.9.4260H">4260</a><sup>sb</sup></span>-12620</td>
```

Lower bound 4260 (label sb), upper bound 12620 (no label). 4260 < 4308 <= 12620, a margin of 48. Mirror cell: the d = 6 table has columns w = 4..14 and lists w <= n/2 only (row 25 runs from w = 4 to w = 12), so A(25,6,16) has no separate entry and is the same cell under complement. No value for it is at or above 4308.

The papers (PDFs fetched once each from arxiv.org/pdf, HTTP 200):
- Echols, arXiv:2608.13906, Table 1 (124 rows). Its only d = 6 rows have w = 5, 6 and 8. It has no (25,6,9) or (25,6,16) row.
- Lysenstoen, arXiv:2607.19550. It is about A(23,6,10), A(24,6,10) and lost codes. Its only mention of n = 25 is A(25,6,8). It gives no value for (25,6,9) or (25,6,16).
- One web search for newer papers found arXiv:2610.24025 (Dzoba, October 2026), which I fetched once. Its cells are (27,6,11), (27,6,12), (27,6,13), (28,6,9), (28,6,10), (29,6,9), (29,6,10), (29,6,11) and a lost (24,6,12) code. It does not give this cell, and its values are already in the table.

Repository (unauthenticated GitHub API, one request each, all HTTP 200):
- Search of issues and pull requests for "A(25,6,9)" (08:37:20Z): total 1, pull request #1546. Search for "A(25,6,16)" (08:37:21Z): total 1, the same pull request #1546.
- Pull request #1546: "[claim] constant-weight-codes: A(25,6,9) >= 4303 (table 4260)", opened 2026-12-23T14:17:53Z, open, draft true, not merged. Its account is the contributor's. 4308 > 4303.
- TROPHY_CASE.md (raw main, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): no row for A(25,6,9) or A(25,6,16). Its n = 25, d = 6 rows are w = 11 and w = 12 only.
- The other pull requests the package names match its descriptions: #1382 (Denys Piven, A(26,6,9) >= 5998, opened 2026-12-08T07:18:59Z, open draft, not merged), #352 (A(26,6,9) >= 5997, opened 2026-10-17T14:34:14Z, merged 2026-10-17T16:12:01Z), #1364 (Denys Piven, opened 2026-12-07T20:39:27Z, ruin-and-recreate claim on A(26,6,11)).

M = 4308 is above every value found.

## 4. Package statements

### Start code and attribution

I downloaded a25.6.9.4260H and a26.6.9.5760H once each, both HTTP 200:
- a25.6.9.4260H: Last-Modified Sun, 18 Apr 2010 16:21:55 GMT, Content-Length 34089, sha256 549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f.
- a26.6.9.5760H: Last-Modified Sun, 18 Apr 2010 16:18:02 GMT, Content-Length 46089, sha256 47697f5b9adfb7da4225531499766738e0ff89a222e55e72504fd9880c85a457.

Both match how-we-built-it/COMMANDS.md and RECORD.md. My own decoding gives:

```
4260 len 4260 mind 6
5760 len 5760 mind 6
5760 words with bit25=0: 4260 equal in order: True as set: True
5760 shortenings: max 4260 second 3768
```

So the 4260-word code is exactly the 5760-word code shortened at bit 2^25, in the same order. No other coordinate gives more than 3768 words. Writing the hex numbers as 25-digit rows gives sha256 31b93d0efe7beef7366c090729e2b5140f0f36a2a88d02613b8930ab9f5affc6, as stated.

I fetched the three web.archive.org copies named in COMMANDS.md once each (2011-04-14, 2012-05-02, 2020-05-27; all HTTP 200):
- All three show the A(26,6,9) cell as `<td class="nw"><a href="cwc/d6/a26.6.9.5760H">5760</a>-16122</td>`. They show the A(25,6,9) cell as `<td class="nw">...4260</a><sup>sb</sup>-12620</td>`.
- Their introductions say "Unmarked lower bounds (for n ≤ 28) are taken from" BSSS and "For n ≤ 28, the lower bounds first given here are shown with a light yellow background", with `td.nw { background-color: #ffffb0; }`.

So the quotes are accurate. The page also says "All other sources are explicitly indicated." BSSS (Brouwer, Shearer, Sloane, Smith) covers only unmarked bounds without the yellow class. Both cells carry the class for "first given here" and name no other person, so attributing both codes to A. E. Brouwer's table follows from what the page says. I found no other candidate author. The orb3 start-mode name `smith` is explained in COMMANDS.md as a leftover name, with no code of Warren Smith used. The current page's text says "yellow" rather than "light yellow"; the package quotes the archived wording and says so.

The README's neighbour-code row also checks out. Shortening the current table A(26,6,9) code (a26.6.9.5998H, fetched once, HTTP 200, 5998 words of weight 9) at a 0-coordinate gives at most 4258 words, as stated.

### What was taken from the start code

These are my own counts. Coordinate i is the coefficient of 2^(24-i), the convention COMMANDS.md states.

```
T keep 4230 B keep 4206
non-trivial translations keep min 4200 max 4230
full <T,B> orbits in start code 168 words 4200 orbit sizes {25}
L (g,j+g) 2430   Q (g,j+g^2) 0   M2 (g,2j) 2435   Rj (g,-j) 2420   reversal 4200
object words in start code 3826
```

All of these agree with how-we-built-it/logs/structure-of-start-code.txt and with README.md: 168 full orbits as the start of stage 1, and 3826 shared words.

- Orbit count: no non-trivial translation fixes a weight-9 word, because 9 is not a multiple of 5. So every orbit has size 25, and C(25,9)/25 = 2042975/25 = 81719, which matches the log.
- The ball of 4465 is 1 + 9·16 + C(9,2)·C(16,2), so it includes the word itself, which is "closer than 6"; the statement is correct.
- Not re-counted by me: the 80615 self-compatible orbits and the graph's edge count (these need a search over all weight-9 words), and stage 1's 153 shared orbits (stage 1's output file is not in the package). None of these bears on the criterion.

### Code behaviour (rr.cpp, cwlib.hpp, orb3.cpp)

- `max_independent` calls the exact branch-and-bound search `mis_exact` when `g.V <= 64` and the iterated local search otherwise. This confirms "exact when the region has at most 64 candidate words".
- The ILS runs `iters` perturbations and stops early only when `sol.size() == g.V`. With probability 1/16 it forces 2 to 4 old vertices instead of 1. It undoes back to the best solution when 2 or more below it, or with probability 1/2 at 1 below, or when the log exceeds 200000 entries.
- Fill uses `o.iters * 10`.
- The ruin cap is `o.work / ball` = 2e7/4465, truncated to 4479. The ruin size lies between `fmin` and `fmax` of the code. Pattern ruin takes 1 to 8 coordinates and up to 400 draws, the closest draw is cut to `hi`, and the ruin kind is chosen with `rng() & 1`.
- `--rounds` only bounds the loop and goes into the header.
- rr reads no clock and uses no threads.
- orb3 seeds each thread with `mt19937_64(seed * 1000003 + t)`. With `both`, even threads start from the incumbent and odd threads from scratch. `--iters 200000 --chunk 20000` gives 10 chunks, so "found in its second chunk, nothing larger in the other eight" is correct.

All the package's descriptions match the source. The sha256 values of orb3.cpp, rr.cpp, cwlib.hpp and cwlib64.hpp match COMMANDS.md. I did not check that rr.cpp is byte-identical to the copies in other pull requests.

### Logs, times and memory

- Stage 1 lines of how-we-built-it/logs/rebuild-run.log, sorted, equal the sorted original-orb3-run.log.
- Every `start M`/`fill`/`IMPROVE`/`round` line of stage 2 equals original-rr-seed5305-run.log up to round 1301. The same holds for stage 3 against original-rr-seed7301-run.log up to round 19359 (checked with `cmp`). The original stage-3 log's IMPROVE rounds (470 ... 1357: 4303 ... 19359: 4308) and its RESULT line after round 20000 match the README.
- Times: the last `times` line is 269m11.78s user + 3m22.79s system = 16354.57 s, stated as 16354.6. rebuild-time.txt gives User 16151.86 s, System 202.84 s, elapsed 4:51:04 and maximum RSS 1444700 kbytes. The rebuild started 03:41:38Z and finished 08:32:43Z (4 h 51 min). Stage-end times are 03:51:49Z, 04:05:54Z and 08:32:43Z. The stage-1 CPU time (18m28s user over about 10 min of wall time) is consistent with 3 threads on 2 cores.
- RECEIPTS.md's 1.87 s is the claimant's laptop timing, which I cannot check; my own all-pairs check took 0.68 s user.
- All seeds, round counts and sizes in README.md, RUN_IT_YOURSELF.md, RECEIPTS.md and COMMANDS.md agree with the logs.

### Scope, wording, files

- The scope sentence claims exactly what my checks establish: a code of 4308 words, the bounds 4260 and 12620, the mirror cell, #1546 superseded, and no other public code above 4260 found.
- "What the rebuild replays" plainly states that stages 1 to 3 are replayed and that the rounds after 19359 are not.
- Brouwer is credited with the page as source. Piven (#1364), Schrimpf et al. and Andrade-Resende-Werneck are credited for the method. The package states that the start code is hosted with no licence statement and is not copied.
- A search of every package file for start-code rows or hex numbers: the only file with matches is object/A-25-6-9-4308words.txt (3826 words, the disclosed overlap). No file contains the start code as such.
- No file contains "solved", "first ever", "breakthrough" or "world record". "record" appears only in the folder title the-record-we-beat and in a cited paper title.
- No AI system, model or company, host name or local absolute path appears; the only absolute path is the system tool path /usr/bin/time.
- No sentence promises a later addition to the package. "To be sent to A. E. Brouwer after this claim is reviewed" concerns the table, not the package. HOW_WE_FOUND_IT.md is labelled as contributor text, and its non-claim runs are marked as such.

## Problems found

None material. Minor notes:
- rebuild.sh's header comment says "about 1.5 GB" of memory, while README.md, RUN_IT_YOURSELF.md and COMMANDS.md say 1.4 GB. Both round the same measured 1444700 kbytes (1.48 GB decimal, 1.38 GiB).
- COMMANDS.md says "whenever the undo log passes 200000 entries". In the code that test applies only while the walk is below the best solution. This is a slight compression and does not affect the result.
- The object contains 3826 of the start code's 4260 words. This is inherent in a code derived from it, and README.md and RECORD.md state it plainly. I do not count it as including a copy of the start code.

## Reasoning

The object is an explicit list of 4308 distinct weight-9 words of length 25 with minimum distance 6 (d even), verified by my own all-pairs check. 4308 is strictly greater than the lower bound 4260 in the live table cell, which also covers the mirror cell. It does not exceed the upper bound 12620. It is above every value for this cell in Echols, Lysenstoen and the one newer paper found, and above the only other claim in the repository (#1546, 4303). Every checkable statement of fact in the package was true. That covers the provenance and attribution of the start code, the counts read from it, the program behaviour, the logs, the times and the credits. The package claims no more than this.

pass: true
