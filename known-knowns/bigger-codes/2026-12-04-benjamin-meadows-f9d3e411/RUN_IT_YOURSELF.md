# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
n = 22, d = 4, w = 7, words read: 8348
pairs checked: 34840378 (all of them)
distance distribution: 4:513974 6:3166851 8:9837367 10:12834306 12:7171698 14:1316182
minimum distance: 4
table lower bound 8338, upper bound 10032, size 8348: margin over the lower bound 10
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 3 to 0) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 0, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-22-4-7-8348words.txt 22 4 7 8348 8338 10032 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024
python3 verify-it-yourself/planted_bugs.py object/A-22-4-7-8348words.txt 22 4 7 8348 8338 10032
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, upper bound used (here the Johnson bound), expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs curl, Python 3 and GCC with libstdc++ (`CXX` may name another g++). It downloads the four partition files and checks their sha256, builds the 8338-word start code (how-we-built-it/construct_product.py) and checks it against the recorded sha256, compiles how-we-built-it/ils_d4_replay.cpp and how-we-built-it/fixedsize_d4b_replay.cpp, replays stage 2 (5773 iterations) and checks its output against the recorded 8347-word file, replays stage 3 (9402 iterations) and compares its output with the object byte for byte. Output of one replay:

```
fetched https://aeb.win.tue.nl/codes/partitions/part10.3/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part10.5/a.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.4/by.pk (sha256 matches)
fetched https://aeb.win.tue.nl/codes/partitions/part12.6/e.pk (sha256 matches)
stage 1 output sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0
stage 2 last improvement: newbest 8347 thread 0 iter 5773
stage 2 output sha256 bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0
stage 3: SUCCESS tid 0 iter 9402 size 8348
output equals the object file byte for byte (sha256 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024)
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the programs, the original commands and how the replay differs from them; how-we-built-it/logs/ holds the original logs and the output of a replay.
