# REPRODUCE verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(16,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T03:33:02Z

## 1. The object, checked with my own code

I wrote my own checker (mycheck.py in my scratch folder) from the definitions before reading verify-it-yourself/. It skips the one `#` line, checks length 16, alphabet {0,1,2} and distinctness, and computes the Hamming distance of every unordered pair exactly with no sampling (one-hot matrix products in numpy, blocks of 2048 rows). It ran with Python 3.13.5 and numpy 2.5.5 on a Linux x86-64 machine.

Output:

```
object sha256 f987085d9204033c72c32ebc557d735cc4ef5d045365525bc2ac4ae2583e1c0f
first line starts with #: True
words read (non-# lines): 23328
sorted (C locale): True
distinct: 23328
pairs counted: 272086128 expected 272086128
distance histogram: {5: 1570995, 6: 3889215, 7: 8704989, 8: 21366990, 9: 36595800, 10: 52329078, 11: 55707264, 12: 47498724, 13: 28497339, 14: 12349260, 15: 3235302, 16: 341172}
minimum distance: 5
```

The sha256, the word count of 23328 and the minimum distance of 5 all match README.md. To check that the checker can fail, I planted a bug in a copy of the object: word 1 was replaced by word 0 with 4 places changed. On that copy it reported `minimum distance: 3` (with 25 pairs at distance 4), so it goes red as it should.

Only after this did I read and run the claimant's verify-it-yourself/check_qary.py with Python 3 (standard library). Its last lines were `words 13935 and 14598 are at distance 5`, `minimum distance: 5` and `PASS`, which agree with my result.

## 2. The table cell, fetched live

I made one curl request to https://aeb.win.tue.nl/codes/ternary-1.html at 2026-12-10T03:25:18Z and saved the headers and body in my scratch folder.

- HTTP status: 200
- Date: Thu, 10 Dec 2026 03:25:18 GMT
- Last-Modified: Fri, 04 Dec 2026 09:52:01 GMT
- Content-Length: 10352
- ETag: "2870-661cbd3eb07b7"
- sha256 of the body: 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef

The page is byte-identical to the one in the-record-we-beat/RECORD.md (same sha256 and Last-Modified).

In the header row, the first cell after the row label is empty, then d = 3, 4, 5, and so on. So the d = 5 value is the third number in each row:

```
16ub </TD><TD></TD><TD> 1240029 </TD><TD> 424001 </TD><TD> 77217 </TD>...
16lb </TD><TD></TD><TD> 1062882 </TD><TD> 216513 </TD><TD> 19683 </TD>...
```

That gives lower bound 19683 and upper bound 77217. 19683 < 23328 <= 77217 holds, a margin of 3645. I read all the notes under the table. None of them names A3(16,5); the n = 16 notes cover only d = 3, 4, 6, 7, 8, 10 and 11. The cell is not an `=` entry. The literature and arXiv novelty search is not part of the REPRODUCE role and I did not do it.

## 3. Rebuild

I copied the package to my folder on the Linux x86-64 machine (Debian, `cc (Debian 14.2.0-19) 14.2.0`, x86_64, /bin/sh is dash, Python 3.13.5 with numpy 2.5.5 first on PATH). From that copy I ran `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` under nice. The end of its output:

```
== step 5: tabu search over the cosets of D6z, from the step 3 code
step 5 log equals how-we-built-it/logs/original-step5.log, line for line
...
done: best=32 cosets words=23328
step 5 code: 23328 words, sha256 40c94fa63fe620e6a2cd510e668f90b891a791213b3d9a76baadb03ad233e848
CPU seconds of all steps (user+system): 414.2
step 5 output equals the object (without its first line), byte for byte
== the same code from its coset representatives, without search
32 cosets of 729 words -> reps.txt
coset representatives equal how-we-built-it/coset_reps.txt
23328 words -> expanded.txt
code from coset representatives equals the object (without its first line)
PASS
```

