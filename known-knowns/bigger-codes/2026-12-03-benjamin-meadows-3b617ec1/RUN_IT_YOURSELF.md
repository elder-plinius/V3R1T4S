# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0
n = 28, d = 8, w = 10, words read: 2175
pairs checked: 2364225 (all of them)
distance distribution: 8:237927 10:221729 12:803285 14:619844 16:360963 18:111051 20:9426
minimum distance: 8
table lower bound 2167, upper bound 7016, size 2175: margin over the lower bound 8
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-8-10-2175words.txt 28 8 10 2175 2167 7016 3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0
python3 verify-it-yourself/planted_bugs.py object/A-28-8-10-2175words.txt 28 8 10 2175 2167 7016
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H, checks its sha256 (f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 2226 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30
start words: 2167
step 1: size 2168, random seed 5301: RESULT FOUND pen 0 steps 19436051 restarts 19 cpu 1559.4
step 2: size 2169, random seed 1006: RESULT FOUND pen 0 steps 0 restarts 0 cpu 7.9
step 3: size 2170, random seed 5044: RESULT FOUND pen 0 steps 14659269 restarts 0 cpu 1021.5
step 4: size 2171, random seed 1011: RESULT FOUND pen 0 steps 1976166 restarts 1 cpu 112.7
step 5: size 2172, random seed 1007: RESULT FOUND pen 0 steps 4825 restarts 0 cpu 8.1
step 6: size 2173, random seed 5023: RESULT FOUND pen 0 steps 5195809 restarts 5 cpu 279.9
step 7: size 2174, random seed 5009: RESULT FOUND pen 0 steps 4563986 restarts 4 cpu 253.3
step 8: size 2175, random seed 1015: RESULT FOUND pen 0 steps 2021686 restarts 2 cpu 113.9
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
