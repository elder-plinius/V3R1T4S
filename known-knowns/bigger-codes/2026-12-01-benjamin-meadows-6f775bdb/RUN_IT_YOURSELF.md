# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca
n = 31, d = 10, w = 9, words read: 234
pairs checked: 27261 (all of them)
distance distribution: 10:7244 12:7515 14:7666 16:4251 18:585
minimum distance: 10
table lower bound 232, upper bound 822, size 234: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 9) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-31-10-9-234words.txt 31 10 9 234 232 822 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca
python3 verify-it-yourself/planted_bugs.py object/A-31-10-9-234words.txt 31 10 9 234 232 822
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a30.10.9.203H, checks its sha256 (2aab3367bafb356d044ef8332e0e9d9e56e8c904f9c4eaade6d763f86a526990), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 68 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 2aab3367bafb356d044ef8332e0e9d9e56e8c904f9c4eaade6d763f86a526990
start words: 203
step 1: size 233, random seed 5003: RESULT FOUND pen 0 steps 7724486 restarts 5 cpu 14.1
step 2: size 234, random seed 1001: RESULT FOUND pen 0 steps 2711237 restarts 2 cpu 5.3
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
