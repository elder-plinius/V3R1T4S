# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa
n = 23, d = 6, w = 11, words read: 3647
pairs checked: 6648481 (all of them)
distance distribution: 6:247607 8:769099 10:1841444 12:2128139 14:1195797 16:414441 18:49387 20:1803 22:764
minimum distance: 6
table lower bound 3646, upper bound 7953, size 3647: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 f73cb219d70328d91ae195e48f196332a65c6edc18b27fc902f996d678a822ea
start words: 3646
step 1: size 3647, random seed 5025: RESULT FOUND pen 0 steps 5022163 restarts 5 cpu 230.4
search output equals the object (without its first line), byte for byte
PASS
```
