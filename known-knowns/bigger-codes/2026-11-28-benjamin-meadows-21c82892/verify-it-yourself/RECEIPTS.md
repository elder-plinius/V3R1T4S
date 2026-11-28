# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854
n = 24, d = 4, w = 5, words read: 1926
pairs checked: 1853775 (all of them)
distance distribution: 4:82761 6:415257 8:849126 10:506631
minimum distance: 4
table lower bound 1923, upper bound 2011, size 1926: margin over the lower bound 3
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 11 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462
start words: 1923
step 1: size 1924, random seed 5004: RESULT FOUND pen 0 steps 61389265 restarts 0 cpu 1424.8
step 2: size 1925, random seed 5009: RESULT FOUND pen 0 steps 56800153 restarts 2150 cpu 1328.6
step 3: size 1926, random seed 1001: RESULT FOUND pen 0 steps 471760 restarts 9 cpu 11.3
search output equals the object (without its first line), byte for byte
PASS
```
