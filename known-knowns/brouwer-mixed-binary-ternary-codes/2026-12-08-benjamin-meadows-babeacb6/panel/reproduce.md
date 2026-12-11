# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(2,10,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:19:47Z

## 1. The object, checked with my own checker

I wrote my own checker (mycheck.py in my scratch folder, Python standard library, run with `-I`) from the definition before opening verify-it-yourself/. It reads every non-comment line, checks length 12, 0/1 in places 1-2 and 0/1/2 in places 3-12, distinctness, and computes the Hamming distance of every one of the C(38,2) pairs with a plain loop (no sampling).

Output on object/N-2-10-7-38words.txt:

```
sha256 babeacb6397fae4c581dccc1d1f5efeb897b63aa30ad5a4cb64ac2407dccc160
words 38 distinct 38 bad lines 0
pairs 703
histogram 7:398 8:184 9:54 10:27 11:8 12:32
min distance 7
```

`shasum -a 256` gives the same hash. The file has 39 lines: one `#` description line, then 38 words. sha256, word count, minimum distance and the distance distribution all equal what README.md and RUN_IT_YOURSELF.md state.

Only after this did I read and run the claimant's checker (`sh verify-it-yourself/run_checks.sh` in my copy of the package): exit 0, same sha256, same distribution `7:398 8:184 9:54 10:27 11:8 12:32`, all three planted bugs rejected, last line PASS.

## 2. The table cell, fetched live

One plain curl request (default user agent), headers and body saved in my scratch folder.

- request time (`date -u`): 2026-12-08T16:14:44Z
- HTTP status: 200
- Date: Tue, 08 Dec 2026 16:14:45 GMT
- Last-Modified: Tue, 08 Dec 2026 13:14:42 GMT
- Content-Length: 52065 (body is 52065 bytes)
- sha256 of body: 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7

This is the same page byte for byte as the claimant's snapshot in the-record-we-beat/RECORD.md (same sha256, Last-Modified, ETag `"cb61-6621f2015b144"` and length).

Reading the cell: the section `<h2><a name="d7">d = 7</a></h2>` ("Bounds for N(m,n,d) where d=7.") has a single table. Its header row is `m\n` followed by columns 0 to 14, so rows are m (binary places) and columns are n (ternary places). Row `<th>2</th>` reads, in column order n = 0..12: 1, 1, 1, 1, 1, 2, 3, 4, 9, 19-24, **36-56**, 77-144, 162-432. The n = 10 cell in the source is `<td>36-<font color="red">56</font></td>`: lower bound 36 (black, so from the original [BHÖS] tables), upper bound 56 (red, an improvement). Cross-check of axes: row m = 0 column n = 11 reads 36, which the page's note confirms as "N(0,11,7) ≤ 36", so I have the axes right.

Notes on the page: the notes after the d = 7 table name N(0,10,7), N(0,11,7), N(0,12,7), N(0,13,7), N(1,11,7), N(1,12,7), N(1,13,7), N(2,11,7), N(2,12,7), N(3,9,7), N(3,10,7), N(3,11,7), N(4,8..10,7), N(5,7..9,7), N(6,6..8,7), N(7,6..7,7), N(8,5..6,7), N(9,5,7), N(10,4,7) and the N(2,9,7) ≥ 19 line; none names N(2,10,7). The general notes (Errors, Improvements, Additions) do not affect this cell: the "Errors" section lists five doubtful d = 5/6 bounds, none in d = 7. The lower bound 36 equals N(0,11,7) = 36 (one ternary place can be replaced by two binary places), which explains it without a note.

Check: 36 < 38 <= 56 holds. Margin 2 over the lower bound.

## 3. Rebuild

`cp -R` of the package into my scratch folder, then from the copy `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1`; exit 0. Full output:

```
group file equals how-we-built-it/spec.txt
== search
L=12 N=236196 d=7 maxsize=1000000 gens=1 seed=1 iters=8000
orbits: 59778, of size <= 1000000: 59778 (236196 points)
admissible orbits: 11016 (42768 points)
candidates=11016 ball(d-1)=55716 mode=pairwise
algorithm=tabu+drop
target reached at it=711
done: best=38 words=38
CPU seconds of all steps (user+system): 0.7
search output equals the object (without its first line), byte for byte
PASS
```

Ends in PASS. Toolchain used: Apple clang version 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.2.0; Python 3.15.2; macOS 27.2.1, arm64.

Dependence on the package only: rebuild.sh uses a C compiler, `python3`, how-we-built-it/orbit_ils.c, how-we-built-it/mk_pslq.py, how-we-built-it/spec.txt and object/N-2-10-7-38words.txt, and writes only to a `mktemp -d` folder removed on exit. No network, no file outside the package. It runs the search on how-we-built-it/spec.txt, after checking that the freshly written group file is identical to it (a mismatch would set FAIL), so that is equivalent to searching with the regenerated file.

