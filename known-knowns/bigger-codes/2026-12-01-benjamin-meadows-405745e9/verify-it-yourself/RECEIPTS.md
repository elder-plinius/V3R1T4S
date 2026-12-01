# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c
n = 21, d = 6, w = 7, words read: 571
pairs checked: 162735 (all of them)
distance distribution: 6:27734 8:36766 10:69192 12:23654 14:5389
minimum distance: 6
table lower bound 570, upper bound 828, size 571: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 14 to 11) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 eaaf418526f3cf15c71347e1fd51c28efefb5f04ccf18531b4ebc4384effcf1a
start words: 570
step 1: size 571, random seed 5031: RESULT FOUND pen 0 steps 91398468 restarts 91 cpu 640.9
search output equals the object (without its first line), byte for byte
PASS
```
