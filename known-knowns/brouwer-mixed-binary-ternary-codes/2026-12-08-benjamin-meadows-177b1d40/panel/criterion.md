# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:18:10Z

## 1. Bank entry

Fetched once with curl at 2026-12-08T16:14:28Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json

- HTTP status: 200
- sha256: 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2 (6427050 bytes)
- entries with id `brouwer-mixed-binary-ternary-codes`: 1
- program comparison (Python string equality) with the text quoted in the brief:
  - `success_criterion equal: True`
  - `verification_method equal: True`

## 2. My own all-pairs check (written from the definition before I read verify-it-yourself/)

My scratch-folder script reads the object, skips the one `#` line, requires length 14, alphabet {0,1} in places 1-3 and {0,1,2} in places 4-14, checks distinctness and computes the Hamming distance of every pair (no sampling). Output:

```
sha256 177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6
comment lines 1 bad 0
M 109 distinct 109
pairs 5886 min distance 7 pairs below d 0
```

A second script of mine gives the distance distribution `7:1412 8:1311 9:1160 10:943 11:666 12:265 13:108 14:21`. That matches the distribution in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md. I read the claimant's checker only after this. Its run in a scratch copy of the package (`sh verify-it-yourself/run_checks.sh`) exited 0 and printed the same lines as RUN_IT_YOURSELF.md, ending `PASS`. All three planted bugs were rejected.

## 3. Live table cell and literature

Fetched once with curl at 2026-12-08T16:14:51Z: https://aeb.win.tue.nl/codes/23codes.html

- HTTP status: 200
- sha256: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 (52065 bytes). This is the same sha256 that the-record-we-beat/RECORD.md records for the claimant's fetch at 15:53:28Z, so the page has not changed since.
- Section "d = 7" has 1 table. Its header row is `m\n, 0 … 14`. Parsed by program, row m = 3 reads `1, 1, 1, 1, 2, 3, 4, 7, 16-18, 30-48, 57-112, 108-288`, and column n = 11 has raw html `<td>108-288</td>`.
- Result: lower bound 108, upper bound 288. M = 109 is strictly greater than 108 and not above 288, with m = 3 >= 1 and n = 11 >= 1.
- The page's note on this cell: "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162." The page credits N(0,13,7) ≥ 162 to "explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11". No other note on the page mentions N(3,11,7).

Literature search: one arXiv search at 2026-12-08T16:15:10Z for "mixed binary ternary codes", all fields, newest first, returned HTTP 200 with 10 results. (Before it, I sent one request to a mistyped URL, arxiv.org/a/search, which answered 303. That was a different URL, not a retry.) The only relevant result is 1606.06930, "Semidefinite bounds for mixed binary/ternary codes", which gives upper bounds. No result reports N(3,11,7) at 109 or more.

## 4. Package text

Scope sentence (README.md, first paragraph under "## What"): it claims 109 distinct words in {0,1}^3 x {0,1,2}^11 with minimum distance 7, above the lower bound 108 and not above the upper bound 288 of the cell as fetched at 2026-12-08T15:53:28Z. Every part of that sentence is established by sections 2 and 3. The sentence claims nothing more.

Credits: A. E. Brouwer is credited as the table's author, together with the [BHÖS] 1998 paper that the page cites. The present lower bound is credited by quoting the page's note verbatim, with the page as the source. That note derives the bound from N(0,13,7) ≥ 162, which the page credits to spaik, 2011-06-11, and the README links that construction. The README's "In numbers" line compresses this to "credited on the page to spaik, as a consequence of N(0,13,7) ≥ 162". The substance is right, and the Credits section gives the exact chain.

Banned words: a case-insensitive grep of the whole package for solved, first ever, breakthrough and world record found nothing. "record" appears only as the folder name the-record-we-beat and in "as recorded in RECORD.md".

- (a) No code made by someone else. step 1 starts from the empty code. The scripts contain no word lists: a grep for runs of 12 or more digits 0-2 in how-we-built-it/*.py and *.c found nothing. RECORD.md quotes the page's note, which names the two generators of the N(0,13,7) construction. That is a quotation of the page with attribution, not a copy of the code.
- (b) Run times: README.md, RUN_IT_YOURSELF.md and COMMANDS.md each state "30.0 CPU seconds". how-we-built-it/logs/rebuild-run.log says `CPU seconds of all steps (user+system): 30.0`. COMMANDS.md says correctly that the original logs record no run times. My own replay of rebuild.sh, in a scratch copy, reported 31.1. Every other line of its output was identical to rebuild-run.log, ending "search output equals the object (without its first line), byte for byte" and `PASS`.
- (c) Counts against the logs and the code:
  - orbits 70902, admissible 16912 (337472 points), step 4256, 40000 steps, seed 32: in original-step1.log and rebuild-run.log.
  - 1417176 candidates: equals 2^3·3^11, which I computed.
  - ball(d-1) = 138168: I recomputed it as the sum of C(3,i)·C(11,j)·2^j over i + j <= 6.
  - "target reached at it=4" and seed 2 also at it=4: in the logs.
  - Step 1 code sha256 364a085f…837a: my rerun of step 1 in my scratch folder gave this exact sha256.
  - "removed 3 words of the start code and added 4": the set difference between my step-1 output and the object is 3 removed and 4 added. Confirmed.
  - Group order 20: groupord.py prints `20`. I also derived it by hand: a binary twisted 2-cycle has order 4, the flip on b2 order 2, the negacyclic 10-cycle order 20 and the negation on t10 order 2, so the lcm is 20. The map g in spec-step1.txt matches the prose description.
  - "writes 139 group files": running transfam_tw.py 3 11 7 288 108 DIR 1 in my scratch folder wrote 139 files and printed `# groups: 139`. Its spec_b2_t10_w0123.txt is byte-identical to how-we-built-it/spec-step1.txt.
  - Tabu length 7-27 (7-12 when there are at most 1000 candidates), aspiration only on a new best, restart after S steps without improvement: all match orbit_ils.c (`tmin = 7, tmax = 7 + (nc>1000?20:5)` and the aspiration test `tabu[c]>=it && cur+dl<=best`).
- (d) The only file that is not part of the package is the earlier build of orbit_ils.c used for the original runs without ILS_INIT. COMMANDS.md says so plainly. The planned submission to A. E. Brouwer is stated as future.
- (e) A grep of every file for AI system, model and company names, local host names, absolute paths and e-mail addresses found nothing. The only hits were the substrings "lcm" (a function) and "improved" (a variable).

## Problems found

None material. Minor, informational points:

- The Last-Modified header in RECORD.md (Tue, 08 Dec 2026 13:14:42 GMT) was not checked independently, because my one request did not save headers. The page bytes are identical by sha256, so the recorded cell and notes are the live ones.
- The platform versions stated for the replay (macOS 27.2.1, Apple clang 21.0.0, Python 3.15.2) do not appear in the logs. They are not run times, and the replay reproduces on this machine.
- The "In numbers" line compresses the credit chain, as noted above. The Credits section states it exactly.

## Reasoning

The object passes my own exhaustive check: 109 distinct words with the correct alphabets and minimum distance 7 over all 5886 pairs. The live cell, read from its single d = 7 table, is 108-288, so 109 is strictly above the lower bound and within the upper bound, with m and n both at least 1. My arXiv search on the day finds no larger value. The bank's criterion and method text match the brief exactly. The package's scope sentence, credits, counts, run times and file statements all agree with the logs, the code, my reruns and the live page. It uses no banned words, contains no copy of another party's code and leaks no identifying paths or names.

pass: true
