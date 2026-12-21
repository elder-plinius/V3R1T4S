# REPRODUCE verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(16,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T04:46:55Z

## Scope and method

I wrote my own checker from the definition (my scratch folder, mycheck.py, numpy) before looking at anything in verify-it-yourself/, and I did not read or run the claimant's checker at any point. The all-pairs computation, the rebuilds and my own step 4 replays ran on a Linux x86-64 machine (Debian 13.8, cc (Debian 14.2.0-19) 14.2.0, x86_64, Python 3.13.5 with numpy 2.5.5), niced, at most 2 cores at a time. The package was copied there and run from copies; the package itself was not changed. Raw outputs are in my scratch folder (linux-outputs.txt, ternary-1.headers, ternary-1.html).

## 1. The object, own checker (no sampling)

```
sha256 ad02e3af44ab64bd12322309ecb52ce41b10475ac483b42f226973a2f5d6d3b8
total lines (incl. header) 24058 ends with newline True
header lines starting with #: 1 first line is header: True
words 24057
all length 16: True
alphabet: ['0', '1', '2']
distinct: True
sorted (C order): True
pairs checked 289357596 expected 289357596
distance histogram {5: 1355940, 6: 4157487, 7: 9235701, 8: 22440807, 9: 39066381, 10: 56457405, 11: 58703454, 12: 49533363, 13: 30882627, 14: 13572522, 15: 3510135, 16: 441774}
min distance 5
```

The sha256 (also computed locally with `shasum -a 256`, same value), the word count 24057, the length 16, the alphabet {0,1,2}, distinctness and minimum distance 5 all agree with README.md and INDEX.csv. Every one of the 289357596 pairs was computed.

## 2. The live table

One plain curl request to https://aeb.win.tue.nl/codes/ternary-1.html:

- HTTP status 200, fetched 2026-12-12T04:43:41Z (`date -u` right after the request)
- Date: Sat, 12 Dec 2026 04:43:41 GMT
- Last-Modified: Fri, 04 Dec 2026 09:52:01 GMT
- ETag: "2870-661cbd3eb07b7"
- Content-Length: 10352 (10352 bytes downloaded)
- sha256 of the body: 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef

This is the same page (same sha256, Last-Modified and ETag) as the one recorded in the-record-we-beat/RECORD.md.

Reading the cell from the source: the header row is the row label cell, an empty cell, then d = 3, 4, 5, ... 15. Row `16ub` reads 1240029, 424001, 77217, ... so the d = 5 upper bound is 77217. Row `16lb` reads 1062882, 216513, 19683, ... so the d = 5 lower bound is 19683 (a number, not `=`). The notes under the table name no improvement for A3(16,5); the n = 16 notes concern d = 3, 4, 6, 7, 8, 10 and 11 only.

19683 < 24057 <= 77217: holds, margin 4374.

The literature search on the day named in the success criterion is not part of the REPRODUCE role and I did not do it.

## 3. Rebuild

From a copy of the package, `sh how-we-built-it/rebuild.sh > rebuild.out 2>&1` with the numpy venv first on PATH. Output (first run):

```
== step 1: the linear [14,8,5] code A
code ok, iters 17050 weights {0: 1, 5: 140, 6: 280, 7: 508, 8: 1120, 9: 1344, 10: 1540, 11: 868, 12: 616, 13: 112, 14: 32}
generator equals how-we-built-it/gen_A_14_8_5.txt
== step 2: the linear [16,8,5] code 00A (two zero places in front of A)
8 rows padded to length 16
generator equals how-we-built-it/gen_A16_16_8_5.txt
== step 3: the 3280 subcodes of dimension 7 of 00A; number 8 is H8
3280 hyperplane subcodes written
generator number 8 equals how-we-built-it/gen_H8_16_7_5.txt
== step 4: tabu search over the cosets of H8, started from H8 alone
step 4 log equals how-we-built-it/logs/step4-earlier-replay.log, line for line
caykf n=16 k=7 d=5 min distance of D = 5, quotient 3^9 = 19683, seed=1 iters=50000 target=11 tt=5+rnd(10)+1.00*f
bad cosets (incl. D) = 10905, good = 8778
...
it=32690 cosets 10 = 21870 words written
it=32697 cosets 11 = 24057 words written
done: best=11 cosets words=24057
step 4 code: 24057 words, sha256 80ce9290d567fe3edf4c42bcbcd7d49132766283ea627dc2acc32c7e5bb9011a
CPU seconds of all steps (user+system): 41.5
step 4 output equals the object (without its first line), byte for byte
== the same code from its coset representatives, without search
11 cosets of 2187 words -> reps.txt
coset representatives equal how-we-built-it/coset_reps.txt
24057 words -> expanded.txt
code from coset representatives equals the object (without its first line)
PASS
```

