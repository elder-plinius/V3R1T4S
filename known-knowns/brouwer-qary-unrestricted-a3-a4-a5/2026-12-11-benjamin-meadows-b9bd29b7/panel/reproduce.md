# REPRODUCE verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(12,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T04:14:57Z

## 1. Own checker on the object

I wrote my own checker from the definition before I opened anything in verify-it-yourself/. It is a Python standard-library script in my scratch folder. It reads the file, separates the lines that start with `#`, and checks length 12, the alphabet {0,1,2}, distinctness and the Hamming distance of every one of the C(756,2) pairs, with no sampling. To test the checker itself I planted three bugs in copies of the object: a duplicated word, a word moved to distance 4 from word 0, and a symbol 3. It flagged all three (distinct 755 and min distance 0; min distance 2; bad alphabet 1).

Output on object/A3-12-5-756words.txt:

```
sha256 b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c
comment lines 2 first lines are comments: True
words 756 bad length 0 bad alphabet 0
distinct 756
sorted True
pairs 285390 min distance 5
histogram {5: 28674, 6: 40095, 7: 24759, 8: 79731, 9: 67581, 10: 30645, 11: 10422, 12: 3483}
```

This agrees with README.md: the sha256 is the same, there are 756 distinct words of length 12 over 0,1,2, the minimum distance is 5, the words are sorted, and the file opens with two `#` lines. After my own checks I ran the claimant's verify-it-yourself/run_checks.sh on the Linux machine. It ended `PASS`, with the output that RUN_IT_YOURSELF.md describes.

## 2. The live table

I fetched https://aeb.win.tue.nl/codes/ternary-1.html once with plain curl at 2026-12-12T04:10:59Z and saved the headers and body in my scratch folder.

- HTTP status 200
- Date: Sat, 12 Dec 2026 04:10:59 GMT
- Last-Modified: Fri, 04 Dec 2026 09:52:01 GMT
- Content-Length: 10352 (the body is 10352 bytes)
- ETag "2870-661cbd3eb07b7"
- body sha256 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef. This is the same page as the one in the-record-we-beat/RECORD.md (same sha256, same Last-Modified).

I read the cell from the page source. The header row is: empty label, empty cell, then 3, 4, 5, ..., so d = 5 is the third number after the label.

- `12ub </TD><TD></TD><TD> 19683 </TD><TD> 6839 </TD><TD> 1557 ...`: the upper bound is 1557.
- `12lb </TD><TD></TD><TD> = </TD><TD> 4374 </TD><TD> 729 ...`: the lower bound is 729. It is not an `=` entry.
- The notes under the table mention this cell once, as "A3(12,5) ≤ 1557" (Gijswijt, Schrijver, Tanaka). No note gives a lower bound for A3(12,5).
- 729 < 756 <= 1557 holds, so the margin over the lower bound is 27.

The README's neighbouring-cell bounds match the page: A3(11,5) has `=` with ub 729, A3(11,4) lb 1458, A3(13,5) lb 2187, A3(12,4) lb 4374.

## 3. Rebuild

I copied the package to a Linux x86-64 machine (g++ (Debian 14.2.0-19) 14.2.0, Python 3.13.5, numpy 2.5.5, /bin/sh is dash). The package files are read-only, so the copy was made with write permission added for the owner; `diff -r` showed it identical to the package. From the copy I ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` under `nice -n 10 taskset -c 0,1`. It exited 0, took real 27.1 s and user 26.4 s, and its last line was `PASS`.

rebuild.out is line for line the same as how-we-built-it/logs/rebuild-run.log except for one line:

```
< CPU seconds of compiling and steps 1 to 4 (user+system): 25.4
---
> CPU seconds of compiling and steps 1 to 4 (user+system): 26.5
```

The rest matches: the step 1 RESULT line (beststep=6, minweight=5), the three generator files equal to the package's, `wrote gen_S_12_6_5.txt k6 chosen 69730 43653 2389`, CF2STATS good=13888, CF2START energy=1, CF2KICK it=100001, CF2BEST it=111206 energy=0, CF2VERIFY pairwise=1 totalclique=28 words=756, and step 4 output equal to object/A3-12-5-756words.txt byte for byte (sha256 b9bd29b7...). The coset representatives and the expansion from them also agree. The stated 25.4 CPU seconds is consistent with my 26.5 s with a different compiler version.

### Dependence on the package only

rebuild.sh works in a `mktemp -d` folder, compiles from how-we-built-it/*.cpp and gf3util.h, and runs each step on the file the step before wrote. Step 2 reads the C just written, and steps 3 and 4 read the D and S just written, not the package copies. It uses the package files only for the comparisons and for reps.py and expand.py. Nothing is downloaded.

### The programs against COMMANDS.md and README.md

I read gf3util.h, linhill.cpp, randextend.cpp, cayleyfixed2.cpp, padzeros.py, reps.py, expand.py and rebuild.sh.

- **Randomness.** All three C++ programs draw only from the SplitMix64 `Rng` seeded from the command-line seed. A grep for time, clock, getenv, random_device, rand(, srand, chrono and omp_ found nothing. No clock or environment variable is read.
- **linhill.** The moves add 1 or 2 to one random entry of A. A step is accepted if the score falls, or if the score is equal and the violation count does not rise, or with probability 1/noise if the score rises by exactly 1. The powpen cost is 2^(dmin-w). It restarts with a fresh random A after more than 100000 steps without improvement. It stops when the violation count is 0 or the step budget runs out. It recounts the minimum weight over all codewords before writing and writes only if that is at least dmin. This all matches.
- **randextend.** It computes the smallest weight of every syndrome's coset by breadth-first search over column multiples, lists the nonzero syndromes whose smallest weight is at least d, and picks one with `rng.mod`. The representative is the syndrome's digits in the non-pivot places. This matches.
- **cayleyfixed2.** The good cosets and the conflict table are as described. The start set is the good nonzero cosets met by S, then fewest-conflict fill with random tie-breaks. Each iteration picks a conflicting member, choosing the worst with probability 12/100 and a random one otherwise. The best non-member is chosen with random tie-breaks, and a tabu non-member is allowed only when it gives a new strictly lowest energy and beats the best non-tabu swap. Uphill probabilities are 1/4, 1/25 and 1/200, and the extra 1/200 chance for +1 and +2 exists as COMMANDS.md says. Tabu tenure is 7 + rng.mod(40). A kick of `kick` random members, each replaced by the best of 48 samples, clears the tabu list. The search stops at energy 0 or after the iteration budget. Every pair is checked again before the output is written. The output is all words, sorted, with repeats removed, after two comment lines: `# rebuild: cayleyfixed2 ... OUT ...` without the uphill argument, and `# generator FILE coset_clique=28 linmin=5`. These are exactly the first two lines of the object. The program also writes outfile.state, which nothing reads.
- **One small wording difference (not material).** The patience test `it-lastimp>patience` and the CF2TRACE print are reached only on iterations where a swap is made, because a rejected uphill move does `continue` first. COMMANDS.md describes the kick as happening "after patience iterations without a new lowest number" without this detail. The kick at it=100001 in both logs is consistent with the code.
- **OpenMP.** rebuild.sh compiles without OpenMP. I also built cayleyfixed2 with `-fopenmp` and ran it with 2 threads. Its 756 word lines are identical to the object's. Only the comment lines differ, because they echo the generator path as it was passed. So the claim that the conflict table does not depend on loop order holds.
- **Build flags.** The flags are `g++ -O2`, which is portable. The programs need `<bits/stdc++.h>` and the GCC builtins popcountll and ctzll, so they need g++ or a compatible libstdc++ toolchain, as stated.
- **Honest comparison.** rebuild.sh uses `cmp -s` on the whole step 4 output file, comment lines included, against the whole object file. This is a full byte-for-byte comparison. Byte equality needs the generator files to be passed by bare name, as rebuild.sh does, because the header echoes the name.

