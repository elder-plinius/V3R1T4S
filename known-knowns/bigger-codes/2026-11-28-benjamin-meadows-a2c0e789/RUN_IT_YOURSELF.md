# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 a2c0e7892bc8ecfc6339f531c63fd01bb753f4273849f62e3c409e76a7bb134d
n = 27, d = 8, w = 12, words read: 3393
pairs checked: 5754528 (all of them)
distance distribution: 8:649397 10:297536 12:2434306 14:970222 16:1118441 18:233242 20:49326 22:770 24:1288
minimum distance: 8
table lower bound 3387, upper bound 10460, size 3393: margin over the lower bound 6
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 9 to 10) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-27-8-12-3393words.txt 27 8 12 3393 3387 10460 a2c0e7892bc8ecfc6339f531c63fd01bb753f4273849f62e3c409e76a7bb134d
python3 verify-it-yourself/planted_bugs.py object/A-27-8-12-3393words.txt 27 8 12 3393 3387 10460
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H, checks its sha256 (8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 1544 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe
start words: 3387
step 1: size 3388, random seed 5001: RESULT FOUND pen 0 steps 16231030 restarts 16 cpu 768.9
step 2: size 3389, random seed 1011: RESULT FOUND pen 0 steps 1229560 restarts 1 cpu 63.0
step 3: size 3390, random seed 5001: RESULT FOUND pen 0 steps 21031063 restarts 21 cpu 978.7
step 4: size 3391, random seed 1004: RESULT FOUND pen 0 steps 2202685 restarts 0 cpu 104.4
step 5: size 3392, random seed 5001: RESULT FOUND pen 0 steps 18185807 restarts 18 cpu 854.3
step 6: size 3393, random seed 1017: RESULT FOUND pen 0 steps 2240188 restarts 2 cpu 111.5
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
