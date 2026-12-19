# Commands

The object was built in four stages (numbered 7 to 10, continuing the six stages of pull request #1460) from the 12741-word object of pull request #1460, included unchanged as `start-12741words.txt`. `rebuild.sh` replays all four stages in a row. Stages 1 to 6, which made the 12741-word code, are given in the package of #1460 (last section).

## Start code

The object of pull request #1460 of this repository (merged 2026-12-16T13:06:03Z): https://raw.githubusercontent.com/elder-plinius/V3R1T4S/0b8cb9d4b51cde82fa46454c5dbb20adaff1e03e/known-knowns/bigger-codes/2026-12-13-benjamin-meadows-5c2342dc/object/A-26-6-11-12741words.txt (0b8cb9d4 is the merge commit of #1460), sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207, 12741 words, first line `# rr 26 6 11 <code> <out> --seed 13 --rounds 11082 --iters 20000 --no-fill | round 11082 M=12741`. `start-12741words.txt` is that file, byte for byte.

## Stages 7 to 10: ruin and recreate, 12741 to 12742 to 12745 to 12746 to 12750 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`; the same files, byte for byte, as in the package of #1460: sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b) is a ruin-and-recreate search. Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--no-fill] ...` (all options in the source). Words of weight 11 are at distance at least 6 exactly when they share at most 8 ones. Each round:

1. ruin: remove a region of the code, between 3% and 12% of its words (and at most 2x10^7 / 5941 words, 5941 being the number of weight-11 words closer than 6 to a given word). The region is, at random, either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern, or the code words sharing the most ones with a random code word.
2. recreate: every weight-11 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. An iterated local search for a maximum independent set starts from the removed words and runs 20000 iterations (`--iters 20000`): (1,2)-swaps (remove one solution word, insert two of its neighbours whose only solution neighbour it was), forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls 2 or more below it (when it falls 1 below, with probability 1/2), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. the region is replaced by the best set found when that set is not smaller.

`--no-fill` skips the program's optional first step (adding free words before round 1). The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options and the round. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 26 6 11 start-12741words.txt rr7-out.txt --seed 15 --rounds 7784 --iters 20000 --no-fill
./rr 26 6 11 rr7-out.txt rr8-out.txt --seed 18 --rounds 11802 --iters 20000 --no-fill
./rr 26 6 11 rr8-out.txt rr9-out.txt --seed 21 --rounds 7117 --iters 20000 --no-fill
./rr 26 6 11 rr9-out.txt rr10-out.txt --seed 26 --rounds 17200 --iters 20000 --no-fill
```

| stage | random seed | rounds | start words | IMPROVE lines (round: words) | output words | sha256 of the output file |
|---|---|---|---|---|---|---|
| 7 | 15 | 7784 | 12741 | 7784: 12742 | 12742 | 2e7d53e9029be17ff733ded692debbb470607aae77ec91218af14090a72d0b39 |
| 8 | 18 | 11802 | 12742 | 8235: 12743, 8920: 12744, 11802: 12745 | 12745 | 7c764c2bcfbb089207fb5b4b0cd1f71bfb41dd9bd314595bfe868de791b87820 |
| 9 | 21 | 7117 | 12745 | 7117: 12746 | 12746 | aa9a67d7dd25e9e761580e96d44d1b38166ea8edb4479fedce85a98cf90dd569 |
| 10 | 26 | 17200 | 12746 | 13236: 12747, 13246: 12748, 16813: 12749, 17200: 12750 | 12750 | 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6 |

The output file of stage 10 is the object, byte for byte (first line `# rr 26 6 11 <code> <out> --seed 26 --rounds 17200 --iters 20000 --no-fill | round 17200 M=12750`). The intermediate output files of stages 7 to 9 are not included; `rebuild.sh` checks their sha256 as given in the table.

The original runs of the four stages had `--rounds 20000` and found no larger code after rounds 7784, 11802, 7117 and 17200. `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 7784` makes the same rounds as the original run up to that round, and its output file differs from the original run's output file only in the number after `--rounds` in the header. Each original run read the original output file of the stage before (for stage 7: the 12741-word code with `--rounds 20000` in its header, the same words in the same order as `start-12741words.txt`); the program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it, so files that differ only in that number give the same run. `logs/original-rr-seed15-run.log`, `logs/original-rr-seed18-run.log`, `logs/original-rr-seed21-run.log` and `logs/original-rr-seed26-run.log` are the outputs of the original runs of stages 7 to 10 (all 20000 rounds each; their last lines are `RESULT start 12741 best 12742 rounds 20000`, `RESULT start 12742 best 12745 rounds 20000`, `RESULT start 12745 best 12746 rounds 20000` and `RESULT start 12746 best 12750 rounds 20000`); those runs were made on macOS arm64. The original logs record no run times.

## The rebuild (stages 7 to 10)

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), checks the sha256 of `start-12741words.txt`, compiles `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs the four commands above on a copy of that file in a temporary folder, after each stage prints the time and the shell's `times` and checks the sha256 of that stage's output file against the table above, and compares rr10-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on macOS arm64 (Apple clang 21.0.0) at nice 10: it started at 2026-12-19T05:04:57Z and finished at 2026-12-19T20:32:46Z (UTC; about 15.5 hours of wall time); its last `times` line gives 924m26.874s user and 0m50.384s system CPU for the program and the compiler, 55517.3 CPU seconds (about 15.4 hours); its last lines are `equals the object, byte for byte` and `PASS`. Every `IMPROVE` and `round` line of each stage in it equals the corresponding line of the original log of that stage, up to the stage's last round.

## Stages 1 to 6

This package does not replay stages 1 to 6. They are given with their exact commands, seeds and original logs in the package of pull request #1460 (https://github.com/elder-plinius/V3R1T4S/tree/0b8cb9d4b51cde82fa46454c5dbb20adaff1e03e/known-knowns/bigger-codes/2026-12-13-benjamin-meadows-5c2342dc, file how-we-built-it/COMMANDS.md). That package's `rebuild.sh` replays stage 6 and reproduced the 12741-word code byte for byte (its how-we-built-it/logs/rebuild-run.log ends with `equals the object, byte for byte` and `PASS`); it holds a replay of stage 5 (how-we-built-it/logs/stage5-replay-run.log) and points to the replays of stages 1 to 4 in the packages of pull requests #1425 and #1448. In short: the 12504-word code the table hosted for this cell until 2026-12-10 (https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H, our own, pull request #1316, built from the 8733-word A(25,6,11) code https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H of Jiang Chang lengthened by a 0 coordinate) was taken to 12508 words by four seeded bit-swap tabu runs (stage 1), and then to 12717, 12728, 12729, 12734 and 12741 words by ruin-and-recreate runs of the same rr.cpp with random seeds 2, 4, 7, 11 and 13 (stages 2 to 6).
