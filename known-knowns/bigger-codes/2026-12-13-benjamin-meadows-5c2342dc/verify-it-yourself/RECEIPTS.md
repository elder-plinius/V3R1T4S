# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-14 UTC (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 11.63 s, user 11.56 s, sys 0.05 s):

```
== exact check of the code against the table cell
file sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207
n = 26, d = 6, w = 11, words read: 12741
pairs checked: 81160170 (all of them)
distance distribution: 6:987426 8:4592201 10:14722437 12:24490660 14:22036202 16:11156471 18:2815084 20:345873 22:13816
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12741: margin over the lower bound 17
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-14; macOS arm64, Apple clang 21.0.0), lines printed every 100 rounds left out:

```
started 2026-12-14T00:56:56Z
start file sha256 5c0e18014fedfee5d2c773b6bca3d9e78abeedcd1c146ad14d69a95533470476, the 12734-word code
== stage 6: random seed 13, 11082 rounds
start M 12734 ball 5941 blocker hash
IMPROVE round 3736 M 12735
IMPROVE round 5611 M 12736
IMPROVE round 5689 M 12737
IMPROVE round 6263 M 12738
IMPROVE round 6601 M 12739
IMPROVE round 10933 M 12740
IMPROVE round 11082 M 12741
RESULT start 12734 best 12741 rounds 11082
after stage 6, 2026-12-14T04:42:17Z; times:
0m0.004s 0m0.008s
221m9.788s 0m11.448s
equals the object, byte for byte
PASS
```
