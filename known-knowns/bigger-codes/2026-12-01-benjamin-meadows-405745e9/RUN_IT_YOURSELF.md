# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c
n = 21, d = 6, w = 7, words read: 571
pairs checked: 162735 (all of them)
distance distribution: 6:27734 8:36766 10:69192 12:23654 14:5389
minimum distance: 6
table lower bound 570, upper bound 828, size 571: margin over the lower bound 1
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 14 to 11) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-21-6-7-571words.txt 21 6 7 571 570 828 405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c
python3 verify-it-yourself/planted_bugs.py object/A-21-6-7-571words.txt 21 6 7 571 570 828
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d6/a22.6.7.759, checks its sha256 (eaaf418526f3cf15c71347e1fd51c28efefb5f04ccf18531b4ebc4384effcf1a), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 900 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 eaaf418526f3cf15c71347e1fd51c28efefb5f04ccf18531b4ebc4384effcf1a
start words: 570
step 1: size 571, random seed 5031: RESULT FOUND pen 0 steps 91398468 restarts 91 cpu 640.9
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
