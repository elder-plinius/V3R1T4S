# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 aac23c53181aafce4fb14915f2fa47988cc16dd82f598d8f40c00c7d40b5919d
n = 29, d = 10, w = 10, words read: 272
pairs checked: 36856 (all of them)
distance distribution: 10:8443 12:11141 14:7307 16:8109 18:1787 20:69
minimum distance: 10
table lower bound 266, upper bound 1090, size 272: margin over the lower bound 6
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 4) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 4, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-29-10-10-272words.txt 29 10 10 272 266 1090 aac23c53181aafce4fb14915f2fa47988cc16dd82f598d8f40c00c7d40b5919d
python3 verify-it-yourself/planted_bugs.py object/A-29-10-10-272words.txt 29 10 10 272 266 1090
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H, checks its sha256 (b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 2763 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992
start words: 252
step 1: size 267, random seed 5007: RESULT FOUND pen 0 steps 61977484 restarts 33 cpu 605.3
step 2: size 268, random seed 5021: RESULT FOUND pen 0 steps 165227159 restarts 164 cpu 1780.6
step 3: size 269, random seed 1007: RESULT FOUND pen 0 steps 9418153 restarts 8 cpu 115.7
step 4: size 270, random seed 5011: RESULT FOUND pen 0 steps 54538126 restarts 54 cpu 436.9
step 5: size 271, random seed 5015: RESULT FOUND pen 0 steps 86033719 restarts 85 cpu 866.2
step 6: size 272, random seed 5013: RESULT FOUND pen 0 steps 33953859 restarts 33 cpu 321.5
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
