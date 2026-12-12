# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c
q = 3, n = 12, d = 5, words read: 756
distinct words: 756
deletion test: no two words agree after deleting any 4 places (all 495 sets), so every pair is at distance >= 5
words 221 and 252 are at distance 5
minimum distance: 5
table lower bound 729, upper bound 1557, size 756: margin over the lower bound 27
PASS
== planted bugs (each must be rejected) and a known code (must pass)
planted bug: pair moved too close (word 1 brought to distance 4 from word 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: bad symbol (word 1, place 0 set to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
known code: ternary Golay code, 729 words, length 11, d = 5 -> checker exit 0, last line PASS (accepted, as required)
PASS
PASS
```

The two parts can also be run one at a time:

```sh
python3 verify-it-yourself/check_qary.py object/A3-12-5-756words.txt 3 12 5 756 729 1557 b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c
python3 verify-it-yourself/planted_bugs.py object/A3-12-5-756words.txt 3 12 5 756 729 1557
```

check_qary.py arguments: code file, q, n, d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs g++ and Python 3 (standard library only). It compiles the three search programs, reruns steps 1 to 4 (each working on what the step before wrote), compares the three generator files with the ones in how-we-built-it/ and the file step 4 writes with the object byte for byte, recomputes the coset representatives from the object and writes the code again from how-we-built-it/coset_reps.txt without any search. Output of one replay (how-we-built-it/logs/rebuild-run.log; Debian 12 Linux x86-64, g++ 12.2.0, Python 3.13.18; 25.4 CPU seconds in all, compiling included):

```
== step 1: the linear [8,3,5] code C
RESULT n=8 k=3 dmin=5 seed=404 steps=300000 beststep=6 objective=powpen noise=20 minweight=5 score=0 viol=0
gen_C_8_3_5.txt equals how-we-built-it/gen_C_8_3_5.txt
== step 2: the linear [12,3,5] code D, C with four zero places put after it
gen_D_12_3_5.txt equals how-we-built-it/gen_D_12_3_5.txt
== step 3: the linear [12,6,5] code S, D extended by three seeded coset representatives
wrote gen_S_12_6_5.txt k6 chosen 69730 43653 2389
gen_S_12_6_5.txt equals how-we-built-it/gen_S_12_6_5.txt
== step 4: tabu search for 28 pairwise compatible cosets of D, started from the 27 cosets of D in S
CF2STATS n=12 k=3 linmin=5 m=9 syndromes=19683 good=13888 targettotal=28 T=27
CF2GRAPH badedges=30562720 avgdeg=4401.313 mind=3192 maxd=5304 cache=0 membytes=24109568
CF2SEED nonzero=26 total=27
CF2START energy=1 size=27 mode=seed
CF2TRACE it=100000 energy=1 best=1 steps=100000 cu=1 delta=0
CF2KICK it=100001 energy=13 best=1 kick=3
CF2BEST it=111206 energy=0
CF2RESULT bestenergy=0 target_nonzero=27 totaltarget=28 iterations=1000000 bestit=111206
CF2VERIFY pairwise=1 totalclique=28 words=756
CF2WROTE A3-12-5-756words.txt words=756
CPU seconds of compiling and steps 1 to 4 (user+system): 25.4
step 4 code: 756 words, sha256 of the file b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c
step 4 output equals object/A3-12-5-756words.txt, byte for byte
== the same code from its coset representatives, without search
28 cosets of 27 words -> reps.txt
coset representatives equal how-we-built-it/coset_reps.txt
756 words -> expanded.txt
code from coset representatives equals the object's 756 words (the file without its two lines starting with #)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the programs and the exact commands; how-we-built-it/logs/ holds the output of a replay.
