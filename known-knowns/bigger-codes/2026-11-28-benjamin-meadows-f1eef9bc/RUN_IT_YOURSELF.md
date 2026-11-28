# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9
n = 28, d = 4, w = 6, words read: 15985
pairs checked: 127752120 (all of them)
distance distribution: 4:1286613 6:10295006 8:37324171 10:53535541 12:25310789
minimum distance: 4
table lower bound 15288, upper bound 16380, size 15985: margin over the lower bound 697
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 4 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-4-6-15985words.txt 28 4 6 15985 15288 16380 f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9
python3 verify-it-yourself/planted_bugs.py object/A-28-4-6-15985words.txt 28 4 6 15985 15288 16380
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d4/a27.4.6.12580H, checks its sha256 (d42ee18771951e3b17174a4f6253abb9cb569b073d613d6172e93eb7099f2a4a), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 4833 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 d42ee18771951e3b17174a4f6253abb9cb569b073d613d6172e93eb7099f2a4a
start words: 12580
step 1: size 15289, random seed 1003: RESULT FOUND pen 0 steps 2165 restarts 0 cpu 5.1
step 2: size 15290, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.5
step 3: size 15291, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.6
step 4: size 15292, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.6
step 5: size 15293, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 4.6
... (690 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 696: size 15984, random seed 1006: RESULT FOUND pen 0 steps 70804 restarts 0 cpu 19.4
step 697: size 15985, random seed 1009: RESULT FOUND pen 0 steps 6141 restarts 0 cpu 5.6
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
