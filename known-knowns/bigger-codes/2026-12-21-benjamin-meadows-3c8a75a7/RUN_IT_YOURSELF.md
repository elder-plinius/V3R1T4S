# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448
n = 28, d = 8, w = 12, words read: 4968
pairs checked: 12338028 (all of them)
distance distribution: 8:626596 10:666335 12:4383512 14:2011495 16:3818855 18:468920 20:359337 22:125 24:2853
minimum distance: 8
table lower bound 4962, upper bound 17008, size 4968: margin over the lower bound 6
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 6 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 6 in this output is against the table's lower bound 4962 (label Pl) as read at 2026-12-21T22:19:50Z, the value run_checks.sh passes to the checker.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-8-12-4968words.txt 28 8 12 4968 4962 17008 3c8a75a7bc5d8bd74b0a405b781f985df1452a22fbe01f6275a8df51a22e8448
python3 verify-it-yourself/planted_bugs.py object/A-28-8-12-4968words.txt 28 8 12 4968 4962 17008
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs GNU g++ with libstdc++ (C++17, `<bits/stdc++.h>`, threads) and Python 3; about 0.6 GB of memory, one thread. The search draws random numbers through `std::uniform_real_distribution` and computes weights with `std::pow`, so another C++ standard library (for example libc++) can make different draws; the replay below ran on Linux x86-64. It replays the last round of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-4967words.txt (our own 4967-word code), of the included candidate file and of how-we-built-it/novelty-6913words.txt, compiles how-we-built-it/plowscanfast.cpp and how-we-built-it/poolmisfhymt18.cpp, runs `plowscanfast 28 8 12 data/br2812/c3/r3-b2.txt data/br2812/c3/r4-b2.low 8 1` in a temporary folder and checks the candidate file's sha256 (f8992ace...) and that it is byte for byte the included how-we-built-it/candidates-4967words.low, then runs `poolmisfhymt18 28 8 12 data/br2812/c3/r3-b2.txt data/br2812/c3/r4-b2.low data/br2812/c3/r4-b2 970342 1 60000 8 25000 0 6 700000 20 50 1 4 data/br2812/c3/r4-curunion.words 5 2` to its end, checks the log line `lane 970342 RESULT base 4967 best 4968 gain +1 improved 1 iterations 60000` and compares the file `data/br2812/c3/r4-b2.txt` the program writes with the object byte for byte (the object's first line included). The rounds before the last one are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 14.2.0, at nice 10; 0m57.92s user and 0m0.47s system CPU for the programs, the compiler and the script's small sha256 and cmp steps, 58.4 CPU seconds, 58 seconds of wall time):

```
started 2026-12-21T22:16:25Z
start file sha256 ef5c7fec5cc6a55c7dfc867dda506380ef42fca1676f76d2e763971b8562bd71
novelty list sha256 8e7335cc29864dbdbb453af7f2e4accf421c8145ca830a19e9e8d792bac14bfa
scanned 30421755 codeM 4967 kept 4348 hist 0 5408 1529 192 40 58 105 414 1569 30412440
candidate file sha256 f8992ace75bb9229fd4668d02f7f1650cb12e182845d163fb36c9756f8309203
candidate file equals how-we-built-it/candidates-4967words.low, byte for byte
hubids 2146 cumweight 1394926.5
poolmisfhymt18 base 4967 pool 4348 vertices 9315 hist c0=0 c1=441 c2=1529 c3=192 c4=40 c5=58 c6=105 c7=414 c8=1569
GRAPH V 9315 E 132113 avgdeg 28.366 maxdeg 330
adjbits 10.4 MiB
lane 970342 START sol 4967 base 4967
lane 970342 BEST iteration 3714 size 4968 gain +1
lane 970342 progress it 25000 cur 4968 best 4968 gain +1 log 0 hy 6.08 bp -5.39/-1
lane 970342 progress it 50000 cur 4968 best 4968 gain +1 log 0 hy 6.06 bp -5.38/-1
lane 970342 RESULT base 4967 best 4968 gain +1 improved 1 iterations 60000 hy 6.06 bp -5.38/-1
RESULT winner lane 0 seed 970342 best 4968 gain +1 wrote data/br2812/c3/r4-b2.txt
0m0.000000s 0m0.000000s
0m57.920000s 0m0.470000s
finished 2026-12-21T22:17:23Z
output data/br2812/c3/r4-b2.txt equals the object, byte for byte
PASS
```

The scan's histogram counts every weight-12 word by its number of conflicting code words (0, 1, ..., 8, more than 8); the 5408 words with one include the 4967 code words themselves, so the candidates with one are 441.

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the exact commands of the last round, and the rounds before it; how-we-built-it/logs/ holds the log of the original round (original-run.log), the output of the replay above (rebuild-run.log) and the ancestry of the start code (lineage.tsv with lineage-lists.tsv).
