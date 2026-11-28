# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 361549aae402910f2436949c8df2bbd647b677cffe25382c673efa40aef5dfb6
n = 29, d = 4, w = 5, words read: 4539
pairs checked: 10298991 (all of them)
distance distribution: 4:260813 6:1738353 8:4619842 10:3679983
minimum distance: 4
table lower bound 4491, upper bound 4750, size 4539: margin over the lower bound 48
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 25 to 9) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-29-4-5-4539words.txt 29 4 5 4539 4491 4750 361549aae402910f2436949c8df2bbd647b677cffe25382c673efa40aef5dfb6
python3 verify-it-yourself/planted_bugs.py object/A-29-4-5-4539words.txt 29 4 5 4539 4491 4750
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H, checks its sha256 (dd5d12e69e0b56364f8aef3be821c02c05960dd0425f526eace971f89bd39735), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 27 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 dd5d12e69e0b56364f8aef3be821c02c05960dd0425f526eace971f89bd39735
start words: 3822
step 1: size 4492, random seed 1003: RESULT FOUND pen 0 steps 2042 restarts 0 cpu 0.6
step 2: size 4493, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 0.6
step 3: size 4494, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 0.6
step 4: size 4495, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 0.6
step 5: size 4496, random seed 1001: RESULT FOUND pen 0 steps 0 restarts 0 cpu 0.6
... (41 step lines omitted; the full output is how-we-built-it/logs/rebuild-run.log)
step 47: size 4538, random seed 1001: RESULT FOUND pen 0 steps 31318 restarts 0 cpu 2.4
step 48: size 4539, random seed 1001: RESULT FOUND pen 0 steps 177792 restarts 0 cpu 10.9
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
