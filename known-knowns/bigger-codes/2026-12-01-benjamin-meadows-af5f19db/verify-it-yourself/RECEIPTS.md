# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e
n = 26, d = 12, w = 11, words read: 42
pairs checked: 861 (all of them)
distance distribution: 12:657 14:25 16:159 18:1 20:19
minimum distance: 12
table lower bound 41, upper bound 66, size 42: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (macOS arm64, Apple clang 21.0):

```
seed sha256 12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff
start words: 37
step 1: size 42, random seed 5007: RESULT FOUND pen 0 steps 4228265 restarts 3 cpu 4.7
search output equals the object (without its first line), byte for byte
PASS
```
