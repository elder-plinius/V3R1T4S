# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(4,10,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:55:14Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-07T20:52:41Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- A script in my scratch folder found exactly one entry with id brouwer-mixed-binary-ternary-codes and compared both fields with the brief's quoted text by string equality: `success_criterion equal: True`, `verification_method equal: True`.

## 2. My own all-pairs check (written from the definition before I read verify-it-yourself/)

My script reads object/N-4-10-7-89words.txt, skips the `#` line, and requires every word to have length 14, symbols 0/1 in places 1-4 and 0/1/2 in places 5-14. It then checks that the words are distinct and computes the Hamming distance of every pair, with no sampling. Output:

```
sha256 c1059f1e64583aa60391bd93af0a339cb085d88ffce4c6f22dbdbb894508fac2
M 89 bad 0 distinct True
pairs 3916 mindist 7 violations 0
```

The sha256 matches the brief and README.md. As a mutation check I made a copy in my scratch folder with one word replaced by a near-copy of another. My checker then reported `mindist 1 violations 9`, so it does detect a broken code.

I also computed the distance distribution independently: `7:1150 8:834 9:814 10:470 11:394 12:194 13:60`. This matches RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## 3. The live table and literature

- Fetched https://aeb.win.tue.nl/codes/23codes.html once with curl at 2026-12-07T20:52:56Z: HTTP 200, 51986 bytes, sha256 c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1. This is identical to the sha256 and Content-Length recorded in the-record-we-beat/RECORD.md (claimant fetch 20:43:32Z), so the page had not changed.
- In section "d = 7", the header row reads `m\n, 0, 1, ..., 14`, with rows indexed by m (binary) and columns by n (ternary). A parser in my scratch folder gives row m=4 as `['1','1','1','2','2','3','6','14','24-36','48-96','86-224']`, so the n=10 cell is `86-224`. I also read it in the page source as `<td>86-224</td>`.
- 89 > 86 (strictly greater) and 89 <= 224 (not above the upper bound). Here m = 4 >= 1 and n = 10 >= 1.
- The page's notes for this cell: "The bound N(4,10,7) ≥ 84 follows by explicit construction due to spaik, 2012-04-17." and "The bound N(4,10,7) ≥ 86 is due to Ben Meadows, 2026-11-22."
- Literature: I ran one arXiv search, https://arxiv.org/search/?query=mixed+binary+ternary+codes&searchtype=all&order=-announced_date_first&size=50, at 2026-12-07T20:53:13Z (HTTP 200, "Showing 1–10 of 10 results", newest submission 1 October 2026). The only coding-theory hit on mixed codes is 1606.06930, "Semidefinite bounds for mixed binary/ternary codes", which is an upper-bound paper. The page contains no string "(4,10,7)". No source found gives N(4,10,7) >= 89.
- Procedural note: in the same shell command I also sent one stray request to a different arXiv URL (an author-search path, which answered 303). That URL was not retried and was not used for anything.

## 4. Package text

