# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 ead77b301474eb032d0e3c60c9dfa96150ac5804eac87427e3acaf517264d8e3
n = 26, d = 8, w = 12, words read: 3140
pairs checked: 4928230 (all of them)
distance distribution: 8:582227 10:291683 12:2101916 14:883108 16:848019 18:196105 20:23822 24:1350
minimum distance: 8
table lower bound 3108, upper bound 6741, size 3140: margin over the lower bound 32
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 32 in this output is against the table's lower bound 3108 (label Šim) as read at 2026-12-18T17:33:23Z, the value run_checks.sh passes to the checker.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-8-12-3140words.txt 26 8 12 3140 3108 6741 ead77b301474eb032d0e3c60c9dfa96150ac5804eac87427e3acaf517264d8e3
python3 verify-it-yourself/planted_bugs.py object/A-26-8-12-3140words.txt 26 8 12 3140 3108 6741
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs g++ (C++17, `<bits/stdc++.h>`, threads) and Python 3; about 1 GB of memory, 3 threads. It replays the last round of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-3139words.txt (our own 3139-word code), compiles how-we-built-it/plowscan.cpp and how-we-built-it/poolmisfhymt10.cpp, runs `plowscan 26 8 12 data/c8pop/r4-mosaic.txt data/c8pop/r4.low 8 3` in a temporary folder and checks the candidate file's sha256 (56de44e1...), then runs `poolmisfhymt10 26 8 12 data/c8pop/r4-mosaic.txt data/c8pop/r4.low data/c8pop/r4-a 9006 3 10000 8 10000 0 6 700000 20 50 1 8` to its end, checks the log line `lane 9008 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000` and compares the lane's file `data/c8pop/r4-a-s9008.txt` with the object byte for byte (the object's first line included). The rounds before the last one are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 14.2.0, at nice 5; 2m16.99s user and 0m0.98s system CPU for the programs and the compiler, 138.0 CPU seconds, 94 seconds of wall time), without its `progress` lines:

```
started 2026-12-18T17:20:05Z
start file sha256 3c5917fab2d11d6a73ec2586c9ad6ec70dae34c132c3b8e10f84ba73b82dedc6
scanned 9657700 codeM 3139 kept 59532 hist 0 7292 2166 3467 3233 6498 7317 12251 20447 9595029
candidate file sha256 56de44e1e6aa70089465c36c7346a5095678add8ea054dac2bd167f999e68a58
poolmisfhymt10 base 3139 pool 59532 vertices 62671 hist c0=0 c1=4153 c2=2166 c3=3467 c4=3233 c5=6498 c6=7317 c7=12251 c8=20447
GRAPH V 62671 E 49486297 avgdeg 1579.241 maxdeg 3848
adjbits 468.6 MiB
lane 9006 START sol 3139 base 3139
lane 9007 START sol 3139 base 3139
lane 9008 START sol 3139 base 3139
lane 9008 BEST iteration 5137 size 3140 gain +1
lane 9006 BEST iteration 11933 size 3140 gain +1
lane 9008 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000 hy 9.11 bp -7.03/0
lane 9006 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000 hy 8.84 bp -6.85/0
lane 9007 RESULT base 3139 best 3139 gain +0 improved 0 iterations 16000 hy 7.82 bp -6.59/0
RESULT winner lane 2 seed 9008 best 3140 gain +1 wrote data/c8pop/r4-a.txt
0m0.000000s 0m0.000000s
2m16.990000s 0m0.980000s
finished 2026-12-18T17:21:39Z
lane 9008 output equals the object, byte for byte
PASS
```

The scan's histogram counts every weight-12 word by its number of conflicting code words (0, 1, ..., 8, more than 8); the 7292 words with one include the 3139 code words themselves, so the candidates with one are 4153.

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the exact commands of the last round, and the rounds before it; how-we-built-it/logs/ holds the log of the original round (original-run.log), the output of the replay above (rebuild-run.log) and the ancestry of the start code (lineage.tsv).
