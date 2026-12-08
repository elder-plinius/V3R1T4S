# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(2,12,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T19:26:52Z

## 1. The object, checked with my own checker

I wrote my own checker (mycheck.py in my scratch folder, Python standard library) from the definition before reading anything in verify-it-yourself/. It skips lines starting with `#`, checks every word for length 14, symbols 0/1 in the first 2 places and 0/1/2 in the last 12, distinctness, and computes the Hamming distance of every pair with a plain loop (no sampling).

`shasum -a 256 object/N-2-12-7-171words.txt`:

```
001d1b50dafb9733d7a34e4ce1bea2a7c2d4019b0a20b0908171b947fff9c249
```

Output of my checker on the object:

```
words: 171
format problems: 0 []
distinct: 171
pairs checked: 14535 expected: 14535
min distance: 7
histogram: {7: 3600, 8: 3681, 9: 396, 10: 3582, 11: 2745, 12: 126, 13: 405}
RESULT: OK
```

The file has 172 lines, exactly one of which starts with `#` (the first). Mutation check of my checker: a copy with a duplicated word gives `RESULT: FAIL`; a copy with a 2 in a binary place reports `non-binary symbol in binary part` and `RESULT: FAIL`.

Agreement with README.md: sha256, 171 words, 2 binary then 12 ternary places, minimum distance 7 all agree. The distance distribution I computed equals the one in RUN_IT_YOURSELF.md (7:3600 8:3681 9:396 10:3582 11:2745 12:126 13:405), which I read only after my own run.

## 2. The live table

One plain curl request, at `date -u` 2026-12-08T18:55:22Z:

```
http_code=200
date: Tue, 08 Dec 2026 18:55:23 GMT
content-length: 52065
last-modified: Tue, 08 Dec 2026 13:14:42 GMT
etag: "cb61-6621f2015b144"
sha256 of body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7
```

This is the same page (same Last-Modified, ETag, length and sha256) as the one in the-record-we-beat/RECORD.md.

Reading the cell from the page source: section `<h2><a name="d7">d = 7</a></h2>` has one table, header row `m\n`, then columns n = 0 to 14. Row `<th>2</th>` lists, in column order n = 0..12: 1, 1, 1, 1, 1, 2, 3, 4, 9, 19-24, 36-56, 77-144, `<td>162-432</td>`. So N(2,12,7) is listed as 162-432 (lower bound 162, upper bound 432, no colour markup). As a cross-check of the axes, row m = 0 column n = 13 is `162-324`, consistent with the note below.

Notes on the page:

```
The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11.
The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162.
```

No other line of the page names N(2,12,7). Check: 162 < 171 <= 432 holds.

## 3. Rebuild

I copied the package folder to my folder on a Linux x86-64 machine (gcc "cc (Debian 14.2.0-19) 14.2.0"; Python 3.13.5 with numpy 2.5.5 and networkx 3.7, first on PATH) and from the copy ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1`. It ends in `PASS`. Every intermediate sha256 matches the recorded value, both regenerated group files equal the ones in how-we-built-it/, and the last lines are:

```
step F code: 171 words, sha256 340f76a85e065ea1164028dcc0c9a9a0f68287dbaf1656fd3ffd0bf8b99ce5df
CPU seconds of all steps (user+system): 1138.2
step F output equals the object (without its first line), byte for byte
PASS
```

`diff how-we-built-it/logs/rebuild-run.log rebuild.out` differs only in the CPU line (1263.8 there, 1138.2 here). For steps A, D and F the original logs in logs/ without their first line equal the program output of my replay (diff empty). For step E, logs/original-stepE.log without its first line equals the three lines `free points: 3`, `max addable set: 3`, `wrote 168` of my replay.

The second replay, run from a copy of rebuild.sh with the `trap` line removed (keep-intermediates run, below), also ends in `PASS` with CPU 1134.4.

Depends only on the package: yes. rebuild.sh compiles how-we-built-it/orbit_ils.c, runs the helper scripts from how-we-built-it/, uses the package's group files (and checks they equal freshly generated ones), reads object/ for the final comparison and uses no network or outside file other than the compiler and Python with numpy and networkx.

Stated CPU time: README.md and COMMANDS.md say 1263.8 CPU seconds, which is what logs/rebuild-run.log prints. My two replays took 1138.2 and 1134.4 on a loaded machine. Close enough, and the stated figure agrees with the log as it should.

Honesty of the final comparison: rebuild.sh compares `grep -v '^#' object/...` with the step F output using `cmp`. This drops every `#` line, not only the first, but the object has exactly one `#` line (the first), so it is the same as dropping the first line. I separately confirmed in my own script that the object after its first line equals stepF.txt byte for byte (below).

