# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(5,9,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:54:13Z

## 1. Own checker on the object

I wrote my own checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) from the definition before opening anything in verify-it-yourself/. It skips the one `#` header line, then checks every word for length 14, symbols 0/1 in places 1-5 and 0/1/2 in places 6-14, distinctness, and the Hamming distance of all pairs by direct comparison (no sampling).

Output:

```
sha256 6bb32b0eb3d0abcf60985fb02e1703eb860b6143345baf6aeb20da6d8bee506b
header lines 1
words 78 distinct 78
pairs 3003 min distance 7 histogram {7: 1092, 8: 528, 9: 504, 10: 456, 11: 264, 12: 87, 13: 72}
alphabet/length ok True
RESULT PASS
```

`shasum -a 256 object/N-5-9-7-78words.txt` gives the same hash. All of this agrees with README.md: the sha256, 78 words, 5 binary places then 9 ternary places, and minimum distance 7. The word lines are in lexicographic order.

Only after this did I read and run the claimant's checker (`sh verify-it-yourself/run_checks.sh`). It reports the same distance distribution (7:1092 8:528 9:504 10:456 11:264 12:87 13:72) and minimum distance 7, rejects all three planted bugs, and ends in PASS. Running it changed no file in the package.

## 2. The live table

I fetched the page once with plain curl and saved the headers and body in my scratch folder.

- HTTP status: 200
- Date: Mon, 07 Dec 2026 20:52:46 GMT
- Last-Modified: Tue, 01 Dec 2026 17:15:54 GMT
- Content-Length: 51986 (the body is also 51986 bytes)
- sha256 of the body: c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1

This is byte-identical to the fetch recorded in the-record-we-beat/RECORD.md: same sha256, Last-Modified and ETag.

To check the axes, I read the d = 7 table's header row. Its first cell is `m\n`, the column headers are n = 0..14, and each row starts with a header cell holding its m value, so rows are m (binary places) and columns are n (ternary places). Row m = 5 lists cells for n = 0..9: `1, 1, 2, 2, 3, 6, 12, 21-28, 39-72, 73-174`. The tenth cell, n = 9, is `<td>73-<font color="purple">174</font></td>`, so the lower bound is 73 and the upper bound is 174.

Two notes on the page name this cell:

- "The bound N(5,9,7) ≥ 69 follows by explicit construction due to spaik, 2011-06-11." This bound has been superseded.
- "The bounds N(7,6,7) ≥ 27, N(5,8,7) ≥ 39, N(2,9,7) ≥ 19, N(3,9,7) ≥ 30, N(5,9,7) ≥ 73, N(2,11,7) ≥ 77 are due to Oscar Sanchez." This note gives no date and no construction.

No note gives a lower bound above 73. The bounds hold: 73 < 78 <= 174.

## 3. Rebuild

I copied the package to a Linux x86-64 machine and ran `sh how-we-built-it/rebuild.sh` from the package folder there. The compiler was `cc (Debian 14.2.0-19) 14.2.0` on x86_64, with Python 3.13.5. Full rebuild.out (copy in my scratch folder):

```
group file equals how-we-built-it/spec.txt
L=14 N=629856 d=7 maxsize=174 gens=2 seed=1 iters=30000
orbits: 52668, of size <= 174: 52668 (629856 points)
admissible orbits: 15732 (187596 points)
candidates=15732 ball(d-1)=84368 mode=pairwise
algorithm=tabu+drop
target reached at it=1359
done: best=78 words=78
CPU seconds of all steps (user+system): 7.4
search output equals the object (without its first line), byte for byte
PASS
```

The rebuild ends in PASS.

- **Agreement with the original log.** I diffed the program's output lines against logs/original-run.log without its first line (the command). They are identical.
- **Agreement with the claimant's replay.** Apart from the CPU-seconds line, rebuild.out is identical to logs/rebuild-run.log.
- **CPU time.** logs/rebuild-run.log says 6.7 CPU seconds, which matches the 6.7 stated in README.md and COMMANDS.md. My replay took 7.4 on a different machine, which is consistent.
- **Self-contained.** The rebuild needs only files in the package: how-we-built-it/orbit_ils.c, which includes only stdio.h, stdlib.h, string.h and stdint.h; how-we-built-it/mkspec.py, which imports only sys; how-we-built-it/spec.txt; and the object file. It downloads nothing.
- **Honest comparison.** rebuild.sh compares `grep -v '^#' object/N-5-9-7-78words.txt` with the program's freshly written code.txt using `cmp`. That is a byte-for-byte comparison against the object without its first line, and nothing is copied from the object into the output.
- **Group file in the search.** The search reads the packaged how-we-built-it/spec.txt rather than the regenerated copy. rebuild.sh first checks that the regenerated copy is identical to it, so the two are the same.

