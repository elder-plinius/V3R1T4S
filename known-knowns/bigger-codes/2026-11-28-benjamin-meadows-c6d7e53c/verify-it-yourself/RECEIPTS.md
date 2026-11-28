# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-11-28 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 c6d7e53c2bff689bc6ff644557b786d1c0d059da0c19cd435924f3a71e5457cf
n = 26, d = 6, w = 11, words read: 12335
pairs checked: 76069945 (all of them)
distance distribution: 6:941937 8:4347942 10:13892453 12:22989905 14:20586139 16:10378002 18:2602182 20:318855 22:12530
minimum distance: 6
table lower bound 12225, upper bound 42017, size 12335: margin over the lower bound 110
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 7) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of `sh how-we-built-it/rebuild.sh` on 2026-11-28 (Linux x86-64, g++ 13.3):

```
seed sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37
start words: 8733
step 1: size 12226, random seed 5003: RESULT FOUND pen 0 steps 1561233 restarts 0 cpu 276.1
step 2: size 12227, random seed 1002: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.7
step 3: size 12228, random seed 1001: RESULT FOUND pen 0 steps 752 restarts 0 cpu 4.7
step 4: size 12229, random seed 1005: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.5
step 5: size 12230, random seed 1002: RESULT FOUND pen 0 steps 1806 restarts 0 cpu 4.9
... (103 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 109: size 12334, random seed 1006: RESULT FOUND pen 0 steps 30944 restarts 0 cpu 9.8
step 110: size 12335, random seed 1001: RESULT FOUND pen 0 steps 398 restarts 0 cpu 4.5
search output equals the object (without its first line), byte for byte
PASS
```
