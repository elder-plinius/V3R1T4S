# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35
n = 27, d = 8, w = 12, words read: 3401
pairs checked: 5781700 (all of them)
distance distribution: 8:640861 10:308695 12:2417553 14:999161 16:1122065 18:240860 20:50318 22:899 24:1288
minimum distance: 8
table lower bound 3399, upper bound 10460, size 3401: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 9 to 10) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 2 in this output is against the table's lower bound 3399 (label Fra) as read on 2026-12-13, the value run_checks.sh passes to the checker. The merged claim #1347, the best value known for this cell, has 3400 words, 1 fewer than the object.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3401words.txt 27 8 12 3401 3399 10460 f487ad89951c87bef7287d9dcfde51cda0505851d354fdba17158500cbd1db35
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3401words.txt 27 8 12 3401 3399 10460
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3; one core. It replays run 14 of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-3400words.txt (our own 3400-word code, the object of pull request #1347), compiles how-we-built-it/cwbst.cpp, runs `cwbst 27 12 8 3401 5081 7200 out-3401.txt how-we-built-it/start-3400words.txt 5 15 1000000`, checks that the run ends with penalty 0 after 42004113 steps and compares out-3401.txt with the object without its first line, byte for byte. Runs 1 to 13 are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 13.3.0, at nice 5; 33m54.24s user and 0m0.24s system CPU for the program and the compiler, 2034.5 CPU seconds or about 34 minutes):

```
started 2026-12-13T04:51:52Z
start file sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
padlib size 8 minpen 2 base 3400
RESULT FOUND pen 0 steps 42004113 restarts 42 cpu 2033.3
0m0.000000s 0m0.000000s
33m54.240000s 0m0.240000s
finished 2026-12-13T05:25:47Z
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the program and the exact commands of all 14 runs; how-we-built-it/logs/ holds the record of the original runs (original-runs.tsv for the chain, runs-at-3401-and-3402.tsv for every finished run at those two sizes) and the output of the replay above.