It ends in PASS. A second run from a second fresh copy also ended in PASS; `diff` of the two outputs with the CPU line removed was empty ("rebuild outputs identical except CPU line"); the second run reported 42.3 CPU seconds. The process is deterministic.

Independent of rebuild.sh, I compiled how-we-built-it/caykf.c myself twice (`cc -O2` and `cc -O0`) and ran it on the package's how-we-built-it/gen_H8_16_7_5.txt with the stated arguments (`5 1 50000 11 ... -`), environment variables KF_TT0/KF_TTR/KF_TTF unset:

```
log_O2 equals earlier replay log
sorted_O2 equals object body
log_O0 equals earlier replay log
sorted_O0 equals object body
raw outputs O2 and O0 identical
80ce9290d567fe3edf4c42bcbcd7d49132766283ea627dc2acc32c7e5bb9011a  obj_body.txt
80ce9290d567fe3edf4c42bcbcd7d49132766283ea627dc2acc32c7e5bb9011a  sorted_O2.txt
```

So the step 4 log equals logs/step4-earlier-replay.log byte for byte, the sorted output equals the object without its header line, and the result does not depend on the optimisation level. My compiler (gcc 14.2.0) and Python (3.13.5, numpy 2.5.5) differ from the claimant's stated gcc 12.2.0 / Python 3.13.18 / numpy 2.5.4, and the result is the same.

Reading of how-we-built-it/:

- Self-containment: rebuild.sh reads only files under how-we-built-it/ and object/, works in a `mktemp -d` folder removed on exit, and uses only a C compiler and python3 with numpy. The Python scripts import only sys, os, itertools, random and numpy; caykf.c includes only stdio, stdlib, string and stdint. No network access, no other input. The rebuild depends only on the package.
- Comparison with the object is honest: `grep -v '^#' object/... | cmp -s - step4.txt` is a byte comparison; the object has exactly one line starting with `#` and it is the first line, so this is the object without its first line. The same comparison is made for the expand.py output, and reps.py output is compared with coset_reps.txt by `cmp`.
- lingen.py: random start for the 8 x 6 part P from `random.Random(SEED)`; one step changes one random entry to one of the two other symbols; cost = sum over nonzero codewords of max(0, D - weight); kept if the cost does not rise, else kept with probability 0.02; stops at cost 0 or after STEPS steps; writes [I | P]. As described.
- padzero.py: prepends PAD zeros to each generator row. As described.
- hyp.py: for v in lexicographic order over F3^k, nonzero with first nonzero entry 1, writes the basis e_i - v_i e_p (p the first nonzero place of v) of v-perp multiplied by G, i.e. a generator of {mG : m.v = 0}; numbered from 0. As described.
- caykf.c: randomness only from a 64-bit xorshift seeded from SEED; no clock is read; the only environment variables read are KF_TT0, KF_TTR, KF_TTF (defaults 5, 10, 1.0), and rebuild.sh unsets them; start from D alone when INIT is `-`; bad cosets marked from all vectors of weight below d; moves swap one member for one non-member, chosen among sampled candidates biased to members with the most conflicts, ties broken at random; the removed coset is tabu for TT0 + rnd()%TTR + TTF*f steps with aspiration on a new lowest f at the current K; on f = 0 it writes the union when larger than any written before, stops when the written size reaches TARGET, otherwise adds a lowest-conflict non-member; status line every 2000 steps; words of each coset written with the representative in the non-pivot places. This matches COMMANDS.md. Two small imprecisions in the description, neither affecting the result: the f in the tenure is the value after the outgoing coset is removed and before the incoming one is added; and when all three low-conflict buckets are empty the added coset is the first minimum among 4096 random samples rather than a random choice among ties (this branch is not what the log shows being used, since b0..b2 are nonempty).
- reps.py writes the smallest word of each coset after checking every coset is complete; expand.py writes the sorted union of r + D. As described.
- CPU time: logs/rebuild-run.log reports `CPU seconds of all steps (user+system): 44.3`, matching README.md and COMMANDS.md; my runs gave 41.5 and 42.3 on comparable hardware, consistent with that.

