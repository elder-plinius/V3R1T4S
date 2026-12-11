# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(10,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:55:36Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-07T20:52:41Z: HTTP 200, sha256 of the body `7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2`.

A script in my scratch folder found exactly one entry with id `brouwer-mixed-binary-ternary-codes` and compared its fields with the text quoted in the brief, character by character:

```
entries found: 1
success_criterion identical: True len bank 435 len brief 435
verification_method identical: True len bank 138 len brief 138
```

The entry's pitfalls require 1) the minimum distance over ALL pairs, never sampled, 2) a fresh fetch of the page plus an arXiv search right before claiming, and 3) care with the (m binary, n ternary) axis order. All three are covered below.

## 2. My own all-pairs check (written before I read verify-it-yourself/)

I wrote this from the definition: the file's sha256, lines starting with `#` skipped, each word of length m+n, the first m places in {0,1}, the last n in {0,1,2}, distinctness, and the Hamming distance of every pair in a plain double loop with no sampling. Output on object/N-10-4-5-244words.txt with m = 10, n = 4:

```
sha256 26101e5b061edde27dd0c54797b233f71381010f1ffc0714b58d81840184fcc6
M 244 bad words 0 distinct 244
pairs 29646 expected 29646 min distance 5
distribution 5:3892 6:6332 7:3072 8:4702 9:7096 10:3316 11:912 12:204 13:24 14:96
```

`shasum -a 256` gives the same hash. The file has 245 lines: one `#` description line and 244 words. After this check I ran the claimant's checker (verify-it-yourself/check_mixed.py and planted_bugs_mixed.py, with their temporary files sent to my scratch folder). Its output matches RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md line for line, and the distance distribution matches mine exactly. Each script took about 0.1 s of real time, which fits "seconds on a laptop".

## 3. The live table cell and the literature

One plain curl request to https://aeb.win.tue.nl/codes/23codes.html at 2026-12-07T20:53:06Z: HTTP 200, sha256 `c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1`, Last-Modified `Tue, 01 Dec 2026 17:15:54 GMT`, ETag `"cb12-66195adca8180"`, Content-Length 51986. These are byte for byte the page that the-record-we-beat/RECORD.md records from 20:43:32Z.

My own parse of the first table in section "d = 5":

```
table 0 header ['m\\n', '0', '1', '2', '3', '4', '5', '6', '7']
 row m=10: ['10', '12', '24', '48-61', '128-158', '235-390']
 column n=4 raw: <td>235-<font color="purple">390</font></td>
```

The header row is "m\n": rows are m (binary places) and columns are n (ternary places). Row m = 10 stops at n = 4 because the page's tables stop at m+n ≤ 14 (the page: "there is interest in extending these tables to m+n ≤ 14"). The only note on the page that names N(10,4,5) is: "The bounds N(7,4,5) ≥ 45, N(8,4,5) ≥ 85, N(9,4,5) ≥ 144, N(10,4,5) ≥ 235, N(7,5,5) ≥ 104, N(5,8,5) ≥ 513, N(3,10,5) ≥ 736 are due to Oscar Sanchez." The purple upper bounds come from the semidefinite-bounds reference the page cites.

- M = 244 > 235: strictly greater, by 9.
- 244 ≤ 390: not above the upper bound.
- m = 10 ≥ 1 and n = 4 ≥ 1.

Literature: one arXiv search at 2026-12-07T20:53:46Z, `https://arxiv.org/search/?query=mixed+binary+ternary+codes&searchtype=all&abstracts=show&order=-announced_date_first&size=50`, HTTP 200, 10 results sorted newest first. The only coding-theory paper about mixed binary/ternary codes among them is arXiv:1606.06930, "Semidefinite bounds for mixed binary/ternary codes" (upper bounds, already cited by the page). None of the 10 results gives a value of N(10,4,5) at or above 244. Same-day check of journals: the page's Last-Modified date of 2026-12-01 and its own note still record 235. Beyond that, I searched only arXiv, as the brief specifies.

