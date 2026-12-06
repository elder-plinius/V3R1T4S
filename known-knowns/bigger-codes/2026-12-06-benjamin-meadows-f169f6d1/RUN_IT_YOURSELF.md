# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677
n = 22, d = 4, w = 8, words read: 16545
pairs checked: 136860240 (all of them)
distance distribution: 4:1258083 6:8426685 8:30373787 10:47690069 12:36101085 14:11718790 16:1291741
minimum distance: 4
table lower bound 16527, upper bound 20674, size 16545: margin over the lower bound 18
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 5 to 8) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 8, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-22-4-8-16545words.txt 22 4 8 16545 16527 20674 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677
python3 verify-it-yourself/planted_bugs.py object/A-22-4-8-16545words.txt 22 4 8 16545 16527 20674
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, upper bound used (here the Johnson bound), expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, Python 3 and GCC with libstdc++ (`CXX` may name another g++). It downloads the five partition files and checks their sha256, builds the 16527-word start code (how-we-built-it/construct_product22_8.py), compiles the replay program, replays stage 2 (84294 iterations) and stage 3 (329047 iterations), checks each stage's output against its recorded sha256 and compares the last output with the object byte for byte. Output of one replay:

```
fetched https://aeb.win.tue.nl/codes/partitions/part10.4/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.4/d.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/ag.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/ap.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/j.pk (sha256 matches)
stage 1 output sha256 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff
stage 2: SUCCESS tid 0 iter 84294 size 16529
stage 2 output sha256 0e345e0f131cff294f2a030318a4a92cdd9cf6b0408e10410b8cef9ff0ab7aad
stage 3: SUCCESS tid 0 iter 329047 size 16545
output equals the object file byte for byte (sha256 f169f6d11aa0fb2dc392223b0839de3f9c4c2b154e28b7fbc5d136178ebec677)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the original commands and how the replay differs from them; how-we-built-it/logs/ holds the original logs and the output of a replay.