## 4. Independent checks of the README statements

I wrote my own numpy script, which does not use the claimant's scripts, and ran it on the Linux machine. Output:

```
C n 8 rows 3 rank 3 distinct words 27 minweight(nonzero) 5 weightdist {0: 1, 5: 16, 6: 8, 8: 2} all-zero places []
D n 12 rows 3 rank 3 distinct words 27 minweight(nonzero) 5 weightdist {0: 1, 5: 16, 6: 8, 8: 2} all-zero places [8, 9, 10, 11]
S n 12 rows 6 rank 6 distinct words 729 minweight(nonzero) 5 weightdist {0: 1, 5: 66, 6: 84, 7: 72, 8: 228, 9: 152, 10: 90, 11: 30, 12: 6} all-zero places []
D == {c+'0000'}: True
D subset S: True
S cosets of D: 27 sizes {27} union == S: True
number of cosets of D: 19683 cosets other than D with min weight >= 5: 13888 minw of D (incl zero) 0
reps 28 distinct cosets 28 union size 756 union == object: True
each rep smallest of its coset: True
object cosets 28 S cosets among object cosets: 1 D among them: True
shortening: max count 378 at (place,symbol) [(9, 0)] number of choices 36
shortened (place 9, symbol 0): 378 words, len 11 distinct 378 min dist 5
puncturing each place: (distinct, min dist) [(756, 4) x 12 places]
lengthened by a zero place: words 756 min dist 5
words of {0,1,2}^12 checked: 531441 at distance >=5 from all code words: 0 max over words of distance to code: 4
```

(I collapsed the puncturing line here. Every one of the 12 places gave (756, 4).)

Each README statement:

- C is a linear [8,3,5] code with weights {0:1, 5:16, 6:8, 8:2}: confirmed.
- D is a linear [12,3,5] code, zero in places 8 to 11, equal to C with four zero places put after it: confirmed.
- S is a linear [12,6,5] code of 729 words that contains D and is a union of 27 cosets of D: confirmed.
- 13888 of the 19683 cosets of D, other than D, hold no word of weight below 5: confirmed by brute force over all 3^12 words.
- The object is exactly the union of r + D for r in how-we-built-it/coset_reps.txt, with 28 distinct cosets, each representative the smallest word of its coset: confirmed.
- Of the 27 cosets of D in S, only D is among the object's cosets: confirmed (1).
- Shortening: 378 words with symbol 0 in place 9, which is the unique largest of the 36 choices. After deleting that place, the 378 words have length 11 and distance 5: confirmed.
- Puncturing gives 756 distinct words at distance 4 or more for every place, and lengthening gives 756 words at distance 5: confirmed. The A3(12,4) value of 756 follows directly.
- Maximality: no word of {0,1,2}^12 is at distance 5 or more from all 756 words (checked over all 531441 words): confirmed.

## Problems found

None that affect the claim. One wording difference (patience and trace checks happen only on iterations with a swap) is noted above. It does not change the run or the result.

## Reasoning

The object is an explicit list of 756 distinct words in {0,1,2}^12. Every pair is at distance 5 or more, which I checked exhaustively with my own code. The live table, re-fetched in this review, gives A3(12,5) lower bound 729 and upper bound 1557, not an `=` entry, and no note on the page gives a better lower bound. So 729 < 756 <= 1557. The rebuild from the package alone reproduces the object byte for byte with a different compiler version, and every structural statement in README.md that I checked independently holds. The literature search on the day is outside the REPRODUCE role and was not done here.

pass: true