Reproduction and counts:
- how-we-built-it/rebuild.sh, run on a copy of the package in my scratch folder (Apple arm64, clang; package itself untouched): group file equal to how-we-built-it/spec.txt, `orbits: 47270`, `admissible orbits: 7116 (141866 points)`, `ball(d-1)=108336`, `target reached at it=110`, `done: best=89 words=89`, `search output equals the object (without its first line), byte for byte`, `PASS`. The CPU time on my machine was 0.4 s. The logged 2.1 s was on a different machine and is the figure shown in how-we-built-it/logs/rebuild-run.log.
- Independent orbit computation (my own script implementing the map g exactly as README.md describes it): order of g 20, 944784 points, 47270 orbits, 7116 admissible orbits with 141866 points, ball size 108336. The object is closed under g and is a union of 7 orbits (sizes 1, 4, 4, 20, 20, 20, 20). Every count in README.md, COMMANDS.md and HOW_WE_FOUND_IT.md agrees with this.
- how-we-built-it/groupord.py prints 20 for spec.txt. Running transfam_tw.py `4 10 7 224 86 DIR 1` in my scratch folder writes 169 group files, and spec_b4_t10_w1.txt is byte-equal to spec.txt.
- orbit_ils.c contains no clock call. It uses a xorshift generator, tabu tenure 7 to 7+20 = 27 when there are more than 1000 candidates, restart after ILS_STALL steps without improvement, and qsort of the output. This agrees with COMMANDS.md.
- Logs: original-run.log shows seed 1, 8000 steps, target 87, `target reached at it=110`, `best=89`. Each of seed2 to seed7 shows 30000 steps, target 95, and `done: best=89`. family-sweep-seed1.txt has 122 result lines. The best is 89 (b4_t10_w1), and the next best values are 88 (one group) and 86 (three groups). family-sweep-jobs.txt has 171 lines, all with seed 1, 8000 steps and target 87. The original logs contain no run times, as COMMANDS.md says.
- Run times: the only run time stated in README.md, RUN_IT_YOURSELF.md and COMMANDS.md is 2.1 CPU seconds for the replay, which matches logs/rebuild-run.log. The phrase "seconds on a laptop" for the checker is consistent with my timing: 0.21 s real.
- The claimant's checker (read and run only after my own checks, on the scratch copy) prints the same output as RUN_IT_YOURSELF.md and ends with `PASS`.

Scope, credits and wording:
- Scope sentence (first paragraph under "## What"): 89 distinct words, 4 binary + 10 ternary places, minimum distance 7, above 86 and not above 224 of the cell recorded from the 20:43:32Z fetch. Every part of this is established above, and it claims nothing more.
- "## Not claimed" disclaims the following: optimality, other cells, method novelty, maximality, and any use of the 86-word code. The rebuild command sets no ILS_INIT, which is consistent with starting from the empty code. The statement that m + n = 15 cells are outside the tables is true (the d = 7 grid covers m + n <= 14).
- Credits: the table's author is credited with the page URL and the 1998 paper that the page cites. The present lower bound 86 is credited by quoting the page's note exactly ("The bound N(4,10,7) ≥ 86 is due to Ben Meadows, 2026-11-22."), with the page named as the source. I checked this quote character for character against the fetched page.
- No "solved", "first ever", "breakthrough", "world record" or similar wording appears (grep found none).
- (a) The only file in the package with code words is the 89-word object. There is no copy of anyone else's code.
- (e) A grep for AI system, model and company names, local absolute paths and host names found nothing. The only matches for host-like strings were the identifiers `lcm` and `improved` in source code.

## Problems found

- Minor inconsistency, not material: logs/family-sweep-jobs.txt lists 171 queued runs, but only 164 of them belong to the 169 group files written by the stated command `transfam_tw.py 4 10 7 224 86 DIR 1`. Seven queued groups (b1_t3-3-3_wT5T6T7, b1_t9_wT3, b2_t6-3_w34T5T6, b2_t6-3_wT5T6, b2-2_t6-3_wT5T6, b3_t3-3-3_wT6T7T8, b3_t9_wT4) are translation-twist groups that this command does not write, and with `--tt 1` the command does not write them either. Five members of the family (b1_t1_w01, b1_t1_w1, b1_t2_w2, b1_t2-2_w3, b2_t1_w12) were not queued. The package does not explain this. None of the 7 extra groups has a result line, all 122 result lines are in the 169-file family, and the sentence about the file ("lists the 171 runs queued") is literally true. This affects only the side record of other runs and has no effect on the object or the claim.
- Otherwise none.

## Reasoning

The bank text matches the brief exactly. The object is an explicit list of 89 distinct words in {0,1}^4 x {0,1,2}^10, and my own exhaustive check shows all 3916 pairwise distances are >= 7. The live table cell, fetched on the day and byte-identical to the claimant's snapshot, is 86-224, so 89 is strictly above the lower bound and within the upper bound. My arXiv search on the day found nothing at or above 89. The package's counts, steps, seeds and run time agree with the logs, with my independent recomputation and with a byte-for-byte rebuild. The scope sentence claims no more than is established, credits are exact, and no banned wording or identifying strings appear. The one inconsistency (the job list's 7 extra queued groups) is in the auxiliary sweep record and does not overstate anything material.

pass: true