Agreement with the logs:
- Lines 2-8 of logs/original-run.log (after the command line) are identical to the program's 7 output lines in my replay and in logs/rebuild-run.log.
- My replay differs from logs/rebuild-run.log only in the CPU-time line (0.7 here, 1.0 there), which is expected run-to-run variation. README.md and RUN_IT_YOURSELF.md state 1.0 CPU seconds, which agrees with logs/rebuild-run.log.
- I also reran the four 40000-step runs (seeds 1-4, target 57) with my own build: each output, apart from the command line, equals logs/seed1-40000steps.log to seed4-40000steps.log line for line (best 38 at steps 711, 383, 425, 530), and each written code passes my checker (38 words, minimum distance 7). The seed-1 40000-step code is identical to the object without its first line.
- I reran `mk_pslq.py 3 10 7 36 8 1 DIR 0 2 1`: it writes 24 group files, as COMMANDS.md says. Their names equal the first 24 group names in logs/family-sweep-jobs.txt, and spec_pgl9_o4_1-1-4-4_bf_2.txt is byte-identical to how-we-built-it/spec.txt. `groupord.py spec.txt` prints 4.

Comparison with the object: rebuild.sh pipes `grep -v '^#'` of the object into `cmp -s - code.txt`. That compares the 38 word lines byte for byte (the object's only `#` line is the first line), with no normalisation. Honest.

Program against COMMANDS.md (orbit_ils.c read in full):
- Move (1): among candidates not in the code with zero conflicts and not tabu, pick one of largest orbit size, ties by the random generator (lines 150-152). Matches.
- Move (2): candidates whose conflicts all come from one code orbit P (recognised by count, id-sum and a 64-bit hash sum), largest size gain, a tabu candidate only if the result beats the global best (lines 155-163). Matches. The one-orbit test is probabilistic (hash), but the output is checked exhaustively anyway.
- Move (3) with ILS_ALG=3: drop a random code orbit and make it tabu (lines 164-168). Matches. The forced-insert branch runs only when the code is empty and no free candidate is available; it does not change the documented behaviour.
- Tabu length: tmin = 7, tmax = 7 + 20 when there are more than 1000 candidates, else 7 + 5; length = tmin + rnd mod (tmax - tmin + 1), so 7 to 27 (7 to 12). Matches.
- Restart: when more than ILS_STALL steps pass without improving the run's best, the code is cleared (or reset to the ILS_INIT start code) and tabu cleared; the global best is kept. Matches.
- Stop: after STEPS steps, or at the first step where the best reaches TARGET. Matches.
- ILS_INIT: only read when the variable is set; rebuild.sh and the logged commands do not set it (no "init:" line in any log).
- Randomness: xorshift64 seeded only from argv seed; no clock, `time` or `rand` call in the file (grep finds none). The candidate hashes also come from this generator.
- Output order: point indices sorted with qsort and decoded with place 0 most significant, so lexicographic order of the word strings. The object is in that order.

## 4. The group, checked independently

My own code (mygroup.py in my scratch folder) builds the generator g from the README text alone: ternary places permuted by (t1 t4 t7 t5)(t2 t9 t8 t3), t0 and t6 fixed, both binary places flipped, word layout b0 b1 t0..t9. Results:

```
generators in group file: 1
order of g (README description): 4 ; points in space: 236196
group-file generator equals g on all points: True
orbits of H on the space: 59778 by size: {2: 1458, 4: 58320}
admissible orbits: 11016 points: 42768
object closed under g: True
object orbits: 11 by size: {2: 3, 4: 8}
```

- The order of g is 4 (computed as the smallest k with g^k the identity on all 236196 points); H = ⟨g⟩ is cyclic of order 4, as stated.
- The single generator in how-we-built-it/spec.txt, applied with the image rule y[p_j] = map_j[x_j], equals g on every point of the space. Read by hand: place map `0 1 2 6 11 4 9 3 8 7 5 10`, symbol maps `10 10` on the binaries (flip) and `012` (identity) on every ternary place.
- g is a coordinate permutation combined with a bijective symbol map per place, between places of the same alphabet, so it preserves Hamming distance.
- 59778 orbits and 11016 admissible orbits with 42768 points match README.md and the program's output.
- The object is closed under g, so it is a union of full H-orbits: 11 orbits, 8 of size 4 and 3 of size 2 (32 + 6 = 38). README.md gives no orbit count for the object, so there is nothing to compare. Since g has no fixed points (it flips the binaries), every orbit has even size; every code the search produces has an even number of words, which agrees with "the step that crosses 37 reaches 38".
- PΓL(2,9): with my own GF(9) = GF(3)[i]/(i^2+1), labels t_k = c0 + c1·i for k = c0 + 3c1 < 9 and t9 = infinity (the labeling the group-file writer uses), I enumerated all Möbius maps (720 distinct, |PGL(2,9)|) and their compositions with x -> x^3 (1440, |PΓL(2,9)|). The ternary permutation is in PΓL(2,9) and not in PGL(2,9), consistent with README.md ("taken from PΓL(2,9)").

README.md states no intermediate codes or differences between codes, so no intermediate-code check applies.

## Problems found

None.

Outside this role: the success criterion also asks for an arXiv/journal search on the day. I did not do it; it belongs to another reviewer's role and does not affect the checks above.

## Reasoning

The object is exactly what the claim says: sha256, 38 distinct words of 2 binary plus 10 ternary places, minimum distance 7 over all 703 pairs, by my own exhaustive check. The live table, fetched once just now and identical to the claimant's snapshot, gives N(2,10,7) as 36-56, with no note on this cell, so 36 < 38 <= 56. The rebuild uses only the package, ends in PASS, and reproduces the object byte for byte on my machine; the original logs and the four 40000-step logs replay line for line. The program does what COMMANDS.md says, and the group, its order, its admissible orbit counts and the orbit structure of the object all check out against my own code.

pass: true
