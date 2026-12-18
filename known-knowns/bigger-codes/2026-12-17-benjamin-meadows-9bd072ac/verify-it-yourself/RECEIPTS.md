# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-17 (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 1.19 s, user 1.16 s, sys 0.02 s):

```
== exact check of the code against the table cell
file sha256 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb
n = 28, d = 8, w = 11, words read: 3888
pairs checked: 7556328 (all of them)
distance distribution: 8:426681 10:814808 12:2054221 14:2372765 16:1317389 18:489023 20:78199 22:3242
minimum distance: 8
table lower bound 3842, upper bound 11896, size 3888: margin over the lower bound 46
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 2 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh: how-we-built-it/logs/rebuild-run.log (Linux x86-64, g++ 13.3.0, nice 5), summarized in RUN_IT_YOURSELF.md.
