# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-13 (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 0.95 s, user 0.91 s, sys 0.03 s):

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

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-13; Linux x86-64, g++ 13.3.0, at nice 5; 33m54.24s user and 0m0.24s system CPU for the program and the compiler, 2034.5 CPU seconds or about 34 minutes):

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
