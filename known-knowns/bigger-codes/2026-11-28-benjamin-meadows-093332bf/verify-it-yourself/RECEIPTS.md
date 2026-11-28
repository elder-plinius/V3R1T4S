# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f
n = 30, d = 10, w = 13, words read: 945
pairs checked: 446040 (all of them)
distance distribution: 10:47649 12:89287 14:108026 16:106372 18:77579 20:14616 22:1758 24:387 26:366
minimum distance: 10
table lower bound 941, upper bound 6724, size 945: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 9 to 8) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 965b15ffbcaebe93e7c857577112d7c8f166cbc4aa50606f8fa907346185f0c5
start words: 941
step 1: size 942, random seed 1009: RESULT FOUND pen 0 steps 2259816 restarts 2 cpu 36.8
step 2: size 943, random seed 1007: RESULT FOUND pen 0 steps 81103 restarts 0 cpu 3.6
step 3: size 944, random seed 1008: RESULT FOUND pen 0 steps 3958 restarts 0 cpu 2.5
step 4: size 945, random seed 1014: RESULT FOUND pen 0 steps 132761 restarts 0 cpu 4.4
search output equals the object (without its first line), byte for byte
PASS
```
