# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0
n = 27, d = 10, w = 13, words read: 427
pairs checked: 90951 (all of them)
distance distribution: 10:15998 12:31854 14:10315 16:23914 18:8835 20:35
minimum distance: 10
table lower bound 425, upper bound 1406, size 427: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 2 to 7) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-27-10-13-427words.txt 27 10 13 427 425 1406 6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0
python3 verify-it-yourself/planted_bugs.py object/A-27-10-13-427words.txt 27 10 13 427 425 1406
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H, checks its sha256 (7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 278 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7
start words: 412
step 1: size 426, random seed 5007: RESULT FOUND pen 0 steps 36702386 restarts 18 cpu 255.9
step 2: size 427, random seed 1001: RESULT FOUND pen 0 steps 10975 restarts 0 cpu 1.4
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
