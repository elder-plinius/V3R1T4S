# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee
n = 26, d = 6, w = 11, words read: 13920
pairs checked: 96876240 (all of them)
distance distribution: 6:1200005 8:5393973 10:17439590 12:29304580 14:26145659 16:13601715 18:3352736 20:421631 22:16351
minimum distance: 6
table lower bound 13887, upper bound 42017, size 13920: margin over the lower bound 33
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 4 to 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 1, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-26-6-11-13920words.txt 26 6 11 13920 13887 42017 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-13920words.txt 26 6 11 13920 13887 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

or, with a local copy of the hosted start code, `sh how-we-built-it/rebuild.sh /path/to/a26.6.11.13887H`. Needs a C++17 compiler, Python 3 and (without the argument) curl and network access; one core. It downloads https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H, the table's 13887-word code of Warren Smith (not included in this package), checks its sha256, writes it as 0/1 rows with how-we-built-it/hex_to_rows.py and checks the sha256 of that file, compiles how-we-built-it/rr.cpp, runs it twice in a row (random seeds 106 and 201 for 991 and 227 rounds, the second run reading the first run's output), checks the sha256 of each stage's output file, and compares the last output file with the object byte for byte (the object is that output file, header line included). If the hosted file has been changed or removed since, its sha256 check fails and the script stops; the sha256 to expect is in how-we-built-it/COMMANDS.md.

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64 (g++ 14.2.0, Python 3.13.5); 66m41.640000s user and 0m12.600000s system CPU, 4014.2 CPU seconds, compiling included; the progress lines printed every 100 rounds are left out here, they are in the log):

```
started 2026-12-22T23:59:56Z
hosted file sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422
a26.6.11.13887H: 13887 words of length 26
start file sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, the 13887-word code as 0/1 rows
== stage 1: random seed 106, 991 rounds
start M 13887 ball 5941 blocker hash
IMPROVE round 3 M 13889
IMPROVE round 12 M 13891
IMPROVE round 19 M 13892
IMPROVE round 26 M 13893
IMPROVE round 57 M 13894
IMPROVE round 73 M 13895
IMPROVE round 93 M 13899
IMPROVE round 155 M 13900
IMPROVE round 194 M 13902
IMPROVE round 202 M 13903
IMPROVE round 217 M 13904
IMPROVE round 225 M 13905
IMPROVE round 269 M 13908
IMPROVE round 282 M 13909
IMPROVE round 305 M 13910
IMPROVE round 310 M 13911
IMPROVE round 406 M 13912
IMPROVE round 867 M 13914
IMPROVE round 876 M 13915
IMPROVE round 890 M 13916
IMPROVE round 991 M 13918
RESULT start 13887 best 13918 rounds 991
after stage 1, 2026-12-23T00:53:20Z; times:
0m0.000000s 0m0.000000s
53m12.100000s 0m10.080000s
stage 1 output sha256 d8d9e48dfcb49a5c2e4d9b1db89eb08d574a90108189e8584cab6e797dcee452, the 13918-word code
== stage 2: random seed 201, 227 rounds
start M 13918 ball 5941 blocker hash
IMPROVE round 200 M 13919
IMPROVE round 227 M 13920
RESULT start 13918 best 13920 rounds 227
after stage 2, 2026-12-23T01:06:52Z; times:
0m0.000000s 0m0.000000s
66m41.640000s 0m12.600000s
stage 2 output sha256 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee, the 13920-word code
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the program and the exact commands of the two stages; how-we-built-it/logs/ holds the logs of the original runs and the output of the rebuild above.
