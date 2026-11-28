# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003
n = 31, d = 10, w = 14, words read: 1771
pairs checked: 1567335 (all of them)
distance distribution: 10:132433 12:264204 14:331975 16:455341 18:258381 20:104812 22:16355 24:3104 26:379 28:351
minimum distance: 10
table lower bound 1539, upper bound 13519, size 1771: margin over the lower bound 232
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 14) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3
start words: 1467
step 1: size 1540, random seed 5003: RESULT FOUND pen 0 steps 270 restarts 0 cpu 3.6
step 2: size 1541, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.7
step 3: size 1542, random seed 1002: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.7
step 4: size 1543, random seed 1003: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.8
step 5: size 1544, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.7
... (225 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 231: size 1770, random seed 5005: RESULT FOUND pen 0 steps 5593274 restarts 5 cpu 164.4
step 232: size 1771, random seed 1001: RESULT FOUND pen 0 steps 2000346 restarts 2 cpu 60.4
search output equals the object (without its first line), byte for byte
PASS
```
