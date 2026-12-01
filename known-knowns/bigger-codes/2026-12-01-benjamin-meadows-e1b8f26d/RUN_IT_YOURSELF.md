# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 e1b8f26d923bae44c0bf9bc01e32358d08549185a8928520fa950a0fd732cad4
n = 22, d = 10, w = 11, words read: 48
pairs checked: 1128 (all of them)
distance distribution: 10:736 12:154 14:202 16:13 18:20 20:3
minimum distance: 10
table lower bound 46, upper bound 79, size 48: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-22-10-11-48words.txt 22 10 11 48 46 79 e1b8f26d923bae44c0bf9bc01e32358d08549185a8928520fa950a0fd732cad4
python3 verify-it-yourself/planted_bugs.py object/A-22-10-11-48words.txt 22 10 11 48 46 79
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a23.10.11.66H, checks its sha256 (5ed642b52723c707be288351b660ed899d1ebb6a0917b74e087d066589dfadc7), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 219 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 5ed642b52723c707be288351b660ed899d1ebb6a0917b74e087d066589dfadc7
start words: 40
step 1: size 47, random seed 5003: RESULT FOUND pen 0 steps 72099114 restarts 52 cpu 124.6
step 2: size 48, random seed 1001: RESULT FOUND pen 0 steps 143911 restarts 0 cpu 0.3
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
