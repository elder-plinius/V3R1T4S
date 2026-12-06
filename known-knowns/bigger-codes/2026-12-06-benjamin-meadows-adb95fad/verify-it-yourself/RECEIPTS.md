# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-06 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 adb95fad2437ee653c9543063d421589f9c63c6ae6cfd40dcccad688d7108183
n = 29, d = 12, w = 12, words read: 129
pairs checked: 8256 (all of them)
distance distribution: 12:4373 14:78 16:3260 18:18 20:527
minimum distance: 12
table lower bound 124, upper bound 298, size 129: margin over the lower bound 5
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 9 to 6) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-06 (Linux x86-64, g++ 14.2):

```
seed sha256 d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66
start words: 124
step 1: size 125, random seed 1004: RESULT FOUND pen 0 steps 11123620 restarts 0 cpu 51.7
step 2: size 126, random seed 1005: RESULT FOUND pen 0 steps 8522 restarts 0 cpu 1.3
step 3: size 127, random seed 1007: RESULT FOUND pen 0 steps 1191861 restarts 1 cpu 7.4
step 4: size 128, random seed 1009: RESULT FOUND pen 0 steps 5253515 restarts 5 cpu 28.2
step 5: size 129, random seed 1015: RESULT FOUND pen 0 steps 1899175 restarts 1 cpu 11.5
search output equals the object (without its first line), byte for byte
PASS
```
