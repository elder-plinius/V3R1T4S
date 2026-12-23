# CRITERION verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T04:46:37Z

## 1. Bank entry

- `curl` of https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-23T04:40:34Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- I compared the entry with id `constant-weight-codes` to the brief's quoted text using a program (Python string equality): `success_criterion equal: True`, `verification_method equal: True`.

## 2. My own all-pairs check (written from the verification method before I read verify-it-yourself/)

- object/A-25-6-11-8847words.txt: sha256 d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0, 8848 lines (one `#` header and 8847 rows of 25 characters).
- My script (in my scratch folder) stores each word as a Python int and checks length 25, alphabet 0/1, popcount == 11, distinctness, and popcount(x ^ y) for all pairs. Output: `M 8847 weights all 11 distinct 8847 min distance 6 pass True`. A second script counted the pairs explicitly: `pairs 39130281 expected 39130281`. Full distance distribution: `6:675517 8:2747990 10:8166972 12:12235804 14:9813593 16:4418146 18:963038 20:107794 22:1427`, which equals the distribution in RUN_IT_YOURSELF.md and RECEIPTS.md.
- After that I ran the claimant's `sh verify-it-yourself/run_checks.sh`. It printed the same distribution, then `PASS`; all three planted bugs were rejected, and the last line was `PASS`.

## 3. Table cell, mirror, papers, repository

- `curl` of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-23T04:40:36Z: HTTP 200, 133813 bytes, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf. This is the same sha256 and size that the-record-we-beat/RECORD.md records, so the page has not changed since the claimant's fetch. Cell as it appears in the page source (section "Bounds on A(n,6,w)", row 25, column w=11): `<td><a href="cwc/d6/a25.6.11.8817H">8817</a><sup>Smi</sup>-24630</td>`. The label entry reads "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes." Lower bound 8817, upper bound 24630.
- 8847 > 8817, a margin of 30. 8847 <= 24630. d = 6 is even.
- Mirror cell A(25,6,14): the table has columns w = 4..14 but fills each row only up to w <= n/2 (row 25 stops at w = 12), so A(25,6,14) is not listed separately. Complementing every word gives the same bound for it. The package says this: README "## What" and RECORD.md.
- Echols, arXiv:2608.13906 (PDF fetched at 2026-12-23T04:42:42Z, HTTP 200). I parsed Table 1 by program and got 124 rows, the number the abstract states. Its rows with d = 6 are (21,6,5), (43,6,5), (44,6,5), (54,6,5), (55,6,5), (56,6,5), (58,6,5), (59,6,5), (30,6,6), (34,6,6), (35,6,6), (20,6,8) and (22,6,8). None is (25,6,11) or (25,6,14).
- Lysenstoen, arXiv:2607.19550 (PDF, HTTP 200). Its results are A(23,6,10) >= 2979, A(24,6,10) >= 4214, A(23,6,11) >= 3539 and A(24,6,8) >= 1855. It mentions A(25,6,8) only as a negative result and gives no value for (25,6,11) or (25,6,14).
- GitHub search API, one request each (2026-12-23T04:43:08Z, both HTTP 200):
  - "A(25,6,11)": 8 hits. The claims on this cell are #1371 (DenysPiven, opened 2026-12-08, open, draft, 8761), #567 (DrZuzzjen, opened 2026-10-19, open, draft, 8734) and #437 (calgulbenkian, opened 2026-10-18, closed 2026-11-03, not merged, 8720). The other five hits are claims on A(26,6,11).
  - "A(25,6,14)": 2 hits, #1371 and #437.
  - Authors, dates, states and sizes all match README "## Compared to" and RECORD.md. Every value is below 8847.
- TROPHY_CASE.md (HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): row 8 is A(25,6,11) >= 8718, as the package states.
- Further checks of side statements:
  - PR #1364: author DenysPiven, opened 2026-12-07, which matches the credit.
  - https://github.com/DenysPiven/constant-weight-codes codes/d6 holds a25.6.11.8734 and a25.6.11.8761 and nothing larger for this cell or its mirror.
  - The 8761-word object of PR #1371 shares 1 word with this object, and 25 when its coordinates are reversed, which matches RECORD.md.

