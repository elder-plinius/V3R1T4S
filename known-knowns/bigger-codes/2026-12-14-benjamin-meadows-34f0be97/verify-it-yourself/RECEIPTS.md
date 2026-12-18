# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-15 (UTC) (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 1.02 s, user 0.98 s, sys 0.03 s):

```
== exact check of the code against the table cell
file sha256 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422
n = 27, d = 8, w = 12, words read: 3425
pairs checked: 5863600 (all of them)
distance distribution: 8:616188 10:344578 12:2362808 14:1090408 16:1130237 18:263128 20:53913 22:1054 24:1286
minimum distance: 8
table lower bound 3399, upper bound 10460, size 3425: margin over the lower bound 26
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-15 (UTC); Linux x86-64, g++ 13.3.0, at nice 5; 1m9.44s user and 0m1.83s system CPU for the programs and the compiler, 71.3 CPU seconds, 42 seconds of wall time):

```
started 2026-12-15T01:21:25Z
start file sha256 6fd6d1f399f49b37eec16485c28ff623623f17ab976c009fdd9abd568708fadf
scanned 17383860 codeM 3424 kept 64973 hist 0 4555 5804 17358 40680 17315463
candidate file sha256 7d89e76c8c538fa46f0eb9f6189b205710061bf1751de242e6703da17c37eda4
poolmisfhymt10 base 3424 pool 64973 vertices 68397 hist c0=0 c1=1131 c2=5804 c3=17358 c4=40680
GRAPH V 68397 E 25378201 avgdeg 742.085 maxdeg 2830
adjbits 557.8 MiB
lane 12801 START sol 3424 base 3424
lane 12802 START sol 3424 base 3424
lane 12800 START sol 3424 base 3424
lane 12800 progress it 25000 cur 3424 best 3424 gain +0 log 0 hy 6.73 bp -1.98/0
lane 12801 progress it 25000 cur 3424 best 3424 gain +0 log 0 hy 6.32 bp -2.26/0
lane 12802 progress it 25000 cur 3424 best 3424 gain +0 log 0 hy 6.75 bp -1.99/0
lane 12800 progress it 50000 cur 3424 best 3424 gain +0 log 0 hy 6.71 bp -1.98/0
lane 12801 progress it 50000 cur 3424 best 3424 gain +0 log 0 hy 6.31 bp -2.26/0
lane 12802 progress it 50000 cur 3424 best 3424 gain +0 log 0 hy 6.71 bp -1.98/0
lane 12800 progress it 75000 cur 3424 best 3424 gain +0 log 0 hy 6.71 bp -1.98/0
lane 12801 progress it 75000 cur 3423 best 3424 gain +0 log 29 hy 6.31 bp -2.28/0
lane 12800 progress it 100000 cur 3424 best 3424 gain +0 log 0 hy 6.70 bp -1.97/0
lane 12801 progress it 100000 cur 3424 best 3424 gain +0 log 0 hy 6.33 bp -2.28/0
lane 12801 BEST iteration 101618 size 3425 gain +1
0m0.000000s 0m0.000000s
1m9.440000s 0m1.830000s
finished 2026-12-15T01:22:07Z
lane 12801 output equals the object, byte for byte
PASS
```
