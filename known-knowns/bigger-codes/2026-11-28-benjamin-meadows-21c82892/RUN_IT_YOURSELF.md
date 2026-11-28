# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854
n = 24, d = 4, w = 5, words read: 1926
pairs checked: 1853775 (all of them)
distance distribution: 4:82761 6:415257 8:849126 10:506631
minimum distance: 4
table lower bound 1923, upper bound 2011, size 1926: margin over the lower bound 3
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 11 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-24-4-5-1926words.txt 24 4 5 1926 1923 2011 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854
python3 verify-it-yourself/planted_bugs.py object/A-24-4-5-1926words.txt 24 4 5 1926 1923 2011
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1923H, checks its sha256 (2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1736 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462
start words: 1923
step 1: size 1924, random seed 5004: RESULT FOUND pen 0 steps 61389265 restarts 0 cpu 1424.8
step 2: size 1925, random seed 5009: RESULT FOUND pen 0 steps 56800153 restarts 2150 cpu 1328.6
step 3: size 1926, random seed 1001: RESULT FOUND pen 0 steps 471760 restarts 9 cpu 11.3
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
