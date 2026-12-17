# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 ad02e3af44ab64bd12322309ecb52ce41b10475ac483b42f226973a2f5d6d3b8
q = 3, n = 16, d = 5, words read: 24057
distinct words: 24057
deletion test: no two words agree after deleting any 4 places (all 1820 sets), so every pair is at distance >= 5
words 6075 and 15309 are at distance 5
minimum distance: 5
table lower bound 19683, upper bound 77217, size 24057: margin over the lower bound 4374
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
python3 verify-it-yourself/check_qary.py object/A3-16-5-24057words.txt 3 16 5 24057 19683 77217 ad02e3af44ab64bd12322309ecb52ce41b10475ac483b42f226973a2f5d6d3b8
python3 verify-it-yourself/planted_bugs.py object/A3-16-5-24057words.txt 3 16 5 24057 19683 77217
```

check_qary.py arguments: code file, q, n, d, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C compiler and Python 3 with numpy. It compiles the search program, writes the three generator files again and compares them with the files in how-we-built-it/, reruns steps 1 to 4 (each working on what the step before wrote; the step 4 search log is compared with how-we-built-it/logs/step4-earlier-replay.log line for line), compares the step 4 code with the object byte for byte, and writes the code again from how-we-built-it/coset_reps.txt without any search. Output of one replay (how-we-built-it/logs/rebuild-run.log; Debian 12 Linux x86-64, gcc 12.2.0 (cc), Python 3.13.18 with numpy 2.5.4; 44.3 CPU seconds in all, compiling included):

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
CPU seconds of all steps (user+system): 44.3
step 4 output equals the object (without its first line), byte for byte
== the same code from its coset representatives, without search
11 cosets of 2187 words -> reps.txt
coset representatives equal how-we-built-it/coset_reps.txt
24057 words -> expanded.txt
code from coset representatives equals the object (without its first line)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the construction, the programs and the exact commands; how-we-built-it/logs/ holds the step 4 log of an earlier replay and the output of the replay above.
