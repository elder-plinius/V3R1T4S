# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(2,12,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:17:50Z

## 1. The bank entry

Fetched once with curl at 2026-12-08T16:14:29Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder found exactly one entry with id brouwer-mixed-binary-ternary-codes and compared its fields with the text quoted in the brief, as Python string equality:

```
matches 1
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check

Written from the definition before I opened or ran anything in verify-it-yourself/ (I ran the claimant's run_checks.sh only afterwards, on a scratch copy, and did not read check_mixed.py). It skips the `#` line, requires length 14, symbols 0/1 in places 0-1 and 0/1/2 in places 2-13, distinctness, and computes the Hamming distance of every pair (no sampling). Output on object/N-2-12-8-76words.txt:

```
sha256 df2bd543fa1baf68bda84a2b558c02260a4e0e082ab9219bb2122c55b95892f8
M 76 distinct 76 alphabet errors 0
pairs 2850 min distance 8 pairs below d 0
PASS
```

Mutation check of my checker: a copy with a 2 written into a binary place gave `alphabet errors 1 ... FAIL`; a copy with a word at distance 1 from another gave `min distance 1 pairs below d 13 ... FAIL`.

Distance distribution, computed separately: `[(8, 1556), (9, 384), (10, 342), (11, 384), (12, 69), (14, 115)] 2850`, the same as the distribution printed in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## 3. The live table cell and the literature

Fetched once with curl at 2026-12-08T16:14:29Z: https://aeb.win.tue.nl/codes/23codes.html, HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. This is the same sha256 recorded in the-record-we-beat/RECORD.md (fetch 2026-12-08T15:53:28Z), so the page did not change between the claimant's fetch and mine.

Section "d = 8" has a single table. Its header row runs `m\n`, 0 through 14. Row m = 2 holds 13 cells: `1 1 1 1 1 1 2 3 4 7 18 36-48` for n = 0..11, then `<td>75-<font color="purple">134</font></td>` for n = 12. Lower bound 75, upper bound 134 (purple = Litjens SDP bound per the page legend).

Notes on the page naming this cell: "N(2,12,8) ≥ 75 follows by explicit construction due to spaik, 2011-06-26." (link to free1x2.com forum, start=713) and "The bound N(2,11,7) ≥ 75 follows from N(2,12,8) ≥ 75."

The criterion holds word by word: m = 2 >= 1, n = 12 >= 1; 76 explicit distinct words with all pairwise distances >= 8, checked exhaustively by my independent script; 76 > 75 (strictly greater); 76 <= 134; table re-fetched on the day.

Literature: one arXiv search at 2026-12-08T16:15:10Z, https://arxiv.org/search/?query=mixed+binary+ternary+codes&searchtype=all&order=-announced_date_first&size=50, HTTP 200, "Showing 1-10 of 10 results". The only coding-theory paper on mixed binary/ternary codes is arXiv 1606.06930 (Litjens, semidefinite upper bounds, already cited on the page); none of the 10 gives a lower bound for N(2,12,8), let alone one at or above 76. I did not do a separate journal search; the brief asked for the arXiv search only. Note for the record: in the same command I also sent, by a typing error, one unrelated request to an arxiv.org author-search URL whose output I discarded; no URL was requested twice.

## 4. The package text

Scope sentence (README.md, first paragraph under "## What"): 76 distinct words, 2 binary then 12 ternary places, minimum distance 8, above the lower bound 75 and not above the upper bound 134 of the cell as recorded from the 15:53:28Z fetch. Every part of it is established above. It claims nothing beyond the cell.

"## Not claimed" excludes optimality, maximality, other cells derived from this code (relevant, since the page derives N(2,11,7) from this cell), novelty of the method, and says the 75-word code was not used and the code is not yet in the table. Accurate.

Credits: A. E. Brouwer is credited for the table, with the page URL and the [BHÖS] 1998 IEEE paper the page cites. The present lower bound is credited by an exact quotation of the page note (text matches the page after removing tags), with the page and the forum link as source.

No "solved", "first ever", "breakthrough", "world record" or similar in any file (the one grep hit for "solved" is a code comment in how-we-built-it/mk_pslq.py, "solved exactly over GF(K)", about linear algebra, not a claim).

Construction statements, checked by my own script in my scratch folder (group closure from the generators, all 2125764 points):

