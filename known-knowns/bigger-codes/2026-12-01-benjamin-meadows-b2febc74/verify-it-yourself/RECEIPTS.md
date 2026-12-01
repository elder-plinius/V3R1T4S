# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 b2febc74f97e8de2741e56c428e7cff314a6418e41c623fe9c9c0ef4d274d302
n = 31, d = 14, w = 14, words read: 75
pairs checked: 2775 (all of them)
distance distribution: 14:1971 16:222 18:135 20:420 26:1 28:26
minimum distance: 14
table lower bound 66, upper bound 167, size 75: margin over the lower bound 9
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 8 to 2) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 892ec73137a83c55a5265dc7e029a9a5bc4becbc004905b2e401afe3edcc6722
start words: 46
step 1: size 67, random seed 5003: RESULT FOUND pen 0 steps 70243170 restarts 67 cpu 206.0
step 2: size 68, random seed 1001: RESULT FOUND pen 0 steps 354 restarts 0 cpu 0.5
step 3: size 69, random seed 1001: RESULT FOUND pen 0 steps 3 restarts 0 cpu 0.5
step 4: size 70, random seed 1001: RESULT FOUND pen 0 steps 16 restarts 0 cpu 0.5
step 5: size 71, random seed 1001: RESULT FOUND pen 0 steps 562 restarts 0 cpu 0.5
step 6: size 72, random seed 1001: RESULT FOUND pen 0 steps 140 restarts 0 cpu 0.5
step 7: size 73, random seed 1001: RESULT FOUND pen 0 steps 411 restarts 0 cpu 0.5
step 8: size 74, random seed 1001: RESULT FOUND pen 0 steps 377 restarts 0 cpu 0.5
step 9: size 75, random seed 1001: RESULT FOUND pen 0 steps 512 restarts 0 cpu 0.5
search output equals the object (without its first line), byte for byte
PASS
```