## 4. The statements about the steps, own code

From mycheck.py (independent RREF over F3, my own coset labelling by reduction against the pivots of H8, my own enumeration of the 34113 vectors of weight at most 4):

```
A length 14 rows 8 rank 8 codewords distinct 6561 min nonzero weight 5 all-zero places []
00A length 16 rows 8 rank 8 codewords distinct 6561 min nonzero weight 5 all-zero places [0, 1]
H8 length 16 rows 7 rank 7 codewords distinct 2187 min nonzero weight 5 all-zero places [0, 1]
A generator systematic [I|P]: True
00A generator == 00 + A generator rows: True
00A code == {00a : a in A}: True
number of v (dim-7 subcodes): 3280
v number 8: (0, 0, 0, 0, 0, 1, 1, 1)
H_v8 has 2187 words; equals span(gen_H8): True
H8 inside 00A: True
vectors of weight <= 4: 34113
cosets total 19683 bad (hold a word of weight < 5): 10905 good: 8778
reps 11
reps in distinct cosets: True
H8 itself among the cosets: False
incompatible pairs among reps: 0
union of r+H8 size 24057 equals object word set: True
reps are smallest word of each coset: True
object cosets 11 counts [2187]
```

Statement by statement:

- gen_A_14_8_5.txt is a linear [14,8,5] code of the form [I | P]: confirmed.
- gen_A16_16_8_5.txt is A with two zero places in front, [16,8,5], 6561 words, zero in places 0 and 1: confirmed.
- 3280 subcodes of dimension 7; number 8 in the stated order is v = (0,0,0,0,0,1,1,1); {mG : m.v = 0} equals the span of gen_H8_16_7_5.txt, a linear [16,7,5] code of 2187 words: confirmed.
- H8 lies inside 00A: confirmed.
- Of the 3^9 = 19683 cosets of H8, 10905 hold a word of weight below 5 (H8 included) and 8778 do not: confirmed.
- The object is exactly the union of r + H8 for the 11 r in coset_reps.txt; 11 distinct cosets, each with all 2187 words; the 11 cosets are pairwise compatible (no difference r_i - r_j lies in a bad coset); H8 itself is not one of them; each r is the smallest word of its coset: confirmed.
- Step numbers (logs/step4-earlier-replay.log, reproduced exactly by my replays): 9 cosets at it=13, 10 at it=32690, 11 at it=32697, stop by target 11: confirmed. Step 1 reaches cost 0 at step 17050 (`code ok, iters 17050`): confirmed by both rebuilds.

## Problems found

None that affect the claim. Two minor wording imprecisions in the COMMANDS.md description of caykf.c are noted in section 3; the code itself does what the logs and the object show.

## Reasoning

The object file is the file named in the claim (sha256 matches), holds 24057 distinct words of length 16 over {0,1,2}, and every pair is at Hamming distance at least 5 by an exhaustive computation written from the definition. The live table, fetched today and identical to the claimant's snapshot, gives 19683 as the A3(16,5) lower bound and 77217 as the upper bound, with no note for this cell, so 24057 is strictly above the lower bound and within the upper bound. The rebuild uses only what is in the package, ends in PASS, is deterministic across two runs and across two optimisation levels on a newer compiler, reproduces the earlier step 4 log byte for byte, and its output equals the object byte for byte. Every structural statement in README.md about the four steps was confirmed with my own code.

pass: true
