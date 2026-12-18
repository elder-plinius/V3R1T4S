# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220
n = 28, d = 8, w = 12, words read: 4965
pairs checked: 12323130 (all of them)
distance distribution: 8:625887 10:664727 12:4379780 14:2007558 16:3815347 18:467764 20:359084 22:143 24:2840
minimum distance: 8
table lower bound 4962, upper bound 17008, size 4965: margin over the lower bound 3
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 4 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 3 in this output is against the table's lower bound 4962 (label Pl) as read at 2026-12-18T17:33:23Z, the value run_checks.sh passes to the checker.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-8-12-4965words.txt 28 8 12 4965 4962 17008 65045bc3a9d0524c9077a4671aa8ec9da1acb41d67c971e4e23ca7beff16e220
python3 verify-it-yourself/planted_bugs.py object/A-28-8-12-4965words.txt 28 8 12 4965 4962 17008
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs g++ (C++17, `<bits/stdc++.h>`, threads) and Python 3; well under 1 GB of memory, 3 threads. It replays the last round of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-4964words.txt (our own 4964-word code), compiles how-we-built-it/plowscan.cpp and how-we-built-it/poolmisfhymt10.cpp, runs `plowscan 28 8 12 data/pd2812/pd-mosaic-r6.txt data/pd2812/pd-r7.low 8 3` in a temporary folder and checks the candidate file's sha256 (c023f648...) and that it is byte for byte the included how-we-built-it/candidates-4964words.low, then runs `poolmisfhymt10 28 8 12 data/pd2812/pd-mosaic-r6.txt data/pd2812/pd-r7.low data/pd2812/pd-r7 14018 3 30000 8 25000 0 6 700000 20 50 1 8` to its end, checks the log line `lane 14020 RESULT base 4964 best 4965 gain +1 improved 1 iterations 48000` and compares the lane's file `data/pd2812/pd-r7-s14020.txt` with the object byte for byte (the object's first line included). The rounds before the last one are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 14.2.0, at nice 5; 1m26.34s user and 0m0.45s system CPU for the programs and the compiler, 86.8 CPU seconds, 84 seconds of wall time), without its `progress` lines:

```
started 2026-12-18T17:20:05Z
start file sha256 116d3d1a871ab622d3f17299b85e8259f362e67232df07f817efe77b817a65bf
scanned 30421755 codeM 4964 kept 4150 hist 0 5460 1490 172 35 50 94 395 1418 30412641
candidate file sha256 c023f648dfe02b2dce6e90992bbe8c9c5164fb2372ee70f0d52ddcfefd3be3d0
candidate file equals how-we-built-it/candidates-4964words.low, byte for byte
poolmisfhymt10 base 4964 pool 4150 vertices 9114 hist c0=0 c1=496 c2=1490 c3=172 c4=35 c5=50 c6=94 c7=395 c8=1418
GRAPH V 9114 E 98851 avgdeg 21.692 maxdeg 338
adjbits 9.9 MiB
lane 14018 START sol 4964 base 4964
lane 14019 START sol 4964 base 4964
lane 14020 START sol 4964 base 4964
lane 14020 BEST iteration 8175 size 4965 gain +1
lane 14018 RESULT base 4964 best 4964 gain +0 improved 0 iterations 48000 hy 7.79 bp -4.32/0
lane 14019 RESULT base 4964 best 4964 gain +0 improved 0 iterations 48000 hy 6.33 bp -3.36/0
lane 14020 RESULT base 4964 best 4965 gain +1 improved 1 iterations 48000 hy 7.70 bp -4.30/0
RESULT winner lane 2 seed 14020 best 4965 gain +1 wrote data/pd2812/pd-r7.txt
0m0.000000s 0m0.000000s
1m26.340000s 0m0.450000s
finished 2026-12-18T17:21:29Z
lane 14020 output equals the object, byte for byte
PASS
```

The scan's histogram counts every weight-12 word by its number of conflicting code words (0, 1, ..., 8, more than 8); the 5460 words with one include the 4964 code words themselves, so the candidates with one are 496.

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the exact commands of the last round, and the rounds before it; how-we-built-it/logs/ holds the log of the original round (original-run.log), the output of the replay above (rebuild-run.log) and the ancestry of the start code (lineage.tsv).
