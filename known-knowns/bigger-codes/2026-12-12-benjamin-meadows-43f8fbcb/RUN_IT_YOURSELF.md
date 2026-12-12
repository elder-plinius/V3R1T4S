# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161
n = 26, d = 6, w = 11, words read: 12728
pairs checked: 80994628 (all of them)
distance distribution: 6:986289 8:4583293 10:14695843 12:24441146 14:21989411 16:11131896 18:2807875 20:345144 22:13731
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12728: margin over the lower bound 4
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12728words.txt 26 6 11 12728 12724 42017 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12728words.txt 26 6 11 12728 12724 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3; one core. It replays stage 3 of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-12717words.txt (our own 12717-word code, the output of stage 2), compiles how-we-built-it/rr.cpp, runs `./rr 26 6 11 in-12717.txt rr2-out.txt --seed 4 --rounds 18662 --iters 20000 --no-fill` on a copy of it and compares rr2-out.txt with the object byte for byte (the object is that output file, header line included). Stages 1 and 2 are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; macOS arm64, Apple clang 21.0.0; 339m25.91s user and 0m13.90s system CPU, 20379.8 CPU seconds or about 5.7 hours, compiling included; the progress lines printed every 100 rounds are left out here, they are in the log):

```
started 2026-12-12T14:19:59Z
start M 12717 ball 5941 blocker hash
IMPROVE round 836 M 12718
IMPROVE round 1547 M 12719
IMPROVE round 3541 M 12720
IMPROVE round 3615 M 12721
IMPROVE round 4651 M 12722
IMPROVE round 5909 M 12723
IMPROVE round 6783 M 12724
IMPROVE round 7670 M 12725
IMPROVE round 9751 M 12726
IMPROVE round 16891 M 12727
IMPROVE round 18662 M 12728
RESULT start 12717 best 12728 rounds 18662
0m0.004s 0m0.008s
339m25.906s 0m13.897s
finished 2026-12-12T19:59:41Z
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the programs and the exact commands of all three stages; how-we-built-it/logs/ holds the logs of the original runs and the output of the replay above.
