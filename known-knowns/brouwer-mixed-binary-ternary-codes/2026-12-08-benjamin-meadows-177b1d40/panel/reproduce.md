# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:17:45Z

## 1. Own check of the object

I wrote my own checker (mycheck.py in my scratch folder, standard-library Python, run with `-I`) from the definition before reading anything in verify-it-yourself/. It reads object/N-3-11-7-109words.txt, skips the `#` description line, and checks length 14, alphabets (positions 1-3 in {0,1}, positions 4-14 in {0,1,2}), distinctness, and the Hamming distance of every pair (no sampling).

Output:

```
sha256 177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6
header lines 1 word lines 109
words 109 distinct 109 pairs 5886 of 5886
histogram {7: 1412, 8: 1311, 9: 1160, 10: 943, 11: 666, 12: 265, 13: 108, 14: 21}
min distance 7
OK
```

`shasum -a 256` gives the same hash, 177b1d40d6a0ab8eaa854c014ed592e3e0e10608dcc00029102a750c9f9bc3b6, matching README.md and INDEX.csv. Word count 109, minimum distance 7 and the distance histogram match the figures in README.md and RUN_IT_YOURSELF.md. After my own check I ran the claimant's verify-it-yourself/run_checks.sh on a copy. It printed the same histogram and minimum distance, its three planted bugs were each rejected, and its last line was `PASS`.

## 2. Live table cell

One plain curl request (default user agent), started at 2026-12-08T16:14:40Z:

```
http_code=200
date: Tue, 08 Dec 2026 16:14:40 GMT
content-length: 52065
last-modified: Tue, 08 Dec 2026 13:14:42 GMT
etag: "cb61-6621f2015b144"
sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7
```

The page is byte-identical to the claimant's snapshot in the-record-we-beat/RECORD.md: same sha256, Last-Modified, ETag and Content-Length.

Reading the cell: the "d = 7" section (anchor d7) has one table. Its header row is `m\n` followed by columns 0 through 14. The page says m indexes rows and n indexes columns. Row `<th>3</th>` holds these cells in order: 1, 1, 1, 1, 2, 3, 4 (n = 0..6), then 7 (n = 7), 16-18 (n = 8), 30-48 (n = 9), 57-112 (n = 10) and `<td>108-288</td>` (n = 11). So N(3,11,7) has lower bound 108 and upper bound 288. Both are in black, so neither is marked as a red improvement or a purple LP/SDP bound.

Notes on the page that cover this cell: "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162." The page credits that bound to spaik, 2011-06-11 (18 cosets of a linear code). None of the d = 7 notes says anything else about N(3,11,7).

108 < 109 <= 288 holds.

## 3. Rebuild

I copied the package into my scratch folder with `cp -R` and, from the copy, ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1`. Environment: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; macOS 27.2.1 (26B131), arm64; python3 = Python 3.15.2. Exit status 0. Output:

```
group file equals how-we-built-it/spec-step1.txt
group file equals how-we-built-it/spec-step2.txt
== step 1
L=14 N=1417176 d=7 maxsize=288 gens=1 seed=32 iters=40000
orbits: 70902, of size <= 288: 70902 (1417176 points)
admissible orbits: 16912 (337472 points)
candidates=16912 ball(d-1)=138168 mode=pairwise
algorithm=tabu+drop
it=20000 cur=68 best=108 (at 4256) restarts=1
it=40000 cur=88 best=108 (at 4256) restarts=4
done: best=108 words=108
step 1 code: 108 words, sha256 364a085f04eff4d0c44cc4e09ce482a958f18b336430a74c7010166f7edd837a
== step 2
L=14 N=1417176 d=7 maxsize=288 gens=0 seed=1 iters=40000
orbits: 1417176, of size <= 288: 1417176 (1417176 points)
admissible orbits: 1417176 (1417176 points)
candidates=1417176 ball(d-1)=138168 mode=ball
algorithm=tabu+drop
init: 108 words read, 0 not in a candidate orbit, start code 108 words in 108 orbits
target reached at it=4
done: best=109 words=109
CPU seconds of all steps (user+system): 30.6
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS. `/usr/bin/time -p` around the whole run gave real 35.06, user 29.86, sys 0.73.

