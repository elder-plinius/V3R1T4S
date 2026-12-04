# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-03 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0
n = 28, d = 8, w = 10, words read: 2175
pairs checked: 2364225 (all of them)
distance distribution: 8:237927 10:221729 12:803285 14:619844 16:360963 18:111051 20:9426
minimum distance: 8
table lower bound 2167, upper bound 7016, size 2175: margin over the lower bound 8
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-04 (Linux x86-64, g++ 14.2):

```
seed sha256 f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30
start words: 2167
step 1: size 2168, random seed 5301: RESULT FOUND pen 0 steps 19436051 restarts 19 cpu 1559.4
step 2: size 2169, random seed 1006: RESULT FOUND pen 0 steps 0 restarts 0 cpu 7.9
step 3: size 2170, random seed 5044: RESULT FOUND pen 0 steps 14659269 restarts 0 cpu 1021.5
step 4: size 2171, random seed 1011: RESULT FOUND pen 0 steps 1976166 restarts 1 cpu 112.7
step 5: size 2172, random seed 1007: RESULT FOUND pen 0 steps 4825 restarts 0 cpu 8.1
step 6: size 2173, random seed 5023: RESULT FOUND pen 0 steps 5195809 restarts 5 cpu 279.9
step 7: size 2174, random seed 5009: RESULT FOUND pen 0 steps 4563986 restarts 4 cpu 253.3
step 8: size 2175, random seed 1015: RESULT FOUND pen 0 steps 2021686 restarts 2 cpu 113.9
search output equals the object (without its first line), byte for byte
PASS
```