```
README cycles equal spec.txt generators: True True
order 6
element orders [1, 2, 2, 2, 3, 3]
abelian False
order-3 elements fix b0,b1: True
|PGL(2,11)| 1320
ternary parts in PGL(2,11): True distinct ternary parts 6
N 2125764 orbits 355131 orbit sizes {1: 18, 6: 353520, 3: 1440, 2: 153} admissible orbits 113886 points 679338
object closed under H: True orbits in object 18 sizes {3: 4, 6: 10, 1: 4}
```

So: H has order 6 and is non-abelian (S3), its order-3 elements fix both binary places, its ternary part lies in PGL(2,11) (points 0..10 and infinity, the labelling mk_pslq.py uses), 355131 orbits, 113886 admissible orbits with 679338 points, and the object is a union of 18 orbits (10 of size 6, 4 of size 3, 4 of size 1). All agree with README.md, HOW_WE_FOUND_IT.md and COMMANDS.md. The admissibility test I used is pairwise; the program's "distance from the smallest point" test gives the same count, as expected for an isometry group.

(a) No code by anyone else is in the package: the only 14-symbol word list is the object; the planted-bug files are made at run time from the object.

(b) Run times: the only stated time is 16.2 CPU seconds for the replay (README.md, RUN_IT_YOURSELF.md, COMMANDS.md), equal to the line in how-we-built-it/logs/rebuild-run.log. COMMANDS.md says the original logs record no run times; how-we-built-it/logs/original-run.log indeed has none. My own replay on a scratch copy printed 13.6 CPU seconds, which is not a contradiction of a stated single-replay time.

(c) Counts and settings: step 3833, seed 1, 8000 steps, ILS_STALL 4000, target 76, orbit and candidate counts, ball(d-1)=420036 (I recomputed the radius-7 ball size: 420036) all agree between the logs and the text. My replay of how-we-built-it/rebuild.sh on a scratch copy printed the same lines as rebuild-run.log (`target reached at it=3833`, `done: best=76 words=76`), "group file equals how-we-built-it/spec.txt", "search output equals the object ... byte for byte", PASS. The claimant's run_checks.sh printed the output shown in RUN_IT_YOURSELF.md, ending PASS. Group-file scripts run in my scratch folder: `mk_pslq.py 3 12 8 75 8 1 DIR 0 2 1` wrote 24 files, `... 8 1 DIR 1 2 1` wrote 24, `... 40 2 DIR 0 2 1` wrote 48, and its spec_pgl11_o6_6-6_bs_12.txt is byte-equal to how-we-built-it/spec.txt; groupord.py prints order 6. logs/family-sweep.txt has 63 lines (24 + 24 + 15), every group name in it is among the files the matching command writes, no duplicates, all seed s1 and target 76; the best is 76 (pgl11_o6_6-6_bs_12) and the next best is 72 (two runs), as stated. The tabu tenure "7 to 27, 7 to 12 when at most 1000 candidates" matches orbit_ils.c (`tmax = 7 + (nc>1000?20:5)`). One stated setting cannot be checked from the logs: the sweep log does not record the step count, so "8000 steps" for the 63 sweep runs rests on the text alone; it bears on nothing the criterion needs.

(d) Runs and files outside the package are flagged as such: the original run folders are marked "not included", the edit of the first line of the original log and the earlier build without ILS_INIT are stated plainly, and the submission to Brouwer is stated as future.

(e) Grep over every file for AI system, model and company names, local absolute paths, host names and e-mail addresses found none (the only hits were the word "improved" in orbit_ils.c matching a host-name pattern).

## Problems found

None material. Minor, non-material: the step count of the 63 family-sweep runs is not recorded in logs/family-sweep.txt; the package does not itself record a literature search on the day (my own arXiv search on the day finds no value of N(2,12,8) at or above 76).

## Reasoning

The bank entry's criterion and verification method match the brief character for character. The object is an explicit list of 76 distinct words in {0,1}^2 x {0,1,2}^12 with minimum distance 8, checked over all 2850 pairs by my own script; the live cell reads 75-134, so 76 is strictly above the lower bound and within the upper bound; an arXiv search on the day shows no prior value at or above 76. The package's scope sentence claims exactly this, credits the table's author and the current lower bound's source by exact quotation, and every number I could check against the object, the logs, the scripts and the live page agrees.

pass: true
