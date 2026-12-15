# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422
n = 27, d = 8, w = 12, words read: 3425
pairs checked: 5863600 (all of them)
distance distribution: 8:616188 10:344578 12:2362808 14:1090408 16:1130237 18:263128 20:53913 22:1054 24:1286
minimum distance: 8
table lower bound 3399, upper bound 10460, size 3425: margin over the lower bound 26
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 26 in this output is against the table's lower bound 3399 (label Fra) as read on 2026-12-15, the value run_checks.sh passes to the checker. The merged claim #1449, the best value known for this cell, has 3401 words, 24 fewer than the object.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3425words.txt 27 8 12 3425 3399 10460 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3425words.txt 27 8 12 3425 3399 10460
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs g++ (C++17, `<bits/stdc++.h>`, threads) and Python 3; about 1 GB of memory, 3 threads. It replays the last round of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-3424words.txt (our own 3424-word code), compiles how-we-built-it/plowscan.cpp and how-we-built-it/poolmisfhymt10.cpp, runs `plowscan 27 8 12 data/s7/union27-a3pop.txt data/s7/union27-a3pop.low 4 2` and checks the candidate file's sha256 (7d89e76c...), then runs `poolmisfhymt10 27 8 12 data/s7/union27-a3pop.txt data/s7/ch27s3-r1.low data/s7/ch27s3-r1 12800 3 250000 4 25000 0 6 700000 20 50 1 4` in a temporary folder, copies the file `data/s7/ch27s3-r1-s12801.txt` as soon as the lane with seed 12801 writes it, stops the program, checks the log line `lane 12801 BEST iteration 101618 size 3425` and compares the copy with the object byte for byte (the object's first line included). The rounds before the last one are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 13.3.0, at nice 5; 1m9.44s user and 0m1.83s system CPU for the programs and the compiler, 71.3 CPU seconds, 42 seconds of wall time), without its `progress` lines:

```
started 2026-12-15T01:21:25Z
start file sha256 6fd6d1f399f49b37eec16485c28ff623623f17ab976c009fdd9abd568708fadf
scanned 17383860 codeM 3424 kept 64973 hist 0 4555 5804 17358 40680 17315463
candidate file sha256 7d89e76c8c538fa46f0eb9f6189b205710061bf1751de242e6703da17c37eda4
poolmisfhymt10 base 3424 pool 64973 vertices 68397 hist c0=0 c1=1131 c2=5804 c3=17358 c4=40680
GRAPH V 68397 E 25378201 avgdeg 742.085 maxdeg 2830
adjbits 557.8 MiB
lane 12801 START sol 3424 base 3424
lane 12802 START sol 3424 base 3424
lane 12800 START sol 3424 base 3424
lane 12801 BEST iteration 101618 size 3425 gain +1
0m0.000000s 0m0.000000s
1m9.440000s 0m1.830000s
finished 2026-12-15T01:22:07Z
lane 12801 output equals the object, byte for byte
PASS
```

The scan's histogram counts every weight-12 word by its number of conflicting code words (0, 1, 2, 3, 4, more than 4); the 4555 words with one include the 3424 code words themselves, so the candidates with one are 1131.

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the exact commands of the last round, and the rounds before it; how-we-built-it/logs/ holds the log of the original last round (original-run.log), the output of the replay above (rebuild-run.log) and the ancestry of the start code (lineage.tsv).
