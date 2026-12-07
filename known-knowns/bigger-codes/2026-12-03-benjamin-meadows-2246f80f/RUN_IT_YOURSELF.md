# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120
n = 26, d = 8, w = 9, words read: 891
pairs checked: 396495 (all of them)
distance distribution: 8:83252 10:38040 12:184861 14:58928 16:28859 18:2555
minimum distance: 8
table lower bound 890, upper bound 1901, size 891: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 12 to 9) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-8-9-891words.txt 26 8 9 891 890 1901 2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120
python3 verify-it-yourself/planted_bugs.py object/A-26-8-9-891words.txt 26 8 9 891 890 1901
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d8/a26.8.9.890H, checks its sha256 (869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 462 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b
start words: 890
step 1: size 891, random seed 5037: RESULT FOUND pen 0 steps 50033414 restarts 50 cpu 1287.4
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
