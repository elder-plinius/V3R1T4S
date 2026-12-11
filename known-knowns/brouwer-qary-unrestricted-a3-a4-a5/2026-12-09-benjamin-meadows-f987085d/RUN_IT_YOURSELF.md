# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f987085d9204033c72c32ebc557d735cc4ef5d045365525bc2ac4ae2583e1c0f
q = 3, n = 16, d = 5, words read: 23328
distinct words: 23328
deletion test: no two words agree after deleting any 4 places (all 1820 sets), so every pair is at distance >= 5
words 13935 and 14598 are at distance 5
minimum distance: 5
table lower bound 19683, upper bound 77217, size 23328: margin over the lower bound 3645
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
python3 verify-it-yourself/check_qary.py object/A3-16-5-23328words.txt 3 16 5 23328 19683 77217 f987085d9204033c72c32ebc557d735cc4ef5d045365525bc2ac4ae2583e1c0f
python3 verify-it-yourself/planted_bugs.py object/A3-16-5-23328words.txt 3 16 5 23328 19683 77217
```

check_qary.py arguments: code file, q, n, d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3 with numpy. It compiles the two search programs, writes the three generator files again and compares them with the files in how-we-built-it/, reruns steps 1 to 5 (each working on what the step before wrote; the sha256 of the step 3 start code is checked, and the step 5 search log is compared with the original one line for line), compares the step 5 code with the object byte for byte, and writes the code again from how-we-built-it/coset_reps.txt without any search. Output of one replay (how-we-built-it/logs/rebuild-run.log; Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5; 591.9 CPU seconds in all, compiling included):

```
== step 1: the linear [14,8,5] code A
code ok, iters 17050 weights {0: 1, 5: 140, 6: 280, 7: 508, 8: 1120, 9: 1344, 10: 1540, 11: 868, 12: 616, 13: 112, 14: 32}
generator equals how-we-built-it/gen_A_14_8_5.txt
== step 2: the linear [16,7,5] code D7
genD7.txt: [16,7,5]
generator equals how-we-built-it/gen_D_16_7_5.txt
== step 3: start code, a union of cosets of D7
n=16 k=7 d=5 min distance of D = 5, quotient 3^9 = 19683, seed=1 iters=200000 target=30
bad cosets (incl. D) = 9375, good = 10308
start: 1 cosets = 2187 words
it=1 best=2 cosets = 4374 words
it=2 best=3 cosets = 6561 words
it=3 best=4 cosets = 8748 words
it=4 best=5 cosets = 10935 words
it=5 best=6 cosets = 13122 words
it=6 best=7 cosets = 15309 words
it=7 best=8 cosets = 17496 words
it=9 best=9 cosets = 19683 words
it=20000 cur=9 best=9
it=40000 cur=9 best=9
it=60000 cur=9 best=9
it=63944 best=10 cosets = 21870 words
it=80000 cur=10 best=10
it=100000 cur=10 best=10
it=120000 cur=10 best=10
it=140000 cur=10 best=10
it=160000 cur=9 best=10
it=180000 cur=9 best=10
it=200000 cur=9 best=10
done: best=10 cosets words=21870
wrote 21870 words to step3raw.txt
step 3 code: 21870 words, sha256 5e970474847b71371660949c836dc3ce47011543a28b6579262c7507a580df54
== step 4: the linear [16,6,5] code D6z
genD6z.txt: [16,6,5]
generator equals how-we-built-it/gen_D_16_6_5_z7.txt
== step 5: tabu search over the cosets of D6z, from the step 3 code
step 5 log equals how-we-built-it/logs/original-step5.log, line for line
caykf n=16 k=6 d=5 min distance of D = 5, quotient 3^10 = 59049, seed=1 iters=1000000 target=60 tt=5+rnd(10)+1.00*f
bad cosets (incl. D) = 14265, good = 44784
init: 21870 words, 30 cosets, f=0
it=1254 cosets 31 = 22599 words written
...
done: best=32 cosets words=23328
step 5 code: 23328 words, sha256 40c94fa63fe620e6a2cd510e668f90b891a791213b3d9a76baadb03ad233e848
CPU seconds of all steps (user+system): 591.9
step 5 output equals the object (without its first line), byte for byte
== the same code from its coset representatives, without search
32 cosets of 729 words -> reps.txt
coset representatives equal how-we-built-it/coset_reps.txt
23328 words -> expanded.txt
code from coset representatives equals the object (without its first line)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the programs and the exact commands; how-we-built-it/logs/ holds the original step 5 log and the output of a replay.
