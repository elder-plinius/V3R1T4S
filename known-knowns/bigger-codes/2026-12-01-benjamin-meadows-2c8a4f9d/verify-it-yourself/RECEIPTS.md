# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3
n = 26, d = 8, w = 11, words read: 2049
pairs checked: 2098176 (all of them)
distance distribution: 8:260517 10:179364 12:847744 14:449580 16:285878 18:70994 20:3837 22:262
minimum distance: 8
table lower bound 2044, upper bound 5208, size 2049: margin over the lower bound 5
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148
start words: 1722
step 1: size 2045, random seed 5019: RESULT FOUND pen 0 steps 32475879 restarts 4 cpu 907.4
step 2: size 2046, random seed 1001: RESULT FOUND pen 0 steps 406149 restarts 0 cpu 15.0
step 3: size 2047, random seed 1001: RESULT FOUND pen 0 steps 274964 restarts 0 cpu 12.5
step 4: size 2048, random seed 1001: RESULT FOUND pen 0 steps 577855 restarts 0 cpu 21.2
step 5: size 2049, random seed 1001: RESULT FOUND pen 0 steps 488607 restarts 0 cpu 18.8
search output equals the object (without its first line), byte for byte
PASS
```
