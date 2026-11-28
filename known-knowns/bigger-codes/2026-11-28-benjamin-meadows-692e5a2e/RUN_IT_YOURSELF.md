# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003
n = 31, d = 10, w = 14, words read: 1771
pairs checked: 1567335 (all of them)
distance distribution: 10:132433 12:264204 14:331975 16:455341 18:258381 20:104812 22:16355 24:3104 26:379 28:351
minimum distance: 10
table lower bound 1539, upper bound 13519, size 1771: margin over the lower bound 232
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 14) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-31-10-14-1771words.txt 31 10 14 1771 1539 13519 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003
python3 verify-it-yourself/planted_bugs.py object/A-31-10-14-1771words.txt 31 10 14 1771 1539 13519
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H, checks its sha256 (b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1683 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3
start words: 1467
step 1: size 1540, random seed 5003: RESULT FOUND pen 0 steps 270 restarts 0 cpu 3.6
step 2: size 1541, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.7
step 3: size 1542, random seed 1002: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.7
step 4: size 1543, random seed 1003: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.8
step 5: size 1544, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 3.7
... (225 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 231: size 1770, random seed 5005: RESULT FOUND pen 0 steps 5593274 restarts 5 cpu 164.4
step 232: size 1771, random seed 1001: RESULT FOUND pen 0 steps 2000346 restarts 2 cpu 60.4
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
