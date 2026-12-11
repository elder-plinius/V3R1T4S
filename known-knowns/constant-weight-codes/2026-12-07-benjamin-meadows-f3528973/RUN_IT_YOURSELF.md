# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7
n = 28, d = 8, w = 11, words read: 3838
pairs checked: 7363203 (all of them)
distance distribution: 8:412283 10:810268 12:1962612 14:2359385 16:1252274 18:488482 20:75248 22:2651
minimum distance: 8
table lower bound 3832, upper bound 11896, size 3838: margin over the lower bound 6
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 5) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 5, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-8-11-3838words.txt 28 8 11 3838 3832 11896 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7
python3 verify-it-yourself/planted_bugs.py object/A-28-8-11-3838words.txt 28 8 11 3838 3832 11896
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, a C++17 compiler and Python 3; one core. It downloads https://aeb.win.tue.nl/codes/cwc/d8/i28.11 and checks its sha256, expands it with how-we-built-it/orbit_rows.py and checks the sha256 of the 2688 rows, compiles how-we-built-it/maxcheck.cpp, runs `./maxcheck 28 8 11 start.txt out.txt --seed 1` and compares out.txt with the object byte for byte (the object is that output file, header line included). Output of one replay (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 14.2, Python 3.13; 14.6 CPU seconds in all, downloading and compiling included):

```
start file sha256 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9
start words: 2688, sha256 a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540
tree subsets nodes 7448729 status 0
MODE tree complete 1
FREE 33348
RESULT start 2688 final 3838 added 1150
CPU seconds of all steps (user+system): 14.6
output file equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the programs and the exact commands; how-we-built-it/logs/ holds the logs of the original runs and the output of a replay.
