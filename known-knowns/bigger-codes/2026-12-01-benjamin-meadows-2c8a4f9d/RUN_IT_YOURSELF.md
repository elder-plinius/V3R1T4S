# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3
n = 26, d = 8, w = 11, words read: 2049
pairs checked: 2098176 (all of them)
distance distribution: 8:260517 10:179364 12:847744 14:449580 16:285878 18:70994 20:3837 22:262
minimum distance: 8
table lower bound 2044, upper bound 5208, size 2049: margin over the lower bound 5
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-8-11-2049words.txt 26 8 11 2049 2044 5208 2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3
python3 verify-it-yourself/planted_bugs.py object/A-26-8-11-2049words.txt 26 8 11 2049 2044 5208
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d8/a25.8.11.1722H, checks its sha256 (91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1018 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148
start words: 1722
step 1: size 2045, random seed 5019: RESULT FOUND pen 0 steps 32475879 restarts 4 cpu 907.4
step 2: size 2046, random seed 1001: RESULT FOUND pen 0 steps 406149 restarts 0 cpu 15.0
step 3: size 2047, random seed 1001: RESULT FOUND pen 0 steps 274964 restarts 0 cpu 12.5
step 4: size 2048, random seed 1001: RESULT FOUND pen 0 steps 577855 restarts 0 cpu 21.2
step 5: size 2049, random seed 1001: RESULT FOUND pen 0 steps 488607 restarts 0 cpu 18.8
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
