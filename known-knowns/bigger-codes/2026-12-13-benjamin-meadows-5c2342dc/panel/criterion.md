# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-14T05:05:39Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-14T04:59:46Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. A program compared its `success_criterion` and `verification_method` with the text quoted in the brief: both `identical`, character for character.

## 2. My own all-pairs check

I wrote this check from the verification method before I opened verify-it-yourself/. Words are stored as Python ints. It asserts that every word has popcount 11 and that the words are distinct, then computes popcount(x ^ y) for all M(M-1)/2 pairs (my scratch folder, mycheck.py).

```
object/A-26-6-11-12741words.txt
sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207
M 12741
min_distance 6 pairs 81160170
ok
```

My own distance histogram is `6:987426 8:4592201 10:14722437 12:24490660 14:22036202 16:11156471 18:2815084 20:345873 22:13816`, the same as the claimant's. I then ran the claimant's verify-it-yourself/run_checks.sh on a copy of the package in my scratch folder. It printed `PASS` (all three planted bugs were rejected) in a wall time of 12.02 s; the package states 11.6 s.

The same check on how-we-built-it/start-12734words.txt gave sha256 5c0e18014fedfee5d2c773b6bca3d9e78abeedcd1c146ad14d69a95533470476, M 12734 and minimum distance 6.

## 3. Table cell, papers, other claims

- I fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-14T04:59:47Z: HTTP 200, 133358 bytes, sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d. This is byte for byte the page recorded in the-record-we-beat/RECORD.md (same sha256 and Content-Length).
- In the section "Bounds on A(n,6,w)", row 26, the column headed w = 11 (columns run 4..14) reads `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`. Label entries on the page: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."; Mo is B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195.
- Result: 12724 < 12741 <= 42017, d = 6 is even, and the margin is 17. The table lists only w <= n/2, so the mirror cell A(26,6,15) is the same cell by complement. The package states this in README.md and RECORD.md.
- Echols, arXiv:2608.13906 (v1 only): the d = 6 entries of Table 1 cover w = 5, 6 and 8 only, with no n = 26, w = 11 entry. Lysenstoen, arXiv:2607.19550 (v1 only): no A(26,6,11) value in the text. The package says neither paper lists a value above 12504, and that is true: neither lists any value for the cell. I also searched the arXiv API for newer constant-weight-code papers. Of these, 2610.24025 and 2611.24958 improve other cells and contain no A(26,6,11) or A(26,6,15) value.
- I read each pull request once through the GitHub API at 2026-12-14T05:00:31Z to 05:00:34Z (all HTTP 200):
  - #1364: DenysPiven, 12544, opened 2026-12-07, closed 2026-12-10, draft, not merged.
  - #1384: DenysPiven, 12723, opened 2026-12-08, closed 2026-12-10.
  - #1396: masoud-al, 12724, opened 2026-12-09, open (draft).
  - #1425: TheBenMeadows, 12726, opened 2026-12-11, merged 2026-12-14T13:41:56Z (the previous best for this cell in the repository; the object exceeds it by 15 words).
  - #1439: DenysPiven, 12727, opened 2026-12-12, open as of 2026-12-15T15:20:18Z.
  - #1445: TheBenMeadows, 12728, opened 2026-12-12, closed 2026-12-13T17:26:56Z.
  - #1448: TheBenMeadows, 12729, opened 2026-12-13, closed without merging on 2026-12-14T05:19:06Z (as of 2026-12-15T15:20:18Z).
- The closing comments read "Superseded by #1396 (a larger code for the same cell)." on #1364 and #1384, and "Superseded by #1448 (12729 words)." on #1445.
- A search of the repository's pull requests for "A(26,6,11)" returned 9. The largest is 12729, and 12741 exceeds it.

## 4. Package statements

**Shared-word counts.** I downloaded the hosted codes 12504H, 12724H and 8733H (each sha256 equals the one in RECORD.md) and the objects of #1316, #1396, #1425, #1439, #1445 and #1448. I converted hexadecimal to rows by left-padded binary expansion. Counts for the object:

