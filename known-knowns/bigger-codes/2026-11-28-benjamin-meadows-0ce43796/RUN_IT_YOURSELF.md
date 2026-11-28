# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 0ce43796a1f9b8f4d26fdbd9f9d5e59446efd4c958ee2de19a30030a59c69b46
n = 28, d = 10, w = 14, words read: 828
pairs checked: 342378 (all of them)
distance distribution: 10:46038 12:107338 14:35358 16:107085 18:46021 20:152 24:10 28:376
minimum distance: 10
table lower bound 817, upper bound 2628, size 828: margin over the lower bound 11
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 7 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-10-14-828words.txt 28 10 14 828 817 2628 0ce43796a1f9b8f4d26fdbd9f9d5e59446efd4c958ee2de19a30030a59c69b46
python3 verify-it-yourself/planted_bugs.py object/A-28-10-14-828words.txt 28 10 14 828 817 2628
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3. It downloads the start code https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H, checks its sha256 (7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7), converts it to 0/1 rows (how-we-built-it/seed_to_rows.py), compiles how-we-built-it/cwbst.cpp, replays the recorded run(s) in how-we-built-it/chain.tsv (one core; 907 CPU seconds in the original), checks each step's iteration count and compares the output with the object byte for byte. Output of one replay:

```
seed sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7
start words: 817
step 1: size 818, random seed 1009: RESULT FOUND pen 0 steps 2529676 restarts 2 cpu 36.2
step 2: size 819, random seed 1001: RESULT FOUND pen 0 steps 122731 restarts 0 cpu 3.8
step 3: size 820, random seed 1011: RESULT FOUND pen 0 steps 1750006 restarts 1 cpu 25.2
step 4: size 821, random seed 1005: RESULT FOUND pen 0 steps 295278 restarts 0 cpu 6.2
step 5: size 822, random seed 1019: RESULT FOUND pen 0 steps 848278 restarts 0 cpu 13.4
step 6: size 823, random seed 1005: RESULT FOUND pen 0 steps 178688 restarts 0 cpu 4.6
step 7: size 824, random seed 5001: RESULT FOUND pen 0 steps 9691055 restarts 9 cpu 130.1
step 8: size 825, random seed 1007: RESULT FOUND pen 0 steps 1533872 restarts 1 cpu 22.8
step 9: size 826, random seed 1001: RESULT FOUND pen 0 steps 169077 restarts 0 cpu 4.4
step 10: size 827, random seed 1011: RESULT FOUND pen 0 steps 544742 restarts 0 cpu 9.6
step 11: size 828, random seed 5005: RESULT FOUND pen 0 steps 25968645 restarts 25 cpu 356.8
search output equals the object (without its first line), byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the program and the exact commands; how-we-built-it/logs/ holds the record of the original run(s) and the output of a replay.
