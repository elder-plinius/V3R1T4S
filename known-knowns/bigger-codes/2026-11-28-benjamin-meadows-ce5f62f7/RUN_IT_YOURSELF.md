# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091
n = 29, d = 12, w = 13, words read: 154
pairs checked: 11781 (all of them)
distance distribution: 12:5523 14:85 16:5210 18:53 20:903 22:5 24:2
minimum distance: 12
table lower bound 153, upper bound 441, size 154: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-29-12-13-154words.txt 29 12 13 154 153 441 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091
python3 verify-it-yourself/planted_bugs.py object/A-29-12-13-154words.txt 29 12 13 154 153 441
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d12/a29.12.13.153, checks its sha256 (696781ad27eb2dbc4d9c93aae10cffa2ebebec0478a209f784f16b0bd5092937), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1578 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 696781ad27eb2dbc4d9c93aae10cffa2ebebec0478a209f784f16b0bd5092937
start words: 153
step 1: size 154, random seed 3002: RESULT FOUND pen 0 steps 401082356 restarts 0 cpu 1413.7
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
