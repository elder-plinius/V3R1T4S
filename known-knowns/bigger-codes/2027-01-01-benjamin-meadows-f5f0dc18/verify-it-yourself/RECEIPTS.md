# Receipts

Real output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2027-01-01 (macOS, Python 3.15.3; `time -p`: real 6.19 s, user 6.10 s, sys 0.04 s):

```
== exact check of the code against the table cell
file sha256 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747
n = 25, d = 6, w = 11, words read: 8905
pairs checked: 39645060 (all of them)
distance distribution: 6:679730 8:2790143 10:8261604 12:12415460 14:9941195 16:4471552 18:976132 20:107567 22:1677
minimum distance: 6
table lower bound 8867, upper bound 24630, size 8905: margin over the lower bound 38
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 7 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```