### Reading the program and helpers against COMMANDS.md

orbit_ils.c:
- Group-file format and image rule: generator lines are read as L place images then L symbol maps. The point image is computed as the sum of `hm[g][j][x_j] * wt[hp[g][j]]`, so y[p_j] = map_j[x_j]. Generators are checked to be place permutations with bijective symbol maps. `H 0` gives no generators, so every point is its own orbit. Agrees.
- Orbits come from union-find over all generator images, with the representative being the smallest point. An orbit is admissible if the representative is at distance at least d from every other point of the orbit. This is enough for any group of distance-preserving maps. Agrees.
- Move 1: among non-tabu orbits outside the code with zero conflicts, take those of the largest size and pick one at random. Agrees.
- Move 2: an outside orbit whose conflicts all come from one code orbit P (recognized by id-sum and a 64-bit hash sum) replaces P. The choice is by the largest size difference (ties random), and a tabu orbit is allowed only if cur+gain > best. Agrees. Note: the best swap is taken even when its gain is negative, as long as a 1-tight orbit exists. That is consistent with "the best swap".
- Move 3 (ILS_ALG=3): remove a random code orbit and make it tabu. Agrees.
- Tabu length: `tmin=7`, `tmax=7+(nc>1000?20:5)`, length uniform in [tmin,tmax], so 7..27, or 7..12 when there are at most 1000 candidates. Agrees.
- Restart: when `it-lastimp > stall`, where lastimp moves only when the run's own best grows. The restart clears the code and tabu list and re-inserts the ILS_INIT orbits that still fit. The global best is kept. Agrees.
- Stopping and output: the run stops after STEPS steps or as soon as best >= target. It writes the best code with its point indices sorted; since the indices are mixed-radix with the first place most significant, this is lexicographic order. Agrees.
- Randomness: a 64-bit xorshift seeded from argv seed only. No clock call, and nothing nondeterministic that I could see. Agrees.
- ILS_INIT: the words of FILE are read in order; a word whose orbit is a candidate puts that orbit in if it is not in and `ccnt==0` (no code point within d-1 of its representative, which is enough because the code so far is a union of orbits). Words in no candidate orbit are counted and skipped. The program prints the words read and the start size, and the best code starts as the start code. Agrees.
- `mode=` choice: ball if 8*ball(d-1) <= candidates, else pairwise. The logs agree: step A 8*165075 > 177147 gives pairwise; step D 8*175044 > 708588 gives pairwise; step F 8*175044 <= 2125764 gives ball.

Helpers:
- vec3spec.py writes identity places and symbol maps 012/120/201 for v_j = 0/1/2, which is x -> x+v. Agrees.
- tern2bin.py writes MAP[w[J]] + the word without place J, sorted. Agrees.
- mkvecspec.py asserts v[J]=0, drops place J, and writes `01` maps for the M binary places and translation maps for the rest. Agrees.
- freepoints.py enumerates all of {0,1}^M x {0,1,2}^N in blocks of 200000 with numpy, keeps words with min distance >= D to the code, builds the compatibility graph, runs `nx.max_weight_clique(G, weight=None)` (exact) and writes the code plus the clique, sorted. Agrees.

## 4. Independent check of every step (intermediate codes kept)

On the Linux machine I ran a copy of rebuild.sh with the `trap` line removed and the temporary folder printed. Its intermediate sha256 values equal the recorded ones:

```
be5e8a67c9252d7876cc9959c6c4d79238b841ba0ad4c3a51ea776b243f6432c  stepA.txt
fce49e47c7dc22ef0cb32485490f77537803a3f52e4a4e0d09bc84fb02a2cb25  stepB.txt
fd8f0e9afce97eaad0b1bb7a78aa07647d5d24d3211712768852ba7f6afd5ade  stepD.txt
e9aebffa4e0ddacc73bb36cd5f7c457443589f418b60a59d3438d30c04c20594  stepE.txt
340f76a85e065ea1164028dcc0c9a9a0f68287dbaf1656fd3ffd0bf8b99ce5df  stepF.txt
```

I then ran my own script (steps_check.py in my scratch folder; it parses the group files by the image rule, computes group closures, recomputes step B from step A and does its own exhaustive scan for step E). Output:

```
C2 = span of 1011100011122, 0100011122111: 9 words; nonzero weights {9: 6, 12: 2}
spec-stepA: L=13 alph={3: 13} d=7 generators=2
  generator: translation=True by 1011100011122
  generator: translation=True by 0100011122111
  group order (closure of generators as maps): 9; its translation vectors equal C2: True
spec-stepC: L=14 alph=[2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] d=7 generators=1
  generator: translation=True by 00111111110200 (binary part 00)
  group order: 3
  1111111100200 in C2: True; place 8 = 0; with place 8 removed = 111111110200; equals ternary part of generator: True
stepA: 162 words, distinct 162, sha256 be5e8a67..., min distance 7, hist {7: 4455, 8: 2268, 9: 486, 10: 4779, 11: 648, 12: 162, 13: 243}
  cosets of C2 met: 18; every coset met lies wholly in the code: True; sizes {9: 18}
stepB: my recomputation equals stepB.txt byte for byte: True
  162 words, distinct 162, sha256 fce49e47..., min distance 7, hist {7: 3690, 8: 2529, 9: 882, 10: 3627, 11: 1764, 12: 252, 13: 216, 14: 81}
  union of orbits of step C group (closed, orbits, sizes): (True, 54, {3: 54})
stepD: 165 words, distinct 165, sha256 fd8f0e9a..., min distance 7, hist {7: 3297, 8: 3453, 9: 387, 10: 3303, 11: 2595, 12: 120, 13: 375}
  orbit stats (closed, orbits, sizes): (True, 55, {3: 55}); words in common with step B: 0
  scan space size: 2125764
stepE scan: words at distance >= 7 from all of step D: 3 ['11002102120210', '11110210200110', '11221021010010']
  pairwise distances among them: [9, 9, 9]
  stepE.txt equals sorted(step D + those words) byte for byte: True
  stepE: 168 words, distinct 168, sha256 e9aebffa..., min distance 7, hist {7: 3441, 8: 3564, 9: 405, 10: 3435, 11: 2673, 12: 123, 13: 387}
stepF: 171 words, distinct 171, sha256 340f76a8..., min distance 7, hist {7: 3600, 8: 3681, 9: 396, 10: 3582, 11: 2745, 12: 126, 13: 405}
  common with step E: 165; with step B: 0; with step D: 162; orbit stats under step C translation: (True, 57, {3: 57})
  object first line starts with '#': True; rest equals stepF.txt byte for byte: True
  of the 3 step E scan words, in step F: 3
```

(Hashes shortened above; the full values are in the list before it.)

Statement by statement:
- C2 is generated by the two stated words and its nonzero words have weight 9 or 12: confirmed (9 words; weights 9 six times, 12 twice).
- The group file spec-stepA.txt encodes the translations by C2, and the group has order 9: confirmed.
- Step A has 162 words with minimum distance 7 and is a union of 18 cosets of C2: confirmed. Reaching target 162 at step 3722 and stopping: confirmed by the replay log. Whether these are spaik's cosets is stated as unchecked, and I did not check it either. The criterion does not need it.
- Step B: place 8 written as 0->00, 1->01, 2->11, put first: my recomputation from step A equals stepB.txt byte for byte. It has 162 words with minimum distance 7: confirmed.
- Step C: spec-stepC.txt is the translation by 00|111111110200 (binary places fixed), of order 3. 1111111100200 is in C2, is 0 in place 8, and with place 8 dropped gives 111111110200. The step B code is a union of orbits of this group (54 orbits of size 3): confirmed.
- Step D: 165 words with minimum distance 7, a union of 55 orbits of size 3, no word in common with step B: confirmed. Seed 1 and target 163, with 165 words held at step 6141: confirmed by the replay log.
- Step E: my exhaustive scan of all 2125764 words finds exactly 3 words at distance at least 7 from step D. They are pairwise at distance 9, and stepE.txt is step D plus these three, sorted: confirmed. 168 words with minimum distance 7: confirmed.
- Step F: 171 words with minimum distance 7. It shares 165 words with step E and none with step B. It is closed under the step C translation, with 57 orbits of size 3: confirmed. "First reached at step 6", the run going all 20000 steps and 4 restarts: confirmed by the replay log. The object is step F with one `#` line in front: confirmed.

## Problems found

None that affect the claim. One wording slip in the documentation: how-we-built-it/COMMANDS.md, section Logs, says "for steps E and J". There is no step J; only step E's log has a comment as its first line.

## Reasoning

The object is exactly what README.md says: 171 distinct words in {0,1}^2 x {0,1,2}^12 with every one of the 14535 pairwise distances at least 7, checked by my own exhaustive checker. The live table, fetched today and identical to the claimant's snapshot, lists N(2,12,7) as 162-432, so 162 < 171 <= 432. The rebuild uses only the package, reproduces every intermediate code and the object byte for byte on a Linux x86-64 machine, and ends in PASS. Its output agrees line for line with the original logs. The program and helper scripts do what COMMANDS.md says, and every numerical statement README.md makes about steps A to F holds under my own recomputation. Checking the arXiv/journal literature on the day is not part of this role.

pass: true