I also checked orbit_ils.c against COMMANDS.md, for ILS_ALG=3:

- **Move 1** adds a non-tabu orbit with no conflicts (ccnt = 0) of the largest size, choosing among ties with the random generator.
- **Move 2** is the best swap with an orbit that conflicts with exactly one code orbit P. It detects that orbit through the id sum and a random 64-bit hash sum, and ranks swaps by the largest gain in words. It skips a tabu orbit unless the swap makes a new best (cur + dl > best).
- **Move 3** removes a random code orbit and makes it tabu.
- **Tabu length** is tmin = 7 and tmax = 7 + 20 = 27 (since nc > 1000), drawn as 7 + rnd() % 21, so 7 to 27 steps.
- **Restart.** When it - lastimp > ILS_STALL, where lastimp is the step that last raised the run's best, the code is emptied and the tabu list cleared. The global best is kept.
- **Stopping.** The search stops after STEPS steps or as soon as best >= TARGET.
- **Randomness** comes only from the xorshift generator, which is seeded from the command-line seed. The code makes no clock or time call.
- **Output order.** The words are written as sorted point indices. With place 0 as the most significant digit, that is lexicographic order.

The program matches the description in every point. The 1-tight test is probabilistic (a hash collision is possible), but this affects only which moves are chosen. It cannot affect whether the output is valid, which sections 1 and 4 check independently.

I also checked one number in the log independently: the radius-6 ball size, computed with math.comb, is 84368, which matches the log line `ball(d-1)=84368`.

## 4. The group H, independently

My own code (my scratch folder, mygroup.py) implements g1 and g2 as README.md describes them. g1 cycles (b0 b1 b2 b3) with b4 fixed, and (t0 t1 t2 t3)(t4 t5 t6 t7) with t8 fixed. g2 adds 1 mod 3 to every ternary place. Output:

```
order of H (closure of generators, faithful on test points): 12
order g1 on a test word: 4 order g2: 3
g1 g2 == g2 g1 on sample: True
orbits in whole space: 52668 size distribution: {3: 36, 6: 306, 12: 52326}
admissible orbits (all internal pairs >= 7): 15732 points: 187596
object closed under g1: True  under g2: True
object orbits: 7 sizes: {6: 1, 12: 6} total 78
spec generators: 2  spec gen1 == g1 on 2078 words: True  spec gen2 == g2: True
```

- **Order of H.** The closure of the generators has 12 distinct elements. The generators commute and have orders 4 and 3, so the order of H is 12.
- **Orbit census.** An exhaustive census of all 629856 points gives 52668 orbits. Of these, 15732 have all internal pairs at distance at least 7, with 187596 points in all, which matches README.md and the program's log.
- **The object.** It is closed under both generators, so it is a union of full H-orbits: 7 orbits, six of size 12 and one of size 6, 78 words in total. This also explains the README's remark that the step crossing 74 reaches 78 (66 + 12).
- **spec.txt.** I applied spec.txt under the image rule y[p_j] = map_j[x_j], read from orbit_ils.c. Its two generator lines agree with my g1 and g2 on 2000 random words and on all 78 object words. Read directly, line 1 has permutation `1 2 3 0 4 | 6 7 8 5 10 11 12 9 13` and identity symbol maps, which is g1. Line 2 has the identity permutation, the map 120 on every ternary place and the identity on binary places, which is g2.

## Problems found

None.

## Reasoning

The object is exactly what the claim says: 78 distinct words in {0,1}^5 x {0,1,2}^9 with minimum distance 7, checked over all 3003 pairs by my own code. It is a union of orbits of the stated group of order 12, and spec.txt encodes that group. The live table, fetched once just now, gives 73-174 for N(5,9,7), and no note on the page gives a better lower bound. So 78 exceeds the lower bound by 5 and stays within the upper bound. The rebuild from the package alone reproduces the object byte for byte on a Linux x86-64 machine. The program does what COMMANDS.md describes, and its output agrees with both logs.

The arXiv/journal search on the day, which the criterion also requires, is outside the REPRODUCE role and was not done here.

pass: true
