# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(2,12,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:17:09Z

## 1. Own checker on the object

I wrote my own checker (mycheck.py in my scratch folder, standard library only) from the definition before reading anything in verify-it-yourself/. It reads every non-`#` line of object/N-2-12-8-76words.txt, checks length 14, alphabet {0,1} in places 1-2 and {0,1,2} in places 3-14, distinctness, and computes the Hamming distance of every pair by direct comparison (no sampling).

Output:

```
sha256 df2bd543fa1baf68bda84a2b558c02260a4e0e082ab9219bb2122c55b95892f8
header lines 1 word lines 76
bad words 0
distinct 76
pairs 2850
histogram {8: 1556, 9: 384, 10: 342, 11: 384, 12: 69, 14: 115}
min distance 8
OK M = 76
```

`shasum -a 256` gives the same hash. This agrees with README.md (76 words, 2 binary then 12 ternary places, minimum distance 8, sha256 df2bd543...) and with the distance distribution printed in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

Only after this did I read and run the claimant's checker (`sh verify-it-yourself/run_checks.sh` in a copy of the package). It exits 0, ends in PASS, and its output equals the block in verify-it-yourself/RECEIPTS.md line for line (checked with `diff`).

## 2. The live table

One plain curl request to https://aeb.win.tue.nl/codes/23codes.html (headers and body saved in my scratch folder):

- HTTP status: 200
- Date: Tue, 08 Dec 2026 16:14:45 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (body is 52065 bytes)
- sha256 of the body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

The hash, Last-Modified and Content-Length equal those in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Reading the cell: the section `<h2><a name="d8">d = 8</a></h2>` has a single table, header cell `m\n`, column headers 0 to 14. The page states the convention in its d = 3 section ("m indexing the rows and n indexing the columns"). I did not find a separate sentence on the page warning about confused axes; I read the axes from the header row. Row `<th>2</th>` has the cells for n = 0..12: 1, 1, 1, 1, 1, 1, 2, 3, 4, 7, 18, 36-48, and for n = 12:

```
<td>75-<font color="purple">134</font></td>
```