- **Result:** it ends in PASS. The output for steps 1 to 4 (step 1 `code ok, iters 17050` with its weight distribution, D7 [16,7,5], the step 3 log with best=10 at it=63944, step 3 sha256 5e970474…df54, D6z [16,6,5]) is identical to the same section of how-we-built-it/logs/rebuild-run.log (checked with diff).
- **Step 5 log:** the replay's step 5 log equals logs/original-step5.log line for line. rebuild.sh checks this with `cmp -s` and printed that line.
- **Comparison with the object:** it is honest. rebuild.sh runs `grep -v '^#' object/... | cmp -s - step5.txt`, which compares the sorted step 5 output byte for byte with the object minus its description line. expand.py's output is compared the same way.
- **Depends only on the package:** yes. rebuild.sh reads only how-we-built-it/ and object/. mkD.py imports padgen.py from the same folder. It needs nothing beyond cc, python3 and numpy, and it works in a mktemp folder that it removes on exit.
- **CPU time:** README.md and COMMANDS.md say 591.9 CPU seconds, which is the figure in logs/rebuild-run.log, so the claim agrees with its log. My replay measured 414.2 CPU seconds on a loaded machine. The figure is a timing, not part of the claim. The `times`-based sum excludes the checks after step 5, as COMMANDS.md says.

### Do the programs do what COMMANDS.md and README.md say?

I read every program:

- **lingen.py:**
  - It starts from a random 8 x 6 P drawn from `random.Random(SEED)`.
  - Each step changes one entry to a different symbol (old + 1 or 2, mod 3).
  - A change is kept if the cost does not rise, or with probability 0.02 if it does. The cost is the sum of max(0, D - weight) over nonzero codewords.
  - It stops at cost 0 or after STEPS steps, and writes [I | P].
  - All as described.
- **padgen.py / mkD.py:**
  - mkD.py brings the generator to RREF with the SHORT places first and keeps the rows whose pivot lies beyond those places. That gives the subcode that is 0 there, and then deletes those places.
  - It does the same for ZERO, but keeps those places as zero columns.
  - Then it pads with zero places in front.
  - As described.
- **caytabu.c:**
  - Cosets are labelled by syndromes. Bad cosets are marked by listing every vector of weight below d.
  - It starts from D, or from INIT.
  - An add move picks a random compatible coset that is not tabu, or any one when the add makes a new best.
  - A swap move picks a random non-tabu coset that conflicts with exactly one member. That member is found through the stored sum of conflicting members, swapped out, and made tabu for 7 + rnd%10, which is 7 to 16 steps.
  - Otherwise it drops a random member, tabu for 7 to 16 steps.
  - After more than 20000 steps without a new best it drops 3 random members, tabu 50 steps.
  - It stops at STEPS steps or when best reaches TARGET, and writes the best set.
  - As described.
  - One detail: a swap whose only conflicting member is coset 0 is skipped while the set has one member. COMMANDS.md does not mention this, and it does not matter.
- **caykf.c:**
  - It starts from the cosets of the INIT words, keeping conflicting ones.
  - It minimises f, the number of conflicting pairs, with one-out/one-in swaps sampled mostly from the members with the most conflicts. Among the best delta it breaks ties at random.
  - Tabu falls on the coset swapped out: `it + TT0 + rnd()%TTR + TTF*f`, with defaults 5, 10 and 1.0. Aspiration applies when f + delta < bestf.
  - When f = 0 and the set is larger than any written before, it writes the union. While f = 0 it adds a random non-member from the lowest non-empty conflict bucket (0 to 2), or else the fewest-conflict coset among 4096 random samples.
  - It prints a status line every 2000 steps. It stops at STEPS steps or when the written set reaches TARGET.
  - As described.
  - One detail: the f in the tenure is read after the member is dropped and before the new one is added. "5 + (random 0 to 9) + f" does not specify which f, so this is consistent with the text.
