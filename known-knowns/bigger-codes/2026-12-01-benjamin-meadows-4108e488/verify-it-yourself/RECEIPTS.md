# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 4108e488a7b16012d5428241a709b78d01fd0a5ee5e3506ebdff875b0c68cdef
n = 31, d = 10, w = 14, words read: 1777
pairs checked: 1577976 (all of them)
distance distribution: 10:132622 12:265661 14:334029 16:458585 18:260772 20:105833 22:16614 24:3129 26:380 28:351
minimum distance: 10
table lower bound 1771, upper bound 13519, size 1777: margin over the lower bound 6
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 18 to 6) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3
start words: 1467
step 1: size 1540, random seed 5003: RESULT FOUND pen 0 steps 270 restarts 0 cpu 3.2
step 2: size 1541, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.3
step 3: size 1542, random seed 1002: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.5
step 4: size 1543, random seed 1003: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.6
step 5: size 1544, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.4
... (231 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 237: size 1776, random seed 5023: RESULT FOUND pen 0 steps 5025391 restarts 5 cpu 143.5
step 238: size 1777, random seed 5019: RESULT FOUND pen 0 steps 24014560 restarts 24 cpu 662.9
search output equals the object (without its first line), byte for byte
PASS
```
