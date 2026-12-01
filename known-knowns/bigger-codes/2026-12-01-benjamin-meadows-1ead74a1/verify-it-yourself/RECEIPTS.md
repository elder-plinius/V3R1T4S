# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc
n = 22, d = 10, w = 9, words read: 36
pairs checked: 630 (all of them)
distance distribution: 10:464 12:76 14:73 16:3 18:14
minimum distance: 10
table lower bound 35, upper bound 51, size 36: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (macOS arm64, Apple clang 21.0):

```
seed sha256 9244457ee5655ad86bb9a3c281cd9f170017a312bf24a63e44b819310dd69381
start words: 27
step 1: size 36, random seed 5003: RESULT FOUND pen 0 steps 27165117 restarts 25 cpu 23.4
search output equals the object (without its first line), byte for byte
PASS
```
