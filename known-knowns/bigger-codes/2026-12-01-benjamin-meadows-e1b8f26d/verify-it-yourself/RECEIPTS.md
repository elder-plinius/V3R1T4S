# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 e1b8f26d923bae44c0bf9bc01e32358d08549185a8928520fa950a0fd732cad4
n = 22, d = 10, w = 11, words read: 48
pairs checked: 1128 (all of them)
distance distribution: 10:736 12:154 14:202 16:13 18:20 20:3
minimum distance: 10
table lower bound 46, upper bound 79, size 48: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 5ed642b52723c707be288351b660ed899d1ebb6a0917b74e087d066589dfadc7
start words: 40
step 1: size 47, random seed 5003: RESULT FOUND pen 0 steps 72099114 restarts 52 cpu 124.6
step 2: size 48, random seed 1001: RESULT FOUND pen 0 steps 143911 restarts 0 cpu 0.3
search output equals the object (without its first line), byte for byte
PASS
```
