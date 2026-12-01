# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 cfad0332cf30e421753a4f94db1c322e0174440268568cf1762784619de0d5f5
n = 27, d = 8, w = 8, words read: 780
pairs checked: 303810 (all of them)
distance distribution: 8:90059 10:20018 12:161765 14:19191 16:12777
minimum distance: 8
table lower bound 778, upper bound 1252, size 780: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 14 to 13) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 694f8a31fd4212b9d1f5243df089fefaab03b54c0b633790882f1a45e2fc6c37
start words: 778
step 1: size 779, random seed 5021: RESULT FOUND pen 0 steps 69037809 restarts 69 cpu 704.8
step 2: size 780, random seed 5019: RESULT FOUND pen 0 steps 31002202 restarts 31 cpu 318.9
search output equals the object (without its first line), byte for byte
PASS
```
