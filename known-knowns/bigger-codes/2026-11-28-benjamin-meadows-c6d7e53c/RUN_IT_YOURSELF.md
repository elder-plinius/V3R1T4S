# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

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

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12335words.txt 26 6 11 12335 12225 42017 c6d7e53c2bff689bc6ff644557b786d1c0d059da0c19cd435924f3a71e5457cf
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12335words.txt 26 6 11 12335 12225 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H, checks its sha256 (4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1286 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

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

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
