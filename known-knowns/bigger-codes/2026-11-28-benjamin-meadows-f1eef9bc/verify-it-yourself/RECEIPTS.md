# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9
n = 28, d = 4, w = 6, words read: 15985
pairs checked: 127752120 (all of them)
distance distribution: 4:1286613 6:10295006 8:37324171 10:53535541 12:25310789
minimum distance: 4
table lower bound 15288, upper bound 16380, size 15985: margin over the lower bound 697
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 4 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 d42ee18771951e3b17174a4f6253abb9cb569b073d613d6172e93eb7099f2a4a
start words: 12580
step 1: size 15289, random seed 1003: RESULT FOUND pen 0 steps 2165 restarts 0 cpu 5.1
step 2: size 15290, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.5
step 3: size 15291, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.6
step 4: size 15292, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.6
step 5: size 15293, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.6
... (690 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 696: size 15984, random seed 1006: RESULT FOUND pen 0 steps 70804 restarts 0 cpu 19.4
step 697: size 15985, random seed 1009: RESULT FOUND pen 0 steps 6141 restarts 0 cpu 5.6
search output equals the object (without its first line), byte for byte
PASS
```
