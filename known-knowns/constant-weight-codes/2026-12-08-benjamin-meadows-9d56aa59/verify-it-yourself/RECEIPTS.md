# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-08 (Python 3 standard library):

```
== exact check of the code against the cell (bar 89, see README.md; upper bound 93)
file sha256 9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1
n = 75, d = 14, w = 8, words read: 90
pairs checked: 4005 (all of them)
distance distribution: 14:3136 16:869
minimum distance: 14
bar to beat 89, table upper bound 93, size 90: margin over the bar 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 2 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-08 (Linux x86-64, gcc 14.2, Python 3.13):

```
compiler: cc (Debian 14.2.0-19) 14.2.0; Python 3.13.5; Linux x86_64
start code sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a (89 words)
ppsearch n=75 w=8 mode=tabu seed=51 start=start.txt
start size 89, target 90
iter 272231: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
final: least cost (clashing position pairs) at size 90 was 0
CPU seconds of all steps (user+system): 9.5
search output equals the object (without its first line), byte for byte
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-08 (macOS arm64, Apple clang 21.0, Python 3.15):

```
compiler: Apple clang version 21.0.0 (clang-2100.3.34.2); Python 3.15.2; Darwin arm64
start code sha256 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a (89 words)
ppsearch n=75 w=8 mode=tabu seed=51 start=start.txt
start size 89, target 90
iter 272231: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
final: least cost (clashing position pairs) at size 90 was 0
CPU seconds of all steps (user+system): 1.7
search output equals the object (without its first line), byte for byte
PASS
```
