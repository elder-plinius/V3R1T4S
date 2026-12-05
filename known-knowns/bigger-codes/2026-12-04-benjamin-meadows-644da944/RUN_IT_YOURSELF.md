# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
n = 25, d = 4, w = 6, words read: 7891
pairs checked: 31129995 (all of them)
distance distribution: 4:502468 6:3347696 8:10259366 10:12237670 12:4782795
minimum distance: 4
table lower bound 7800, upper bound 8379, size 7891: margin over the lower bound 91
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 18 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-25-4-6-7891words.txt 25 4 6 7891 7800 8379 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
python3 verify-it-yourself/planted_bugs.py object/A-25-4-6-7891words.txt 25 4 6 7891 7800 8379
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, upper bound used (here the Johnson bound), expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, Python 3 and GCC with libstdc++ (`CXX` may name another g++). It downloads the start code https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H, checks its sha256 (b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e), decodes it (how-we-built-it/parse_hfile.py), compiles how-we-built-it/walk_d4_guided_replay.cpp, replays 1696699 iterations from the recorded seed and start second (one core; 231 s in the original), checks the last logged improvement and compares the output file with the object byte for byte. Output of one replay:

```
fetched https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 matches)
start words: 7800
improvements logged: 84
last improvement: NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847
output equals the object file byte for byte (sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the original commands and how the replay differs from them; how-we-built-it/logs/ holds the original logs and the output of a replay.
