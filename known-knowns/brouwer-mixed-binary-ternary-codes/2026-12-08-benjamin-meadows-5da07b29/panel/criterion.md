# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(9,4,4)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:17:52Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-08T16:14:26Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder found exactly one entry with id brouwer-mixed-binary-ternary-codes and compared its fields with the text quoted in the brief by string equality:

```
matches: 1
success_criterion identical: True len 435 435
verification_method identical: True len 138 138
```

## 2. My own all-pairs check (written from the definition before I read verify-it-yourself/)

My checker reads object/N-9-4-4-576words.txt, skips the one `#` line, requires 13 characters per word, 0/1 in places 1 to 9 and 0/1/2 in places 10 to 13, checks distinctness, and computes the Hamming distance of every pair in a plain double loop (no sampling).

```
sha256 5da07b29bb7ef9a34999c9d3b635f0a03474332c4636cf2602b39bb348e9a752
comment lines 1 alphabet/length errors 0
M 576 distinct 576
pairs 165600 expected 165600 min distance 4 pairs below d 0
```

Mutation check of my checker on scratch copies: one binary place changed so that a word moved closer gave `min distance 3 pairs below d 18`; a 3 in a ternary place and a 2 in a binary place each gave `alphabet/length errors 1`; a duplicated line gave `distinct 576` of `M 577` and `min distance 0`. So the checker goes red on each planted fault.

My own distance distribution, `4:19008 5:6912 6:37440 7:20160 8:49824 9:14976 10:12096 11:4032 12:1152`, equals the one printed by the claimant's check_mixed.py, which I ran only after my own check (it printed PASS). Its planted-bug script, run with its temporary folder in my scratch folder, rejected all three planted bugs and printed PASS.

Structure, checked independently from the README's description of the map g (my own code, not the package's): g has order 8 on {0,1}^9 x {0,1,2}^4 (41472 points), 5184 orbits all of size 8, 4800 admissible orbits (38400 points), and the object is a union of 72 whole orbits.

## 3. Live table cell and literature

One plain curl request to https://aeb.win.tue.nl/codes/23codes.html at 2026-12-08T16:14:27Z: HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. This is the same sha256 as recorded in the-record-we-beat/RECORD.md for the claimant's fetch at 15:53:28Z, so the page has not changed since.

Section "d = 4" has two tables. The first one's header row reads `m\n 0 1 2 3 4 5 6 7`; row m = 9 holds `20`, `40`, `96-100`, `256-272`, then for n = 4 the cell `<td>573-<font color="red">768</font></td>`. Lower bound 573, upper bound 768.

- 576 > 573: strictly greater, margin 3.
- 576 <= 768: not above the upper bound.
- m = 9 >= 1, n = 4 >= 1.

Notes on the page that name this cell: "The bound N(9,4,4) ≥ 548 follows by explicit construction due to PFPGU, 2012-05-21." and "The bounds N(9,4,4) ≥ 573, N(10,4,4) ≥ 1104, ... are due to Oscar Sanchez." (no date, no construction link).

Literature: one arXiv search at 2026-12-08T16:17:22Z (query "mixed binary ternary codes", all fields, sorted newest first), HTTP 200, 10 results. The only one about mixed binary/ternary codes is 1606.06930 "Semidefinite bounds for mixed binary/ternary codes" (upper bounds). No result mentions N(9,4,4) or a value from 574 to 579. Nothing found at or above 576.

## 4. The package's statements

Scope sentence (README.md, first paragraph under "## What"): a list of 576 distinct words, 9 binary then 4 ternary places, minimum distance 4, exceeding the lower bound 573 and not exceeding the upper bound 768 of the cell as recorded from the fetch at 2026-12-08T15:53:28Z. Every part of it is established above, and it claims nothing more.

Credits: the 573 bound is credited to Oscar Sanchez "on the page", with the note quoted verbatim in RECORD.md, and the package says correctly that the note gives no date and no construction; the earlier 548 is credited to PFPGU, 2012-05-21, as on the page. The table is credited to A. E. Brouwer with its source paper (Brouwer, Hämäläinen, Östergård, Sloane, IEEE Trans. Inform. Theory 44 (1998) 140-161), which matches the page's header. No "solved", "first ever", "breakthrough", "world record" or similar wording appears (grep, no hits). "## Not claimed" states non-optimality, single cell only, no new method, no maximality and no exactness of the search's limit, and that the 573-word code was not used.

