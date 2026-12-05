# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-03 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 47d9f67ca76dfe2551869533a17907e0d26864c9efb425b41e10b26af59871b6
n = 27, d = 12, w = 11, words read: 58
pairs checked: 1653 (all of them)
distance distribution: 12:1177 16:436 20:40
minimum distance: 12
table lower bound 54, upper bound 90, size 58: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-05 (Linux x86-64, g++ 14.2):

```
seed sha256 e5b123755aac7dc760b69ad1d262b38cc832fac36f03862aeca038360ec24d92
start file built from the derived start code in the order of start-positions.txt
start words: 41
step 1: size 55, random seed 5003: RESULT FOUND pen 0 steps 11821157 restarts 10 cpu 42.1
step 2: size 56, random seed 1001: RESULT FOUND pen 0 steps 10268 restarts 0 cpu 2.1
step 3: size 57, random seed 1001: RESULT FOUND pen 0 steps 62016 restarts 0 cpu 2.4
step 4: size 58, random seed 1007: RESULT FOUND pen 0 steps 9544024 restarts 8 cpu 34.5
search output equals the object (without its first line), byte for byte
PASS
```
