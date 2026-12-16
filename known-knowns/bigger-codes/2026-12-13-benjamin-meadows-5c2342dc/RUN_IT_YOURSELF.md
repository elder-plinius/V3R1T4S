# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207
n = 26, d = 6, w = 11, words read: 12741
pairs checked: 81160170 (all of them)
distance distribution: 6:987426 8:4592201 10:14722437 12:24490660 14:22036202 16:11156471 18:2815084 20:345873 22:13816
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12741: margin over the lower bound 17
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
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12741words.txt 26 6 11 12741 12724 42017 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12741words.txt 26 6 11 12741 12724 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3; one core. It replays stage 6 of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-12734words.txt (our own 12734-word code, the output of stage 5), compiles how-we-built-it/rr.cpp, runs `./rr 26 6 11 in-12734.txt rr6-out.txt --seed 13 --rounds 11082 --iters 20000 --no-fill` on a copy of it, and compares rr6-out.txt with the object byte for byte (the object is that output file, header line included). Stage 5, which made start-12734words.txt from the 12729-word object of pull request #1448, was replayed separately and reproduced that file byte for byte (how-we-built-it/logs/stage5-replay-run.log; how to repeat it: how-we-built-it/COMMANDS.md, section "The replay of stage 5"). Stages 1 to 4 are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; macOS arm64, Apple clang 21.0.0; 221m9.788s user and 0m11.448s system CPU, 13281.2 CPU seconds or about 3.7 hours, compiling included; the progress lines printed every 100 rounds are left out here, they are in the log):

```
started 2026-12-14T00:56:56Z
start file sha256 5c0e18014fedfee5d2c773b6bca3d9e78abeedcd1c146ad14d69a95533470476, the 12734-word code
== stage 6: random seed 13, 11082 rounds
start M 12734 ball 5941 blocker hash
IMPROVE round 3736 M 12735
IMPROVE round 5611 M 12736
IMPROVE round 5689 M 12737
IMPROVE round 6263 M 12738
IMPROVE round 6601 M 12739
IMPROVE round 10933 M 12740
IMPROVE round 11082 M 12741
RESULT start 12734 best 12741 rounds 11082
after stage 6, 2026-12-14T04:42:17Z; times:
0m0.004s 0m0.008s
221m9.788s 0m11.448s
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the programs and the exact commands of all six stages; how-we-built-it/logs/ holds the logs of the original runs, the output of the replay above and the output of the replay of stage 5.