(a) No copy of anyone else's code: the package holds one word list (the object); the other files are the group file, scripts, logs and text. No 573- or 548-word code is included.

(b) Run times: README.md, RUN_IT_YOURSELF.md and how-we-built-it/COMMANDS.md each state 0.7 CPU seconds for the replay; how-we-built-it/logs/rebuild-run.log says `CPU seconds of all steps (user+system): 0.7`. COMMANDS.md says the original logs record no run times, which is true of all of them. No other run time is stated.

(c) Counts and settings, checked against the logs and by running the code in my scratch folder:
- `transfam_tw.py 9 4 4 768 573 DIR 1 --nu 2 --tt 1` wrote 930 group files (`# groups: 930`), as COMMANDS.md states; its spec_b4-4_t2-2_w123.txt is byte-identical to how-we-built-it/spec.txt; `groupord.py` on spec.txt prints 8.
- `transfam.py 9 4 4 768 573 DIR 1 --nu 2` wrote 568 files. Of the generated files, 45 (transfam.py) and 60 (transfam_tw.py) have binary cycle type (4,4), as stated.
- logs/family-sweep-jobs.txt: 60 lines, 30 `a_` and 30 `b_`, all seed 1, 20000 steps, early stop 574; every listed group file is among the files my rerun of the two scripts produced. logs/family-sweep-seed1.txt: best 576 for `b_b4-4_t2-2_w123`, next best 528, as stated.
- logs/same-cycle-type-jobs.txt: 105 lines (45 `a`, 60 `b`), seed 1, 20000 steps, target 769; the sweep's top two are 576 for the chosen group and for the same group with `_u000011110`, as stated.
- I compiled how-we-built-it/orbit_ils.c in my scratch folder and ran `ILS_ALG=3 ILS_STALL=4000 orbit_ils spec.txt 1 20000 code.txt 574`: its output equals logs/original-run.log apart from the log's command line (orbits 5184, admissible 4800 / 38400 points, target reached at it=1281, best 576), and code.txt equals the object without its first line, byte for byte. The two 60000-step commands given in HOW_WE_FOUND_IT.md (seeds 1 and 2, stall 8000, target 769) reproduced logs/seed1-60000steps.log and logs/seed2-60000steps.log exactly (diff empty).
- The description of the search in COMMANDS.md (add a largest free non-tabu orbit; else the best swap with an orbit that conflicts with exactly one code orbit, tabu allowed only for a new best; else drop a random code orbit; tabu tenure 7 to 27, or 7 to 12 with at most 1000 candidates; xorshift seeded from SEED, no clock) agrees with the ILS_ALG=3 branch of the code.
- The generator in spec.txt matches the README's description of g (b0 to b3 cycled; b4 to b7 cycled with the flip on b7 to b4; b8 fixed; t0/t1 and t2/t3 swapped with negation on t1 to t0 and t3 to t2).

(d) Runs and files outside the package are named as such: the original run folders are marked "(not included)", and the earlier build of orbit_ils.c without the ILS_INIT option is said plainly.

(e) Greps over every package file for AI systems, models or companies, local absolute paths, host names, user names and e-mail addresses found none (the only `/usr` strings are standard `#!/usr/bin/env python3` lines).

## Problems found

None material. Minor, for the record:
- The header comment of how-we-built-it/orbit_ils.c names only the "forced insert" third move (used by ILS_ALG=1), not the "drop" move of ILS_ALG=3 that the run used; COMMANDS.md describes the used branch correctly.
- The Date, Last-Modified and ETag headers in RECORD.md were not re-checked (one request per URL); the page body sha256 and size match my fetch exactly.
- "the groups and the runs are what is new here" (README.md, Not claimed) is a contributor statement I did not establish; whether the group is new is outside this role, and the claim does not depend on it.

## Reasoning

The bank text is identical to the brief's quote. The object is 576 distinct words in {0,1}^9 x {0,1,2}^4 with minimum distance 4, checked over all 165600 pairs by a script I wrote from the definition. The live cell, read by me today from an unchanged page, is 573-768, so 576 is strictly above the lower bound and within the upper bound, with m, n >= 1. My arXiv search found nothing at or above 576. The package's scope sentence, credits, counts, settings and run times agree with the object, the logs, the page and what the code computes when rerun.

pass: true
