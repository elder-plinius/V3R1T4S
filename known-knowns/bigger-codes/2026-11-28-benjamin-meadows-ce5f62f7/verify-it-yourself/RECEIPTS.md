# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091
n = 29, d = 12, w = 13, words read: 154
pairs checked: 11781 (all of them)
distance distribution: 12:5523 14:85 16:5210 18:53 20:903 22:5 24:2
minimum distance: 12
table lower bound 153, upper bound 441, size 154: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 696781ad27eb2dbc4d9c93aae10cffa2ebebec0478a209f784f16b0bd5092937
start words: 153
step 1: size 154, random seed 3002: RESULT FOUND pen 0 steps 401082356 restarts 0 cpu 1413.7
search output equals the object (without its first line), byte for byte
PASS
```
