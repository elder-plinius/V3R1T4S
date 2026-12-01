# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa
n = 23, d = 6, w = 11, words read: 3647
pairs checked: 6648481 (all of them)
distance distribution: 6:247607 8:769099 10:1841444 12:2128139 14:1195797 16:414441 18:49387 20:1803 22:764
minimum distance: 6
table lower bound 3646, upper bound 7953, size 3647: margin over the lower bound 1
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
python3 verify-it-yourself/check_cw.py object/A-23-6-11-3647words.txt 23 6 11 3647 3646 7953 f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa
python3 verify-it-yourself/planted_bugs.py object/A-23-6-11-3647words.txt 23 6 11 3647 3646 7953
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3646H, checks its sha256 (f73cb219d70328d91ae195e48f196332a65c6edc18b27fc902f996d678a822ea), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 323 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 f73cb219d70328d91ae195e48f196332a65c6edc18b27fc902f996d678a822ea
start words: 3646
step 1: size 3647, random seed 5025: RESULT FOUND pen 0 steps 5022163 restarts 5 cpu 230.4
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
