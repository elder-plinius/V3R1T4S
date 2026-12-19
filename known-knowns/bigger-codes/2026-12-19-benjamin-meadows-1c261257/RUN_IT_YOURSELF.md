# Run it yourself

From this folder, in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
== exact check of the code against the table cell
file sha256 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6
n = 26, d = 6, w = 11, words read: 12750
pairs checked: 81274875 (all of them)
distance distribution: 6:988744 8:4597773 10:14742335 12:24523645 14:22068550 16:11173632 18:2820059 20:346329 22:13808
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12750: margin over the lower bound 26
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
python3 verify-it-yourself/check_cw.py object/A-26-6-11-12750words.txt 26 6 11 12750 12724 42017 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6
python3 verify-it-yourself/planted_bugs.py object/A-26-6-11-12750words.txt 26 6 11 12750 12724 42017
```

check_cw.py arguments: code file, n, d, w, claimed size, table lower bound, table upper bound, expected sha256 (optional).

## Rebuild

```sh
sh how-we-built-it/rebuild.sh
```

Needs a C++17 compiler and Python 3; one core. It replays stages 7 to 10 of how-we-built-it/COMMANDS.md: it checks the sha256 of how-we-built-it/start-12741words.txt (the object of pull request #1460, our own 12741-word code), compiles how-we-built-it/rr.cpp, runs it four times in a row on a copy of that file (random seeds 15, 18, 21 and 26 for 7784, 11802, 7117 and 17200 rounds, each run reading the previous run's output), checks the sha256 of each stage's output file, and compares the last output file with the object byte for byte (the object is that output file, header line included). Stages 1 to 6, which made the 12741-word code, are not replayed by this package (how-we-built-it/COMMANDS.md, last section).

Output of one run of rebuild.sh (how-we-built-it/logs/rebuild-run.log; macOS arm64, Apple clang 21.0.0; 924m26.874s user and 0m50.384s system CPU, 55517.3 CPU seconds or about 15.4 hours, compiling included; the progress lines printed every 100 rounds are left out here, they are in the log):

```
started 2026-12-19T05:04:57Z
start file sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207, the 12741-word code
== stage 7: random seed 15, 7784 rounds
start M 12741 ball 5941 blocker hash
IMPROVE round 7784 M 12742
RESULT start 12741 best 12742 rounds 7784
after stage 7, 2026-12-19T08:15:55Z; times:
0m0.007s 0m0.014s
189m5.463s 0m16.339s
stage 7 output sha256 2e7d53e9029be17ff733ded692debbb470607aae77ec91218af14090a72d0b39, the 12742-word code
== stage 8: random seed 18, 11802 rounds
start M 12742 ball 5941 blocker hash
IMPROVE round 8235 M 12743
IMPROVE round 8920 M 12744
IMPROVE round 11802 M 12745
RESULT start 12742 best 12745 rounds 11802
after stage 8, 2026-12-19T12:32:25Z; times:
0m0.007s 0m0.016s
444m42.085s 0m30.591s
stage 8 output sha256 7c764c2bcfbb089207fb5b4b0cd1f71bfb41dd9bd314595bfe868de791b87820, the 12745-word code
== stage 9: random seed 21, 7117 rounds
start M 12745 ball 5941 blocker hash
IMPROVE round 7117 M 12746
RESULT start 12745 best 12746 rounds 7117
after stage 9, 2026-12-19T14:58:44Z; times:
0m0.008s 0m0.017s
590m41.527s 0m37.333s
stage 9 output sha256 aa9a67d7dd25e9e761580e96d44d1b38166ea8edb4479fedce85a98cf90dd569, the 12746-word code
== stage 10: random seed 26, 17200 rounds
start M 12746 ball 5941 blocker hash
IMPROVE round 13236 M 12747
IMPROVE round 13246 M 12748
IMPROVE round 16813 M 12749
IMPROVE round 17200 M 12750
RESULT start 12746 best 12750 rounds 17200
after stage 10, 2026-12-19T20:32:46Z; times:
0m0.008s 0m0.018s
924m26.874s 0m50.384s
stage 10 output sha256 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6, the 12750-word code
equals the object, byte for byte
PASS
```

## Where it came from

how-we-built-it/COMMANDS.md describes the start code, the program and the exact commands of the four stages; how-we-built-it/logs/ holds the logs of the original runs and the output of the rebuild above.