## 4. Statements of fact in the package

Start code (https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H, fetched once, HTTP 200, 70545 bytes):
- sha256 e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df, as stated.
- Its first line is `$BASE=16`, then 8817 hexadecimal lines. There is no other text, so it carries no licence statement.
- My own decoding (each number as its 25-digit binary expansion) gives sha256 21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e, as stated. The decoded code is valid: 8817 distinct words of weight 11, minimum distance 6.

Structure counts (my own program, independent of structure.py and using a different bit order) match how-we-built-it/logs/structure-of-start-code.txt exactly:

| map or group | order | words in full orbits |
|---|---|---|
| T | 5 | 8085 |
| L | 5 | 8030 |
| Q | 5 | 6740 |
| B | 5 | 5165 |
| T,L | 25 | 7350 |
| T,L,Q | 125 | 5375 |
| T,B,L | 125 | 3500 |
| T,L,Q,B | 625 | 1875, which is exactly 3 orbits of size 625 |

- Per-block shifts: the 124 non-trivial quadratic shifts keep 7623 to 8461 words, and the other 3000 keep at most 242.
- The start code contains exactly 3 full <T,L,Q,B> orbits, as the package says.

Shared words and orbit counts:
- The object shares 4 words with Smith's code, and 0 when the coordinates are reversed, as stated. None of the object's words lies in the 3 incumbent orbits.
- Burnside count of the orbits of weight-11 words under <T,L,Q,B> (order 625): 7176. The orbit sizes 6x25 + 48x125 + 7122x625 add up to 4457400 = C(25,11).
- The object is not invariant under G: only 1875 of its 8847 words have their whole orbit in the object. This matches "The result is not invariant under G".

No copy of the start code in the package:
- I scanned every file for the start code's hex numbers and 25-bit rows, in both coordinate orders.
- The only hits are the 4 shared words in the object, so the package does not contain the start code or a large part of it.
- The package says the code is hosted on A. E. Brouwer's site with no licence statement and that rebuild.sh downloads it.

Credits:
- The table's author, A. E. Brouwer, is credited with the page URL as the source.
- The start code's author is credited as "Warren Smith (label Smi in the table ...)", which matches the label entry, with the URL of the start code.
- What was taken from his code is stated correctly: the block structure, T, L, Q and B (by the counts above), the 3 full orbits as the start of stage 1, and the 4 shared words.
- The method's sources are credited: PR #1364, Schrimpf et al. 2000, and Andrade, Resende and Werneck 2012.

Wording and scope:
- No file uses "solved", "first ever", "breakthrough" or "world record". The only hit for "record breaking" is the title of the cited Schrimpf et al. paper.
- The scope sentence (first paragraph under "## What") claims 8847 words, weight 11 and distance 6, exceeding the lower bound 8817 and not exceeding 24630. It also says the code exceeds every claim on this cell in this repository (the largest 8761) and every public code found. All of this is established above.

Run times (a):
- The rebuild log runs from 03:49:12Z to 04:20:22Z, that is 31 min 10 s, as COMMANDS.md says.
- The last `times` line is 23m4.77s user plus 1.02s system, which is 1385.8 CPU seconds (README, RUN_IT_YOURSELF.md, COMMANDS.md).
- Stage 1 used 5m15.45s user CPU (RUN_IT_YOURSELF.md).
- The 6.32 s for run_checks.sh appears only in RECEIPTS.md and README. It is a laptop timing that no log records, and the two files agree.

Log extracts:
- The rebuild output in RUN_IT_YOURSELF.md and in RECEIPTS.md is byte-identical to logs/rebuild-run.log once the `thread ...` and `round ...` progress lines are removed (checked with `cmp`).
- The stage-1 lines of the rebuild log are the same set of lines as logs/original-orb2-run.log (sorted `cmp`).
- Every `start M`, `fill`, `IMPROVE` and `round` line of stage 2 in the rebuild log equals the original log up to round 1310 (`cmp`).
- The IMPROVE list in COMMANDS.md matches the log.

