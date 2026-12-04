# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 657160c246348eb5b37b3c07fbac8636cfa5cd04c359dfdfbd5577233835a726
n = 30, d = 10, w = 10, words read: 377
pairs checked: 70876 (all of them)
distance distribution: 10:14656 12:20258 14:13406 16:18131 18:4267 20:158
minimum distance: 10
table lower bound 373, upper bound 1569, size 377: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 12) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-30-10-10-377words.txt 30 10 10 377 373 1569 657160c246348eb5b37b3c07fbac8636cfa5cd04c359dfdfbd5577233835a726
python3 verify-it-yourself/planted_bugs.py object/A-30-10-10-377words.txt 30 10 10 377 373 1569
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H, checks its sha256 (b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1726 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992
start words: 373
step 1: size 374, random seed 5032: RESULT FOUND pen 0 steps 203700517 restarts 0 cpu 2566.6
step 2: size 375, random seed 5014: RESULT FOUND pen 0 steps 81275489 restarts 0 cpu 774.9
step 3: size 376, random seed 1001: RESULT FOUND pen 0 steps 3614000 restarts 3 cpu 61.9
step 4: size 377, random seed 1009: RESULT FOUND pen 0 steps 9987921 restarts 9 cpu 191.1
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
