# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d
q = 3, n = 15, d = 5, words read: 10206
distinct words: 10206
deletion test: no two words agree after deleting any 4 places (all 1365 sets), so every pair is at distance >= 5
words 2754 and 2917 are at distance 5
minimum distance: 5
table lower bound 7929, upper bound 29213, size 10206: margin over the lower bound 2277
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
python3 verify-it-yourself/check_qary.py object/A3-15-5-10206words.txt 3 15 5 10206 7929 29213 fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d
python3 verify-it-yourself/planted_bugs.py object/A3-15-5-10206words.txt 3 15 5 10206 7929 29213
```

check_qary.py arguments: code file, q, n, d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3 with numpy. It compiles the two search programs, writes the three generator files again and compares them with the files in how-we-built-it/, reruns steps 1 to 5 (each working on what the step before wrote; the sha256 of the step 3 start code is checked, and the step 5 search log is compared with the original one line for line), compares the step 5 code with the object byte for byte, and writes the code again from how-we-built-it/coset_reps.txt without any search. Output of one replay (how-we-built-it/logs/rebuild-run.log; Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5; 88.6 CPU seconds in all, compiling included):

```
== step 1: the linear [14,8,5] code A
code ok, iters 17050 weights {0: 1, 5: 140, 6: 280, 7: 508, 8: 1120, 9: 1344, 10: 1540, 11: 868, 12: 616, 13: 112, 14: 32}
generator equals how-we-built-it/gen_A_14_8_5.txt
== step 2: the linear [15,7,5] code D
genD.txt: [15,7,5]
generator equals how-we-built-it/gen_D_15_7_5.txt
== step 3: start code, a union of cosets of D
n=15 k=7 d=5 minimum distance of C = 5, quotient 3^8 = 6561
good cosets: 1568
compatibility graph on good cosets: 1568 vertices, 159424 edges, density 0.1298
greedy: 3 good cosets (+C itself)
branch and bound: nodes 1993 (optimal)
result: cosets=4 words=8748 exact=1
wrote 8748 words to step3raw.txt
step 3 code: 8748 words, sha256 9cc3325911f6e558068d99dcfef6ffee221c9fc7907e4c66084ab231e474fe76
== step 4: the hyperplane subcodes of D; number 185 is the [15,6,5] code H
1093 hyperplane subcodes written
generator of subcode 185 equals how-we-built-it/gen_H_15_6_5.txt
== step 5: tabu search over the cosets of H, from the step 3 code
step 5 log equals how-we-built-it/logs/original-step5.log, line for line
caykf n=15 k=6 d=5 min distance of D = 5, quotient 3^9 = 19683, seed=1 iters=50000 target=999 tt=5+rnd(10)+1.00*f
bad cosets (incl. D) = 10137, good = 9546
init: 8748 words, 12 cosets, f=0
it=126 cosets 13 = 9477 words written
it=129 cosets 14 = 10206 words written
...
done: best=14 cosets words=10206
step 5 code: 10206 words, sha256 10ee2759b6eea260a30b9aed3cd638a6aba92bef322938a528f3a4630a83ba7b
CPU seconds of all steps (user+system): 88.6
step 5 output equals the object (without its first line), byte for byte
== the same code from its coset representatives, without search
14 cosets of 729 words -> reps.txt
coset representatives equal how-we-built-it/coset_reps.txt
10206 words -> expanded.txt
code from coset representatives equals the object (without its first line)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the programs and the exact commands; how-we-built-it/logs/ holds the original step 5 log and the output of a replay.