Lower bound 75, upper bound 134 (purple marks upper bounds from Litjens' semidefinite bounds, per the page). Notes on the page naming this cell:

- "N(2,12,8) ≥ 75 follows by explicit construction due to spaik, 2011-06-26."
- "The bound N(2,11,7) ≥ 75 follows from N(2,12,8) ≥ 75."

Check: 75 < 76 <= 134 holds.

## 3. Rebuild

I copied the package into my scratch folder with `cp -R` and ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` from the copy. Exit status 0. Output:

```
group file equals how-we-built-it/spec.txt
== search
L=14 N=2125764 d=8 maxsize=1000000 gens=2 seed=1 iters=8000
orbits: 355131, of size <= 1000000: 355131 (2125764 points)
admissible orbits: 113886 (679338 points)
candidates=113886 ball(d-1)=420036 mode=pairwise
algorithm=tabu+drop
target reached at it=3833
done: best=76 words=76
CPU seconds of all steps (user+system): 17.3
search output equals the object (without its first line), byte for byte
PASS
```

Platform: macOS 27.2.1, arm64, Apple clang 21.0.0 (clang-2100.3.34.2, target arm64-apple-darwin27.2.0), Python 3.15.2 (the `python3` on the path). This is the same platform the claimant names, so the rebuild shows determinism on that platform, not across compilers or architectures.

- Depends only on the package: yes. rebuild.sh compiles how-we-built-it/orbit_ils.c, regenerates the group file with how-we-built-it/mk_pslq.py (imports only sys, os, random, itertools), runs the search on how-we-built-it/spec.txt, and compares with object/. It writes only into a `mktemp -d` folder. No network, no files outside the package.
- Agreement with logs: the seven program output lines of my replay equal the lines after the first of logs/original-run.log, and equal the corresponding lines of logs/rebuild-run.log (`diff` reports no difference for both). The original runs used an earlier build without the ILS_INIT option, as COMMANDS.md says; I cannot inspect that build, but its output lines are identical to the current program's.
- Group file regeneration: I also ran `mk_pslq.py 3 12 8 75 40 2 DIR 0 2 1` myself; it wrote 48 group files (as COMMANDS.md says), and spec_pgl11_o6_6-6_bs_12.txt is byte-identical to how-we-built-it/spec.txt. groupord.py prints order 6.
- CPU time: README.md, COMMANDS.md and RUN_IT_YOURSELF.md state 16.2 CPU seconds; logs/rebuild-run.log says 16.2. My replay measured 17.3 by the same `times` method, the same order.
- Honest comparison: rebuild.sh strips lines starting with `#` from object/N-2-12-8-76words.txt (only the one header line) and compares with the program's code.txt using `cmp`, i.e. byte for byte. The search writes into the temporary folder, not into object/, so the comparison is not against its own output.
- logs/family-sweep.txt: 63 lines (24 + 24 + 15 by folder, as stated); the only best=76 line is pgl11_o6_6-6_bs_12 with 113886 admissible orbits; the next best value is 72, as stated.

Program against COMMANDS.md (reading how-we-built-it/orbit_ils.c):

- Moves, with ILS_ALG=3: (1) add a non-tabu candidate with no conflicts, of largest orbit size, ties by the random generator; (2) else the best swap with a candidate whose conflicts all lie in one code orbit P, by largest size change, a tabu candidate allowed only if the result beats the best; (3) else remove a random code orbit and make it tabu. This matches. One edge case not in the description: if the code is empty and no add or swap exists, the program falls through to a forced-insert move; that cannot change the validity of any output and did not need to occur here.
- "Conflicts with exactly one orbit" is detected by count, id-sum and 64-bit hash sums, so in principle a false match is possible; that would only affect the search path, and the output code is checked independently above.
- Tabu length: tmin 7, tmax 7 + 20 = 27 when there are more than 1000 candidates, else 7 + 5 = 12; a candidate is tabu while tabu[c] >= it. Matches "7 to 27 steps (7 to 12 when at most 1000 candidates)".
- Restart after more than ILS_STALL steps without improving the run's best (`it-lastimp > stall`), back to the empty code (or the ILS_INIT code if set); stop after STEPS steps or when best >= TARGET. Matches.
- ILS_INIT: not set by rebuild.sh, and no `init:` line appears in any log, so the search started from the empty code, as README.md says.
- Randomness: a 64-bit xorshift seeded only from the seed argument; no time, clock, getpid or rand calls in the source.
- Output: point indices sorted ascending and decoded with the first place most significant, which is lexicographic order of the words. Matches.
- Admissibility: every orbit point is compared with the orbit's smallest point; since the group maps preserve distance, this is equivalent to pairwise distance >= 8 within the orbit.

## 4. Group, group file and orbit structure (own code)

I wrote mygroup.py (my scratch folder) that types g1 and g2 from README.md's cycle notation (b0, b1 = places 1-2, t0..t11 = places 3-14), acts on words by y[p_j] = x_j, closes the group, compares with how-we-built-it/spec.txt (read with the format from orbit_ils.c: 14 image places, then 14 symbol maps), tests closure of the object, counts orbits in the object, and enumerates all orbits of H on the whole space {0,1}^2 x {0,1,2}^12. Output:

```
README generators: order g1 2 order g2 2 order g1g2 3
group order 6
element orders {1: 1, 2: 3, 3: 2}
order-3 elements fix b0,b1: True
Mobius (t11=inf) g1 (1, 3, 9, 10) g2 (1, 5, 1, 10)
spec alph 2^2,3^12 d 8 ngens 2
spec gen 0 perm equals README g1: True symbol maps identity: True
spec gen 1 perm equals README g2: True symbol maps identity: True
closed under g1 True
closed under g2 True
orbits in object 18 sizes {1: 4, 3: 4, 6: 10} words 76
space points 2125764 orbits 355131 admissible orbits 113886 admissible points 679338
```

- Group order 6 with element orders 1, 2, 2, 2, 3, 3: non-abelian of order 6, so S3, as stated. Its order-3 elements fix b0 and b1, as stated.
- Labelling t0..t10 as the points 0..10 of GF(11) and t11 as infinity, g1 is x -> (x+3)/(9x+10) and g2 is x -> (x+5)/(x+10) on the projective line, both with non-zero determinant, so the ternary part lies in PGL(2,11), as stated.
- The group file encodes exactly g1 and g2 with identity symbol maps ("change no symbols"), and its alphabet is 2^2,3^12 with d 8.
- The object is closed under both generators of the group (the only search step), so it is a union of full orbits: 18 orbits, 10 of size 6, 4 of size 3, 4 of size 1, total 76, matching README.md.
- My own count of orbits on the whole space (355131), admissible orbits (113886) and their points (679338) matches README.md and the program's log.
- README.md states no intermediate codes (one search from the empty code), so there was nothing further to compare.

## Problems found

None that affect the claim. Minor notes: the rebuild was done on the same platform (OS, compiler, Python version) as the claimant's replay, so cross-platform reproducibility is untested; the tabu program has an undocumented forced-insert fallback for the empty-code case, which does not bear on the result; the brief's mention of an on-page warning about axes did not correspond to any sentence I found, but the axes are unambiguous from the header row and the d = 3 section text.

## Reasoning

The object is exactly what README.md says: 76 distinct words in {0,1}^2 x {0,1,2}^12 with minimum distance 8, checked exhaustively by my own code, with the stated hash and distance distribution. The live table, unchanged since the claimant's fetch, gives 75-134 for N(2,12,8), and 75 < 76 <= 134. The rebuild uses only package contents, ends in PASS, regenerates the group file identically, reproduces the logged output lines, and compares byte for byte with the object. The program does what COMMANDS.md describes, and the group, its order, its group file and the orbit structure of the object all check out with my own code. The literature-search part of the success criterion is outside the REPRODUCE role.

pass: true
