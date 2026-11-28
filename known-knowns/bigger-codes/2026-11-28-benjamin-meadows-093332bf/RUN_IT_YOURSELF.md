# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f
n = 30, d = 10, w = 13, words read: 945
pairs checked: 446040 (all of them)
distance distribution: 10:47649 12:89287 14:108026 16:106372 18:77579 20:14616 22:1758 24:387 26:366
minimum distance: 10
table lower bound 941, upper bound 6724, size 945: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 9 to 8) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-30-10-13-945words.txt 30 10 13 945 941 6724 093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f
python3 verify-it-yourself/planted_bugs.py object/A-30-10-13-945words.txt 30 10 13 945 941 6724
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a30.10.13.941H, checks its sha256 (965b15ffbcaebe93e7c857577112d7c8f166cbc4aa50606f8fa907346185f0c5), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 65 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 965b15ffbcaebe93e7c857577112d7c8f166cbc4aa50606f8fa907346185f0c5
start words: 941
step 1: size 942, random seed 1009: RESULT FOUND pen 0 steps 2259816 restarts 2 cpu 36.8
step 2: size 943, random seed 1007: RESULT FOUND pen 0 steps 81103 restarts 0 cpu 3.6
step 3: size 944, random seed 1008: RESULT FOUND pen 0 steps 3958 restarts 0 cpu 2.5
step 4: size 945, random seed 1014: RESULT FOUND pen 0 steps 132761 restarts 0 cpu 4.4
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
