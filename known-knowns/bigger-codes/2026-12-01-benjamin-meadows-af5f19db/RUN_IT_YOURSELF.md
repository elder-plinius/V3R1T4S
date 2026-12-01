# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e
n = 26, d = 12, w = 11, words read: 42
pairs checked: 861 (all of them)
distance distribution: 12:657 14:25 16:159 18:1 20:19
minimum distance: 12
table lower bound 41, upper bound 66, size 42: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 0 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-12-11-42words.txt 26 12 11 42 41 66 af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e
python3 verify-it-yourself/planted_bugs.py object/A-26-12-11-42words.txt 26 12 11 42 41 66
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82, checks its sha256 (12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 14 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff
start words: 37
step 1: size 42, random seed 5007: RESULT FOUND pen 0 steps 4228265 restarts 3 cpu 4.7
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
