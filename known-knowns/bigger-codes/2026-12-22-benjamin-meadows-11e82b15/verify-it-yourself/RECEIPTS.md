# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-22 (UTC) (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 1.27 s, user 1.23 s, sys 0.02 s):

```
== exact check of the code against the table cell
file sha256 11e82b15214b7f87c88e19f0cca50c69d7c527e2dbde656c3bdb747530f42352
n = 27, d = 8, w = 13, words read: 4128
pairs checked: 8518128 (all of them)
distance distribution: 8:815215 10:471716 12:3274712 14:1678016 16:1752820 18:409934 20:113474 22:291 24:1950
minimum distance: 8
table lower bound 4094, upper bound 11897, size 4128: margin over the lower bound 34
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-22 (UTC); Linux x86-64, g++ 14.2.0, Python 3.13, at nice 10; 1m4.26s user and 0m0.93s system CPU for the programs, the compiler and the script's small sha256 and cmp steps, 65.2 CPU seconds, 63 seconds of wall time):

```
started 2026-12-22T13:41:40Z
start file sha256 7230f5b969a61d378b351a6d5585acadd7ee5795f6749f182e4198a1bf5c7532
scanned 20058300 codeM 4126 kept 82651 hist 0 5811 7141 22787 51038 19971523
scan file sha256 2eea7b756dd7d8b50b68bfad72763b5f13c0fc37b0b3701b785caae9ab4d27b7
HUBRANK rows 82651 hubs 82651 cycles 500000 gadgets 8826 bestpot 2 trunc 0 cyctrunc 1
ranking file sha256 23002394d8ba09837339c4ae048a76dddb83d23d82c03a6864d4d5e2fb6fb8cc, equals how-we-built-it/rank-4126words.txt, byte for byte
FILTERRANK2 basecap 2 topk 6000 rankmaxc 4 tailk 4000 rowsin 82651 kept 16499 eligiblehigh 3673 highchosen 7673 rank2247pos None
candidate file sha256 08c69acf85739651a811cc38d812b9a829e9d534925867cfe716cfbbf5d5e652, equals how-we-built-it/candidates-4126words.low, byte for byte
hubids 0 cumweight 0.0
poolmisfhymt14 base 4126 pool 16499 vertices 20625 hist c0=0 c1=1685 c2=7141 c3=2193 c4=5480
GRAPH V 20625 E 3065380 avgdeg 297.249 maxdeg 900
adjbits 50.8 MiB
lane 740045 START sol 4126 base 4126
lane 740044 START sol 4126 base 4126
lane 740043 START sol 4126 base 4126
lane 740043 BEST iteration 2846 size 4127 gain +1
lane 740043 BEST iteration 4101 size 4128 gain +2
lane 740043 progress it 5000 cur 4128 best 4128 gain +2 log 0 hy 3.38 bp -0.69/0
lane 740044 progress it 5000 cur 4126 best 4126 gain +0 log 0 hy 4.44 bp -1.38/0
lane 740043 RESULT base 4126 best 4128 gain +2 improved 1 iterations 8000 hy 3.40 bp -0.71/0
lane 740045 progress it 5000 cur 4125 best 4126 gain +0 log 11 hy 6.69 bp -2.66/0
lane 740044 RESULT base 4126 best 4126 gain +0 improved 0 iterations 8000 hy 4.42 bp -1.42/0
lane 740045 BEST iteration 7009 size 4127 gain +1
lane 740045 RESULT base 4126 best 4127 gain +1 improved 1 iterations 8000 hy 6.70 bp -2.72/0
RESULT winner lane 0 seed 740043 best 4128 gain +2 wrote data/rh2713b/run/hy-r14.txt
0m0.000000s 0m0.000000s
1m4.260000s 0m0.930000s
finished 2026-12-22T13:42:43Z
search output data/rh2713b/run/hy-r14.txt sha256 0f19f170ebd0d6065399e27a1811fbaeb3599b018ffc36c1914857579d206dd5
installed file cells/cw-27-8-13.txt equals the object, byte for byte
PASS
```