| compared with | words shared | as stated? |
|---|---|---|
| start-12734 | 12311 | yes |
| #1448 (12729) | 12160 | yes |
| #1445 (12728) | 12044 | yes |
| #1425 (12726) | 12021 | yes |
| hosted 12504 (and #1316) | 10025 | yes |
| 8733 lengthened by 0 | 8392 | yes |
| hosted 12724 (and #1396) | 9051 | yes |
| #1439 | 26 as written, 9002 with coordinates reversed | yes ("26 as the two files are written") |

Also as stated: hosted 12504 vs lengthened 8733 shares 8608, hosted 12724 equals #1396 (12724 shared), and hosted 12504 equals #1316's object.

**Item (a), no copies.** start-12734words.txt shares 10095 words with the hosted 12504 code, 9094 with #1396's 12724-word code, 27 as written (9043 reversed) with #1439, and 12324 with #1448 (the claimant's own code). At most 9094 of its 12734 words appear in any code by someone else, so it cannot be a copy of another person's code. No third-party code file is included in the package.

**Item (b), run times.**
- rebuild-run.log runs from 00:56:56Z to 04:42:17Z (3.76 h, stated "about 3.8 hours"). CPU is 221m9.788s user + 0m11.448s system = 13281.2 s (stated "about 3.7 hours").
- stage5-replay-run.log runs from 17:18:11Z to 22:28:34Z (5.17 h). CPU is 310m3.621s + 0m14.766s = 18618.4 s.
- The stage-1 CPU times (7.9, 501.7, 519.1, 9.9) match logs/original-tabu-runs.tsv.
- The checker time of 11.6 s matches RECEIPTS.md.

**Item (c), counts and code.**
- cwbst.cpp line 115 sets k = (long)min(2e6, 4e9/basem). C(26,11) x M exceeds 4e9, so the sample branch applies, giving 319897, 319872, 319846 and 319820 for M = 12504..12507, as stated.
- In rr.cpp, lo = max(1, 0.03M) and hi = min(0.12M, 2e7/ball). ball_size = 1 + 165 + 5775 = 5941, the number stated. The pattern ruin uses 1..8 coordinates; the ball ruin takes the words sharing the most ones with a random code word. Over 1000 progress lines in the original logs, the ruin fraction ran from 0.0300 to 0.1098 and none fell outside [lo, hi].
- `--iters` defaults to 20000. The undo rule (gap >= 2, or 1 with probability 1/2) and the (1,2)-swaps with forced insertion of the oldest of four random non-solution vertices match cwlib.hpp. One detail is left out: an undo also happens when the log exceeds 200000 entries. This is immaterial.
- `--rounds` only bounds the loop and is written into the header (rr.cpp lines 183-193). read_code drops text after `#`.
- Every IMPROVE, round and start line of rebuild-run.log equals the original seed-13 log up to round 11082 (118 lines). The same holds for stage5-replay-run.log against the seed-11 log up to round 16297 (168 lines). Every improvement round named in the text (stages 2 to 6, including 16891 for 12727) matches the logs.
- rr.cpp, cwlib.hpp, cwbst.cpp and chain.tsv have the same sha256 as the files in the #1448 package at the cited commit.
- The public replay logs cited in README.md say what the package says they say:
  - #1425's full-chain-replay.log has every tabu output "as recorded", step 1 with "steps 0", and the stage-2 sha256 771ca80c...
  - #1448's rebuild-run.log ends with the 12728-word sha256 43f8fbcb... and `PASS`.
- The hosted 12504 code admits 001F003F (weight 11, minimum distance 6 to all 12504 words), as #1364 observed.

**Item (d), runs and promises.** The scope sentence states the cell, the bounds, the margin over the table and that M exceeds every claim in the repository. README.md, RUN_IT_YOURSELF.md and COMMANDS.md say plainly that rebuild.sh replays stage 6 only, that stage 5 was replayed separately, and that stages 1 to 4 are not replayed by this package. The only forward-looking sentence is that the code "is to be sent to A. E. Brouwer after this claim is reviewed". That is an outside action, not a promised addition to the package.

**Item (e), names, paths and wording.** No file names an AI system, model or company, a host name or a local absolute path. None of the words "solved", "first ever", "breakthrough" or "world record" appear.

**Credits.**
- The table and its authors are credited, with the page as source.
- #1364's observation and ruin-and-recreate method are credited, and so are #1384, #1396 and #1439, with authors, dates, sizes and states correct.
- The package says its search is a separate implementation started from its own 12508-word code.
- The method sources are credited: Schrimpf et al.; Andrade, Resende and Werneck; Rosin's CWBC (MIT notice in LICENSE-CWBC); Echols.
- Ancestry: the start code goes back to #1316 (the claimant's own) and from there to Jiang Chang's 8733-word A(25,6,11) code, which is credited. #1316's README confirms that chain and the 8608 count.

## Problems found

None material. Minor points:

1. The header comment of how-we-built-it/logs/stage5-replay.sh tells the reader to run it as `sh how-we-built-it/rebuild.sh`, and the script reads files that are not in this package. COMMANDS.md explains this, and the repeat recipe uses the public #1448 object.
2. Today's page no longer shows the 8733 code in the A(25,6,11) cell (now 8761, label Piv). The credit to Jiang Chang is consistent with the Cha label entry ("Several upper and lower bounds ... email 2026-11-10") and with #1316, and the package itself notes the current value.
3. Several facts cannot be checked from a public page: that stage 1 took place on 2026-11-30/12-01, and that the stage-2 original output had sha256 6695194e... Neither is needed for the criterion.

## Reasoning

The object is a valid (26,6,11) constant-weight code of 12741 words. 12741 is strictly greater than the live table's lower bound of 12724 (the mirror cell is the same entry) and does not exceed the upper bound of 42017. Neither named paper, nor any newer arXiv paper I found, gives a value for the cell, and 12741 exceeds every claim in the repository (largest 12729). The bank's criterion and verification method match the quoted text exactly. Every checkable count, round number, sample size, time, hash, credit and state in the package agrees with the object, the logs, the source and the public pages, and the package states its limits plainly.

pass: true
