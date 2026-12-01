# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc
n = 22, d = 10, w = 9, words read: 36
pairs checked: 630 (all of them)
distance distribution: 10:464 12:76 14:73 16:3 18:14
minimum distance: 10
table lower bound 35, upper bound 51, size 36: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-22-10-9-36words.txt 22 10 9 36 35 51 1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc
python3 verify-it-yourself/planted_bugs.py object/A-22-10-9-36words.txt 22 10 9 36 35 51
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a21.10.9.27, checks its sha256 (9244457ee5655ad86bb9a3c281cd9f170017a312bf24a63e44b819310dd69381), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 63 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 9244457ee5655ad86bb9a3c281cd9f170017a312bf24a63e44b819310dd69381
start words: 27
step 1: size 36, random seed 5003: RESULT FOUND pen 0 steps 27165117 restarts 25 cpu 23.4
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
