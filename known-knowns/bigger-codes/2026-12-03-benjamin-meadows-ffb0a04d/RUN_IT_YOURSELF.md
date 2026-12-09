# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
n = 27, d = 8, w = 12, words read: 3400
pairs checked: 5778300 (all of them)
distance distribution: 8:641639 10:307487 12:2418491 14:996521 16:1121597 18:240092 20:50313 22:872 24:1288
minimum distance: 8
table lower bound 3393, upper bound 10460, size 3400: margin over the lower bound 7
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 9 to 10) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 7 in this output is against the table's lower bound 3393 as read on 2026-12-03, the value run_checks.sh passes to the checker. Against the table as read on 2026-12-08 (lower bound 3396, label Sta: Drake Stapleton) the margin is 4, and as read on 2026-12-09 (lower bound 3399, label Fra: Thibaud Francony) it is 1.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3400words.txt 27 8 12 3400 3393 10460 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3400words.txt 27 8 12 3400 3393 10460
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H, checks its sha256 (8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 3776 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe
start words: 3387
step 1: size 3388, random seed 5001: RESULT FOUND pen 0 steps 16231030 restarts 16 cpu 1521.5
step 2: size 3389, random seed 1011: RESULT FOUND pen 0 steps 1229560 restarts 1 cpu 100.9
step 3: size 3390, random seed 5001: RESULT FOUND pen 0 steps 21031063 restarts 21 cpu 2024.0
step 4: size 3391, random seed 1004: RESULT FOUND pen 0 steps 2202685 restarts 0 cpu 240.9
step 5: size 3392, random seed 5001: RESULT FOUND pen 0 steps 18185807 restarts 18 cpu 1914.9
step 6: size 3393, random seed 1017: RESULT FOUND pen 0 steps 2240188 restarts 2 cpu 178.7
step 7: size 3394, random seed 5035: RESULT FOUND pen 0 steps 21564836 restarts 21 cpu 1938.9
step 8: size 3395, random seed 5003: RESULT FOUND pen 0 steps 13697 restarts 0 cpu 9.2
step 9: size 3396, random seed 5019: RESULT FOUND pen 0 steps 7010489 restarts 7 cpu 541.6
step 10: size 3397, random seed 5001: RESULT FOUND pen 0 steps 4075161 restarts 4 cpu 317.0
step 11: size 3398, random seed 1005: RESULT FOUND pen 0 steps 2004901 restarts 2 cpu 160.7
step 12: size 3399, random seed 5039: RESULT FOUND pen 0 steps 26104279 restarts 26 cpu 1977.8
step 13: size 3400, random seed 5037: RESULT FOUND pen 0 steps 29022137 restarts 29 cpu 2217.6
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
