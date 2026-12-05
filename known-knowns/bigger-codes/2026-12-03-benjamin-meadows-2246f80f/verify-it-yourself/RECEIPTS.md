# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-03 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120
n = 26, d = 8, w = 9, words read: 891
pairs checked: 396495 (all of them)
distance distribution: 8:83252 10:38040 12:184861 14:58928 16:28859 18:2555
minimum distance: 8
table lower bound 890, upper bound 1901, size 891: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 12 to 9) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-03 (Linux x86-64, g++ 14.2):

```
seed sha256 869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b
start words: 890
step 1: size 891, random seed 5037: RESULT FOUND pen 0 steps 50033414 restarts 50 cpu 1287.4
search output equals the object (without its first line), byte for byte
PASS
```
