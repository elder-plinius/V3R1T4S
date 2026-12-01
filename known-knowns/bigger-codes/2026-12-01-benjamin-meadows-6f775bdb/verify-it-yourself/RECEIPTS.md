# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca
n = 31, d = 10, w = 9, words read: 234
pairs checked: 27261 (all of them)
distance distribution: 10:7244 12:7515 14:7666 16:4251 18:585
minimum distance: 10
table lower bound 232, upper bound 822, size 234: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 9) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (macOS arm64, Apple clang 21.0):

```
seed sha256 2aab3367bafb356d044ef8332e0e9d9e56e8c904f9c4eaade6d763f86a526990
start words: 203
step 1: size 233, random seed 5003: RESULT FOUND pen 0 steps 7724486 restarts 5 cpu 14.1
step 2: size 234, random seed 1001: RESULT FOUND pen 0 steps 2711237 restarts 2 cpu 5.3
search output equals the object (without its first line), byte for byte
PASS
```