- **Environment and randomness:**
  - The only environment variables read are KF_TT0, KF_TTR and KF_TTF, in caykf.c. rebuild.sh unsets them, and the original log's first line shows `tt=5+rnd(10)+1.00*f`.
  - A grep for getenv, time(, clock, rand(, srand and /dev/ finds nothing else.
  - Both C programs draw randomness only from the seeded xorshift. lingen.py uses only `random.Random(SEED)`.
- **Output order:**
  - Both C programs write each coset with its syndrome digits in the non-pivot places, followed by all 3^k combinations of the RREF rows, as stated.
  - The object is the C-locale sort of that output; my check confirms it is sorted.
- **reps.py and expand.py:** they do what is stated. reps.py also asserts that every coset is complete.

## 4. README.md's statements about the steps, checked with my own code

My own code did the rank, span, RREF coset labels, the enumeration of the 34113 vectors of weight at most 4, the set comparisons and the step 3 checks. It did not use the claimant's scripts. For the step 3 code I compiled how-we-built-it/caytabu.c myself and ran `caytabu gen_D_16_7_5.txt 5 1 200000 30` on its own in my folder, then sorted the output. Its sha256 is 5e970474847b71371660949c836dc3ce47011543a28b6579262c7507a580df54 (21870 lines), the stated value.

| statement | result |
|---|---|
| gen_A_14_8_5.txt is systematic [I \| P], a [14,8,5] code, weight distribution {5:140, 6:280, …, 14:32} as in the step 1 output | confirmed (rank 8, 6561 words, min nonzero weight 5, same distribution) |
| gen_D_16_7_5.txt is a [16,7,5] code of 2187 words, 0 in places 0, 1, 2 | confirmed (zero places exactly [0,1,2]) |
| D7 = three zero places in front of (the subcode of A that is 0 in place 0, place deleted) | confirmed (set equality, 2187 = 2187) |
| gen_D_16_6_5_z7.txt is a [16,6,5] code of 729 words, 0 in places 0, 1, 2, 7 | confirmed (zero places exactly [0,1,2,7]) |
| D6z = the words of D7 that are 0 in place 7 (equivalently place 4 of the shortened [13,7] code, shifted by the 3 padded places); D6z lies inside D7 | confirmed (set equality; subset) |
| 14265 of the 59049 cosets of D6z hold a word of weight below 5; 44784 do not | confirmed (14265 bad, 44784 good) |
| (step 3 log) 9375 of the 19683 cosets of D7 are bad | confirmed (9375 bad, 10308 good) |
| the object is exactly the union of r + D6z over the 32 words of coset_reps.txt | confirmed (32 distinct reps in 32 distinct cosets, union of size 23328 equals the object's set; each coset of the object holds all 729 words) |
| the 32 cosets are pairwise compatible | confirmed (no difference coset is bad) |
| each representative is the smallest word of its coset | confirmed |
| the step 3 start code is a union of 10 cosets of D7 (21870 words) and so of 30 cosets of D6z | confirmed (10 D7 cosets x 2187, 30 D6z cosets x 729, minimum distance 5) |
| how many cosets the object shares with the step 3 code | not stated in README.md; I measured 4 of the object's 32 D6z cosets (2916 words). The other 28 cosets came from the search's swaps. This does not contradict any statement. |
| step 3 reached 10 cosets at step 63944 | confirmed (my own run of caytabu: `it=63944 best=10 cosets = 21870 words`) |
| step 5 reached 31 cosets at step 1254, 32 at step 5011, and no 33rd in 1000000 steps | confirmed from logs/original-step5.log (`it=1254 cosets 31`, `it=5011 cosets 32`, `done: best=32`). The replay reproduced this log exactly. |
| step 1 reached cost 0 at step 17050 | confirmed in the replay output (`code ok, iters 17050`) |

## Problems found

None that affect the claim. Minor notes:

- HOW_WE_FOUND_IT.md names a program cayclique.c that is not in the package. It is not used by any of the five steps or by rebuild.sh.
- INDEX.csv writes the cell as `A3(16;5)`, with a semicolon in place of the comma, presumably to keep the CSV parseable.

## Reasoning

- The object is what the claim says: 23328 distinct ternary words of length 16, with an exact all-pairs minimum distance of 5.
- It is above the live table's lower bound of 19683 and at most its upper bound of 77217.
- The page has no note on this cell.
- It rebuilds deterministically from the package alone, matching the object byte for byte and the original step 5 log line for line.
- Every structural statement in README.md about the linear codes, the subcodes, the coset counts, the coset decomposition and the step numbers holds under my own code.

pass: true
