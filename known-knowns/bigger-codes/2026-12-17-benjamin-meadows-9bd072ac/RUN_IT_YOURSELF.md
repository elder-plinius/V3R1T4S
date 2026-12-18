# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb
n = 28, d = 8, w = 11, words read: 3888
pairs checked: 7556328 (all of them)
distance distribution: 8:426681 10:814808 12:2054221 14:2372765 16:1317389 18:489023 20:78199 22:3242
minimum distance: 8
table lower bound 3842, upper bound 11896, size 3888: margin over the lower bound 46
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 2 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

The margin of 46 is against the table's lower bound 3842 (label Fra), the value run_checks.sh passes to the checker. The largest public code for this cell that we know of before this one, VerifyHash's 3879-word code (the start code of the rebuild), is exceeded by 9 words; the largest claim on this cell in this repository before this one, pull request #1369, has 3838 words.

The two steps can also be run one at a time:

```sh
python3 verify-it-yourself/check_cw.py object/A-28-8-11-3888words.txt 28 8 11 3888 3842 11896 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb
python3 verify-it-yourself/planted_bugs.py object/A-28-8-11-3888words.txt 28 8 11 3888 3842 11896
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional). The same checker accepts the two inputs of the rebuild: `python3 verify-it-yourself/check_cw.py how-we-built-it/start-3879words.txt 28 8 11 3879 3842 11896 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a` and `python3 verify-it-yourself/check_cw.py how-we-built-it/stage1-3887words.txt 28 8 11 3887 3842 11896 c787ac5f83190ceba1266b1473803aeb30d28acd1637bcc71ea2e3ebd706c1f8`.

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3; one core. It checks the sha256 of how-we-built-it/start-3879words.txt (VerifyHash's 3879-word code), compiles how-we-built-it/rr.cpp, runs stage 1, `./rr 28 8 11 in-3879.txt rr1-out.txt --seed 1 --rounds 18086 --iters 20000 --no-fill`, on a copy of it, checks that rr1-out.txt is byte for byte how-we-built-it/stage1-3887words.txt (sha256 c787ac5f83190ceba1266b1473803aeb30d28acd1637bcc71ea2e3ebd706c1f8), runs stage 2, `./rr 28 8 11 rr1-out.txt rr2-out.txt --seed 5 --rounds 180 --iters 20000 --no-fill`, and compares rr2-out.txt with the object byte for byte (the object is that output file, header line included).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; Linux x86-64, g++ 13.3.0, nice 5; 1609m6.540000s user and 24m49.850000s system CPU, 98036.4 CPU seconds or about 27.2 hours, compiling included; the progress lines printed every 100 rounds are left out here, they are in the log):

```
started 2026-12-17T07:36:55Z
start file sha256 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a, the 3879-word code
== stage 1: random seed 1, 18086 rounds
start M 3879 ball 119868 blocker hash
IMPROVE round 3202 M 3880
IMPROVE round 3940 M 3881
IMPROVE round 11624 M 3882
IMPROVE round 13381 M 3883
IMPROVE round 16069 M 3884
IMPROVE round 17749 M 3885
IMPROVE round 18056 M 3886
IMPROVE round 18086 M 3887
RESULT start 3879 best 3887 rounds 18086
after stage 1, 2026-12-18T10:33:53Z
stage 1 output sha256 c787ac5f83190ceba1266b1473803aeb30d28acd1637bcc71ea2e3ebd706c1f8, equals how-we-built-it/stage1-3887words.txt byte for byte
== stage 2: random seed 5, 180 rounds
start M 3887 ball 119868 blocker hash
IMPROVE round 180 M 3888
RESULT start 3887 best 3888 rounds 180
after stage 2, 2026-12-18T10:50:56Z; times:
0m0.000000s 0m0.000000s
1609m6.540000s 24m49.850000s
equals the object, byte for byte
PASS
```

Stage 2 alone, from the included 3887-word code (180 rounds; one core):

```sh
mkdir s2 && cd s2
cp ../how-we-built-it/stage1-3887words.txt in.txt
c++ -O2 -std=c++17 -o rr ../how-we-built-it/rr.cpp
./rr 28 8 11 in.txt out.txt --seed 5 --rounds 180 --iters 20000 --no-fill
cmp out.txt ../object/A-28-8-11-3888words.txt && echo PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the program and the exact commands of both stages; how-we-built-it/logs/ holds the logs of the original runs and the output of the rebuild above.
