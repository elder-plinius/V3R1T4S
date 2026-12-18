# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-15 (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 4.66 s, user 4.61 s, sys 0.03 s):

```
== exact check of the code against the table cell
file sha256 28ba1226dbeabe688aef7e60aa2afb060c4fb9d2c7effb0d18c7052f059f2b2b
n = 25, d = 4, w = 6, words read: 7956
pairs checked: 31644990 (all of them)
distance distribution: 4:510010 6:3402407 8:10430823 10:12441788 12:4859962
minimum distance: 4
table lower bound 7954, upper bound 8379, size 7956: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 6) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 4, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh: how-we-built-it/logs/rebuild-run.log (Linux x86-64, g++ 13.3.0, nice 5), summarized in RUN_IT_YOURSELF.md.
