# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 9cdd0ee33957f43a3a0de83a0ba7dfc12f80900e283d3154575e4a9caa0c2be9
n = 24, d = 10, w = 10, words read: 76
pairs checked: 2850 (all of them)
distance distribution: 10:1419 12:699 14:398 16:301 18:32 20:1
minimum distance: 10
table lower bound 72, upper bound 170, size 76: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 8) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-24-10-10-76words.txt 24 10 10 76 72 170 9cdd0ee33957f43a3a0de83a0ba7dfc12f80900e283d3154575e4a9caa0c2be9
python3 verify-it-yourself/planted_bugs.py object/A-24-10-10-76words.txt 24 10 10 76 72 170
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a23.10.10.56H, checks its sha256 (6f4670cc8dd6acc636ca05335d709f71aa67b3ee7ff563ccaa7dadc285ec7f99), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 82 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 6f4670cc8dd6acc636ca05335d709f71aa67b3ee7ff563ccaa7dadc285ec7f99
start words: 56
step 1: size 73, random seed 5003: RESULT FOUND pen 0 steps 2774178 restarts 2 cpu 2.9
step 2: size 74, random seed 1001: RESULT FOUND pen 0 steps 1145775 restarts 1 cpu 1.1
step 3: size 75, random seed 1013: RESULT FOUND pen 0 steps 2222288 restarts 2 cpu 2.2
step 4: size 76, random seed 1005: RESULT FOUND pen 0 steps 16096748 restarts 15 cpu 16.5
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