Deviation in my own procedure: through a typing slip, my arXiv command also sent one plain request to an unrelated URL (https://arxiv.org/a/x). Its output was discarded and nothing from it is used here. No URL in this review was retried.

## 4. Package statements

Scope sentence (README.md, first paragraph under "## What"): 244 distinct words in {0,1}^10 x {0,1,2}^4 with minimum distance 5, which exceeds the lower bound 235 and does not exceed the upper bound 390 of the cell as recorded from the 20:43:32Z fetch. Every part of it holds (sections 2 and 3), and it claims nothing more.

Construction and counts, checked independently:
- My own Python orbit computation of H = ⟨g1, g2⟩ as the prose describes it, with g1^3 = g2^2 = 1 and g1, g2 commuting (random spot checks): 82944 points, 14016 orbits, 8352 orbits whose points are pairwise at distance at least 5, holding 48960 points. The object is closed under g1 and g2, so it is a union of H-orbits.
- how-we-built-it/spec.txt encodes the same two generators: the permutation (0 1 2)(3 4 5)(10 11 12), and flips at b0 to b6 and b8.
- Running how-we-built-it/transfam.py with the stated arguments (output to my scratch folder) writes 123 group files, and spec_b3-3_t3_u1111111010.txt equals how-we-built-it/spec.txt. All 81 group files named in logs/family-sweep-jobs.txt are among the 123.
- I compiled how-we-built-it/orbit_ils.c in my scratch folder and reran `ILS_ALG=3 ILS_STALL=8000 orbit_ils spec.txt 6 60000 code.txt 245`. The output is identical to logs/original-run.log and logs/rebuild-run.log, including `best=244 (at 7324)` and `restarts=5`, with no "target reached" line. The code it writes equals the object without its first line, byte for byte (`cmp` silent). The search alone took 4.53 s user time here.
- The program matches COMMANDS.md: tabu tenure is `tmin=7`, `tmax=7+20` for more than 1000 candidates, so 7 to 27 steps. The move order is add, then swap (a tabu orbit allowed only for a new best), then drop. The restart comes after S steps without improving the run's best. The generator is xorshift64, seeded from SEED only, and the program makes no clock call.
- Logs against the prose:
  - early-seed1 to early-seed4: seeds 1 to 4; seed 1 with 8000 steps and stall 4000, seeds 2 to 4 with 20000 steps and stall 8000; target 236; results 224, 236, 240, 236.
  - seed7 to seed12: 60000 steps, stall 8000, target 245.
  - seed13 and seed14: 300000 steps, stall 20000, target 250.
  - All eight seed7 to seed14 runs end at 244.
  - family-sweep: 81 jobs, all with seed 1, 8000 steps and target 236. The best three are 224 (b3-3_t3_u1111111010), 212 and 196.
  - other-groups: 11 jobs, all with seed 21, 60000 steps and target 250. All 11 groups come from the sweep. The maximum is 214.
  - Every one of these numbers agrees with HOW_WE_FOUND_IT.md and COMMANDS.md.
- (b) Run times: the only time stated is 56.9 CPU seconds, which appears in README.md, RUN_IT_YOURSELF.md and COMMANDS.md and agrees with logs/rebuild-run.log. COMMANDS.md says correctly that the original logs record no run times (none do).
- Credits: Oscar Sanchez is credited for 235 exactly as the page's note credits him. The note is quoted in RECORD.md with the page as source, and README.md says correctly that the note gives no date and no construction. A. E. Brouwer is credited as the table's author, with the 1998 reference matching the page's blockquote.
- (a) The package contains no copy of a code made by someone else. The only word list is the object, which the included program regenerates.
- (d) No sentence describes a run, state or file outside the package. The 123 group files are described as output of the included script, and I regenerated them.
- (e) The package contains no AI system, model or company name, no absolute path and no host name. Searches for those terms found only `lcm`, which is the least-common-multiple function in transfam.py.
- The words "solved", "first ever", "breakthrough" and "world record" do not appear. "Not claimed" correctly rules out optimality, maximality, derived cells and novelty of method.

Minor, not material: COMMANDS.md describes the transfam.py family as "translations that the permutation fixes (`--nu 2`: …binary flip patterns…)". By default the script also emits ternary translations (`--nv 3`). The description is incomplete but not false, and it does not affect the object or any number.

## Problems found

None material.

## Reasoning

The bank text is unchanged. The object is 244 distinct words of the right alphabets, and I checked all 29646 pairs: the minimum distance is 5. The live cell, read with the axes confirmed from the header, is 235-390, so the lower bound is exceeded strictly and the upper bound is respected. A same-day arXiv search shows nothing at or above 244. The package's numbers, times and credits agree with the logs, with the page and with a rerun of the included code, and its scope sentence claims no more than this.

pass: true
