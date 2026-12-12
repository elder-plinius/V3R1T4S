# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-12 (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 11.87 s, user 11.79 s, sys 0.05 s):

```
== exact check of the code against the table cell
file sha256 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161
n = 26, d = 6, w = 11, words read: 12728
pairs checked: 80994628 (all of them)
distance distribution: 6:986289 8:4583293 10:14695843 12:24441146 14:21989411 16:11131896 18:2807875 20:345144 22:13731
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12728: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-12; macOS arm64, Apple clang 21.0.0), lines printed every 100 rounds left out:

```
started 2026-12-12T14:19:59Z
start M 12717 ball 5941 blocker hash
IMPROVE round 836 M 12718
IMPROVE round 1547 M 12719
IMPROVE round 3541 M 12720
IMPROVE round 3615 M 12721
IMPROVE round 4651 M 12722
IMPROVE round 5909 M 12723
IMPROVE round 6783 M 12724
IMPROVE round 7670 M 12725
IMPROVE round 9751 M 12726
IMPROVE round 16891 M 12727
IMPROVE round 18662 M 12728
RESULT start 12717 best 12728 rounds 18662
0m0.004s 0m0.008s
339m25.906s 0m13.897s
finished 2026-12-12T19:59:41Z
equals the object, byte for byte
PASS
```
