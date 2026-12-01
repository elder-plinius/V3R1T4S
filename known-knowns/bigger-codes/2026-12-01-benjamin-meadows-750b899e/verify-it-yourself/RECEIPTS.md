# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-01 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 750b899ef2132a708d94adc220dc16cbeebb6fa9733f60a23a198548dee7954d
n = 26, d = 6, w = 11, words read: 12504
pairs checked: 78168756 (all of them)
distance distribution: 6:962058 8:4449577 10:14241798 12:23608911 14:21181771 16:10694136 18:2687859 20:329732 22:12914
minimum distance: 6
table lower bound 12335, upper bound 42017, size 12504: margin over the lower bound 169
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 11) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-12-01 (Linux x86-64, g++ 13.3):

```
seed sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37
start words: 8733
step 1: size 12226, random seed 5003: RESULT FOUND pen 0 steps 1561233 restarts 0 cpu 280.9
step 2: size 12227, random seed 1002: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.3
step 3: size 12228, random seed 1001: RESULT FOUND pen 0 steps 752 restarts 0 cpu 4.4
step 4: size 12229, random seed 1005: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.3
step 5: size 12230, random seed 1002: RESULT FOUND pen 0 steps 1806 restarts 0 cpu 4.6
... (272 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 278: size 12503, random seed 1019: RESULT FOUND pen 0 steps 1666 restarts 0 cpu 4.5
step 279: size 12504, random seed 5013: RESULT FOUND pen 0 steps 3000933 restarts 3 cpu 521.8
search output equals the object (without its first line), byte for byte
PASS
```
