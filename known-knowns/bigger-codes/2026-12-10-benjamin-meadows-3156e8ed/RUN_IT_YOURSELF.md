# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7
n = 26, d = 6, w = 11, words read: 12726
pairs checked: 80969175 (all of them)
distance distribution: 6:986443 8:4583096 10:14693808 12:24434478 14:21980798 16:11126108 18:2805886 20:344860 22:13698
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12726: margin over the lower bound 2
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
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12726words.txt 26 6 11 12726 12724 42017 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12726words.txt 26 6 11 12726 12724 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3; one core. It replays stage 3 of how-we-built-it/COMMANDS.md only: it checks the sha256 of how-we-built-it/start-12717words.txt (our own 12717-word code, the output of stage 2), compiles how-we-built-it/rr.cpp, runs `./rr 26 6 11 in-12717.txt rr2-out.txt --seed 4 --rounds 9751 --iters 20000 --no-fill` on a copy of it and compares rr2-out.txt with the object byte for byte (the object is that output file, header line included). Stages 1 and 2 (the download of the hosted 12504-word code, four tabu runs and a ruin-and-recreate run with random seed 2) are not replayed by rebuild.sh; their commands and original logs are in how-we-built-it/COMMANDS.md and how-we-built-it/logs/. To replay the whole chain from the download instead, run `sh how-we-built-it/logs/full-chain-replay.sh` (curl, a C++17 compiler and Python 3; one core). Its one run so far (how-we-built-it/logs/full-chain-replay.log) ended in PASS after about 39.2 hours of wall time on a shared machine; its CPU time was not recorded, and the log's "CPU seconds" lines read 0.0 for the reason given in how-we-built-it/COMMANDS.md.

Output of one replay of the same commands (how-we-built-it/logs/rebuild-run.log, made by how-we-built-it/logs/replay-script.sh as how-we-built-it/COMMANDS.md explains; Linux x86-64, g++ 14.2.0; 828m39.01s user and 2m31.83s system CPU, 49870.8 CPU seconds or about 13.9 hours, compiling included; the progress lines printed every 100 rounds are left out here, they are in the log):

```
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
RESULT start 12717 best 12726 rounds 9751
0m0.000000s 0m0.000000s
828m39.010000s 2m31.830000s
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the programs and the exact commands of all three stages; how-we-built-it/logs/ holds the logs of the original runs, the output of the replay above and the output of the full-chain replay.
