# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-18 (UTC) (Python 3 standard library; macOS arm64 laptop; `/usr/bin/time -p` gave real 0.78 s, user 0.72 s, sys 0.04 s):

```
== exact check of the code against the table cell
file sha256 ead77b301474eb032d0e3c60c9dfa96150ac5804eac87427e3acaf517264d8e3
n = 26, d = 8, w = 12, words read: 3140
pairs checked: 4928230 (all of them)
distance distribution: 8:582227 10:291683 12:2101916 14:883108 16:848019 18:196105 20:23822 24:1350
minimum distance: 8
table lower bound 3108, upper bound 6741, size 3140: margin over the lower bound 32
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of how-we-built-it/rebuild.sh (how-we-built-it/logs/rebuild-run.log, run from a copy of this folder on 2026-12-18 (UTC); Linux x86-64, g++ 14.2.0, at nice 5; 2m16.99s user and 0m0.98s system CPU for the programs and the compiler, 138.0 CPU seconds, 94 seconds of wall time):

```
started 2026-12-18T17:20:05Z
start file sha256 3c5917fab2d11d6a73ec2586c9ad6ec70dae34c132c3b8e10f84ba73b82dedc6
scanned 9657700 codeM 3139 kept 59532 hist 0 7292 2166 3467 3233 6498 7317 12251 20447 9595029
candidate file sha256 56de44e1e6aa70089465c36c7346a5095678add8ea054dac2bd167f999e68a58
poolmisfhymt10 base 3139 pool 59532 vertices 62671 hist c0=0 c1=4153 c2=2166 c3=3467 c4=3233 c5=6498 c6=7317 c7=12251 c8=20447
GRAPH V 62671 E 49486297 avgdeg 1579.241 maxdeg 3848
adjbits 468.6 MiB
lane 9006 START sol 3139 base 3139
lane 9007 START sol 3139 base 3139
lane 9008 START sol 3139 base 3139
lane 9008 BEST iteration 5137 size 3140 gain +1
lane 9006 progress it 10000 cur 3139 best 3139 gain +0 log 0 hy 8.83 bp -6.85/0
lane 9008 progress it 10000 cur 3140 best 3140 gain +1 log 0 hy 9.18 bp -7.08/0
lane 9006 BEST iteration 11933 size 3140 gain +1
lane 9007 progress it 10000 cur 3139 best 3139 gain +0 log 0 hy 7.88 bp -6.68/0
lane 9008 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000 hy 9.11 bp -7.03/0
lane 9006 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000 hy 8.84 bp -6.85/0
lane 9007 RESULT base 3139 best 3139 gain +0 improved 0 iterations 16000 hy 7.82 bp -6.59/0
RESULT winner lane 2 seed 9008 best 3140 gain +1 wrote data/c8pop/r4-a.txt
0m0.000000s 0m0.000000s
2m16.990000s 0m0.980000s
finished 2026-12-18T17:21:39Z
lane 9008 output equals the object, byte for byte
PASS
```