Code (b), from reading orb2.cpp, rr.cpp and cwlib.hpp:
- Pattern ruin uses 1 + rng()%8 coordinates, so 1 to 8, with up to 400 draws, the closest draw otherwise, cut to the upper limit.
- The region size runs from fmin·M (int(0.005·8847) = 44) to fmax·M (265). The cap 2e7/5160 = 3875 does not bind. The ball of 5160 words equals 1 + 11·14 + 55·91.
- An exact maximum-independent-set search is used up to 64 vertices. Otherwise the iterated local search runs `iters` perturbations and stops early only when the solution holds every vertex.
- Fill tests all C(25,11) = 4457400 words and uses 10·iters.
- A region is replaced when the new set is not smaller.
- `--rounds` only bounds the round loop and goes into the header. rr reads no clock and uses no threads.
- orb2 seeds each thread with mt19937_64(S·1000003 + t). With `--start both`, even threads start from the incumbent and odd threads from the empty set. 200000/20000 gives 10 chunks, numbered 0 to 9 in the logs.
- cwlib64.hpp differs from cwlib.hpp only in the 64-bit adjacency offsets (diff).
- The sha256 values of all four source files match COMMANDS.md.

Other checks (c) and (d):
- No file names an AI system, model or AI company, a host name, a local absolute path or an e-mail address (grep).
- Runs outside the claim appear only in HOW_WE_FOUND_IT.md, which is titled "contributor text, unverified" and says that only the two runs in COMMANDS.md belong to the claim.
- Not independently recomputed, and not needed for the criterion because the object was checked directly:
  - stage 1's internal numbers (4830 self-compatible orbits, 6145610 edges, the 13-orbit 8125-word code and its disjointness from Smith's code);
  - the statement that rr.cpp is byte-identical to the copies in PRs #1460, #1517 and #1544.
  
  The original log and the rebuild log agree on the stage-1 numbers.

## Problems found

Minor, not material to the claim:
1. The header comment of how-we-built-it/rebuild.sh says "Stage 1 uses 3 threads for about two minutes". The logged stage-1 block took 6 min 12 s of wall time (03:49:12Z to 03:55:24Z, including download and compile, at nice 12) and 5m15.45s user CPU. The estimate is low, but it is a comment in a script, not a stated result. The run times in README, RUN_IT_YOURSELF.md, RECEIPTS.md and COMMANDS.md are correct.
2. HOW_WE_FOUND_IT.md ends its run account with "longer runs from the best of these results were to follow". README "## Not claimed" says the code "is to be sent to A. E. Brouwer after this claim is reviewed". Both describe intentions outside the package. Neither promises an addition to the package, so I do not count them as violations.

Procedural notes on my own review:
- After the single GET, I sent one extra HEAD request to Andw.html by mistake and discarded its output.
- I ran a read-only `git rev-parse` in the package folder by mistake. It reported "not a git repository".
- run_checks.sh was run from the package folder. Its planted-bug copies go to a system temp folder, and the package listing is unchanged.
- No remote machine was used.

## Reasoning

Each element of the bank criterion holds for this object:
- an explicit list of M = 8847 distinct weight-11 words of length 25;
- every one of the 39130281 pairs at distance >= 6, with d = 6 even;
- M strictly greater than the live table's lower bound of 8817 (the page is byte-identical to the claimant's snapshot);
- the mirror cell is accounted for by complement;
- no value for this cell in Echols or Lysenstoen;
- M not above the upper bound 24630;
- M above every claim on this cell in the repository (8720, 8734, 8761) and the 8718 in TROPHY_CASE.md.

The package's statements of fact that I could check against the object, the start code, the logs, the source code and the live pages are true. The credits are complete and accurate, the start code is not copied, and the scope sentence claims no more than is established. The two minor items above do not overstate anything material.

pass: true