- Comparison with logs/rebuild-run.log: `diff` shows only the CPU-seconds line (30.6 here, 30.0 in the log). The log states 30.0, which matches README.md and COMMANDS.md, and my 30.6 is consistent with it.
- Comparison with the original run logs: apart from the first line (the command), every line of logs/original-step1.log appears in the same order in my step 1 output, and every line of logs/original-step2.log appears in the same order in my step 2 output. COMMANDS.md says the original step 1 run used an earlier build without the ILS_INIT option. Its printed lines are identical to the replay with the packaged source.
- Self-contained: rebuild.sh needs only `cc`, `python3` and files inside the package: how-we-built-it/orbit_ils.c, transfam_tw.py (which imports transfam.py from the same folder), spec-step1.txt and spec-step2.txt, and object/. The scripts import only standard-library modules and write only to a mktemp folder. They read no network or outside files.
- Program against COMMANDS.md (orbit_ils.c, branch ILS_ALG=3):
  - Move (1): add a non-tabu, conflict-free candidate of the largest orbit size, with ties broken by the random generator.
  - Move (2): the best swap of a 1-tight candidate for its single conflicting code orbit P, by largest size gain. A tabu candidate is allowed only if `cur+dl > best`.
  - Move (3): when no swap exists and the code is non-empty, remove a random code orbit and make it tabu.
  - Tabu length: `tmin=7`, `tmax=7+(nc>1000?20:5)`, so 7 to 27, or 7 to 12 when there are at most 1000 candidates.
  - Restart: when `it-lastimp > stall`, back to the ILS_INIT start code, or the empty code if none.
  - Stop: after STEPS steps, or at once when `best >= target`.
  - ILS_INIT: reads words in order and adds the candidate orbit of each word if it is not already in and has `ccnt==0`. It prints the counts, sets `best` to the start code, and restarts return to that code.
  - Randomness: one 64-bit xorshift seeded only from the SEED argument (it also draws the conflict hashes). The source includes no time header and calls no clock or `rand`.
  - Output: sorted point indices. The first place carries the largest weight, so this is lexicographic order of the words.

  Everything matches COMMANDS.md.
- Honest comparison: rebuild.sh compares `grep -v '^#' object/N-3-11-7-109words.txt` with the search's code.txt using `cmp -s`, byte for byte. The object has exactly one `#` line. I also reran the two commands of COMMANDS.md by hand in my scratch folder with my own build. The step-1 code had sha256 364a085f04eff4d0c44cc4e09ce482a958f18b336430a74c7010166f7edd837a (108 lines), and `cmp` of the step-2 code.txt against the object without its first line found no difference.
- Group files: rerunning `transfam_tw.py 3 11 7 288 108 DIR 1` wrote 139 files. spec_b2_t10_w0123.txt is identical to spec-step1.txt, as COMMANDS.md says.

## 4. Group, orbits and closure (independent code)

I wrote mygroup.py in my scratch folder from the README.md description of g. It does not use the claimant's scripts. Places 0-2 are b0-b2 and places 3-13 are t0-t10:

- y[b1] = x[b0]
- y[b0] = 1 - x[b1]
- y[b2] = 1 - x[b2]
- y[t(i+1)] = x[t(i)] for i = 0..8
- y[t0] = -x[t9] mod 3
- y[t10] = -x[t10] mod 3

The script applies g to all 1417176 words and computes the orbits directly. I separately parsed spec-step1.txt with the rule y[p_j] = map_j[x_j] read from orbit_ils.c. Output:

```
space size 1417176
group order (lcm of cycle lengths of g) 20
orbits 70902
admissible orbits 16912 points 337472
orbit size distribution all {4: 54, 20: 70848}
group file generator equals g on all points: True
step2 group file generators: 0
step1 code words 108 closed under g: True union of full g-orbits: True (orbit size, words of it in code) counts: {(4, 4): 2, (20, 20): 5}
step1 code min distance 7
object words 109 closed under g: False union of full g-orbits: False (orbit size, words of it in code) counts: {(4, 1): 2, (4, 3): 1, (4, 4): 1, (20, 20): 5}
object min distance 7
step1 - object (removed): 3 ['00002010201020', '10110201020100', '11001020102010']
object - step1 (added): 4 ['00002010201021', '10000000000000', '10110201020102', '11001020102011']
```

- Group order: 20, from my own code. The claimant's groupord.py also prints 20 for spec-step1.txt and 1 for spec-step2.txt. Reading the file by hand, the generator is perm `1 0 2 4 5 6 7 8 9 10 11 12 3 13` with maps `01 10 10 012 ×9 021 021`, which is exactly g.
- The orbit count (70902) and the admissible orbits (16912, 337472 points) match README.md and the step-1 log. I tested admissibility with all pairs inside each orbit.
- Group of the last search step: spec-step2.txt has `H 0`, so the group is trivial. Every word is its own orbit, the object is a union of 109 trivial orbits, and closure holds trivially. The object is not closed under g, and README.md does not claim that it is.
- The intermediate 108-word code from step 1 is closed under g. It is a union of 5 full orbits of size 20 and 2 full orbits of size 4 (5×20 + 2×4 = 108).
- README.md says step 2 "removed 3 words of the start code and added 4". My set difference confirms this: 3 words removed and 4 added, 108 − 3 + 4 = 109.

## Problems found

None. Minor note: my CPU time (30.6 s) differs slightly from the logged 30.0 s, which is normal run-to-run variation. The logged figure itself matches the documents.

## Reasoning

The object has the hash, size, alphabets, distinctness and full-pair minimum distance 7 that the claim states, by my own exhaustive check. The live table, fetched at the review time and identical to the claimant's snapshot, gives 108-288 for N(3,11,7), so 109 is strictly above the lower bound and within the upper bound. The rebuild uses only the package's contents, reproduces the logged outputs line for line, and reproduces the object byte for byte on this machine. The search program does what COMMANDS.md describes. The step-1 group, its order, its orbit counts and the step-2 change all check out with independent code. Searching the literature on the day for an earlier 109-word code belongs to another role and was not part of this one.

pass: true
