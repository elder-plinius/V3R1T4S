# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0
n = 27, d = 10, w = 13, words read: 427
pairs checked: 90951 (all of them)
distance distribution: 10:15998 12:31854 14:10315 16:23914 18:8835 20:35
minimum distance: 10
table lower bound 425, upper bound 1406, size 427: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 2 to 7) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7
start words: 412
step 1: size 426, random seed 5007: RESULT FOUND pen 0 steps 36702386 restarts 18 cpu 255.9
step 2: size 427, random seed 1001: RESULT FOUND pen 0 steps 10975 restarts 0 cpu 1.4
search output equals the object (without its first line), byte for byte
PASS
```
