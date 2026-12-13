# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-12 (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 11.80 s, user 11.66 s, sys 0.11 s):

```
== exact check of the code against the table cell
file sha256 cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0
n = 26, d = 6, w = 11, words read: 12729
pairs checked: 81007356 (all of them)
distance distribution: 6:986724 8:4584830 10:14699963 12:24446291 14:21991114 16:11131946 18:2807553 20:345265 22:13670
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12729: margin over the lower bound 5
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-12 and 2026-12-13; macOS arm64, Apple clang 21.0.0), lines printed every 100 rounds left out:

```
started 2026-12-12T21:46:37Z
== stage 3: random seed 4, 18662 rounds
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
after stage 3, 2026-12-13T03:20:44Z; times:
0m0.006s 0m0.014s
333m51.454s 0m13.909s
stage-3 output sha256 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161, the 12728-word code
== stage 4: random seed 7, 18105 rounds
start M 12728 ball 5941 blocker hash
IMPROVE round 18105 M 12729
RESULT start 12728 best 12729 rounds 18105
after stage 4, 2026-12-13T08:18:16Z; times:
0m0.006s 0m0.015s
631m11.244s 0m24.771s
equals the object, byte for byte
PASS
```
