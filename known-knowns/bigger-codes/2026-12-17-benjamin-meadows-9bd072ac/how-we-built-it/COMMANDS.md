# Commands

The object was built in two stages, two runs of a ruin-and-recreate search, from VerifyHash's 3879-word A(28,8,11) code. `rebuild.sh` replays both stages from the included copy of the start code, checks the stage-1 output against the included 3887-word code `stage1-3887words.txt`, and compares the stage-2 output with the object byte for byte.

## Start code

`start-3879words.txt` is byte for byte the file codes/a28_8_11_3879.txt of release 185 of https://github.com/verifyhash/coding-theory-records (https://github.com/verifyhash/coding-theory-records/tree/main/releases/185-record-constant-weight-code-a28-8-11-3879), archived as Zenodo DOI 10.5281/zenodo.25165278: sha256 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a, the value listed in that release's SHA256SUMS. It has 3879 words of length 28 and weight 11, one per line as 0/1 characters, with minimum distance 8. It is published under the MIT licence; the release's licence notice is copied as `LICENSE-VERIFYHASH`. To fetch it yourself:

```sh
curl -sL -o a28_8_11_3879.txt https://raw.githubusercontent.com/verifyhash/coding-theory-records/main/releases/185-record-constant-weight-code-a28-8-11-3879/codes/a28_8_11_3879.txt
shasum -a 256 a28_8_11_3879.txt   # (or sha256sum) expected: 360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a
```

## The program

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`) is a ruin-and-recreate search. Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--no-fill] ...` (all options in the source). Words of weight 11 are at distance at least 8 exactly when they share at most 7 ones. Each round:

1. ruin: remove a region of the code, between 3% and 12% of its words and at most 2x10^7 / 119868 words, that is at most 166 words for this cell (119868 being the number of weight-11 words closer than 8 to a given word, the word itself included; the run prints it as `ball 119868`). The region is, at random, either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern, or the code words sharing the most ones with a random code word.
2. recreate: every weight-11 word at distance at least 8 from the rest of the code and closer than 8 to a removed word is a vertex (the removed words are among them); two vertices closer than 8 are joined. An iterated local search for a maximum independent set starts from the removed words and runs 20000 iterations (`--iters 20000`): (1,2)-swaps (remove one solution word, insert two of its neighbours whose only solution neighbour it was), forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls 2 or more below it (when it falls 1 below, with probability 1/2), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. the region is replaced by the best set found when that set is not smaller.

`--no-fill` skips the program's optional first step (adding free words before round 1). The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options and the round. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads. The method follows pull request #1364 of this repository (ruin and recreate by removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem); the program is our own implementation, and its two source files have the same sha256 as those of the package of pull request #1460 (dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 for rr.cpp and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b for cwlib.hpp).

## Stage 1: random seed 1, 3879 to 3887 words

```sh
c++ -O2 -mpopcnt -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 28 8 11 start-3879words.txt rr1-out.txt --seed 1 --rounds 18086 --iters 20000 --no-fill
```

The original run had `--rounds 20000` and was compiled as above with g++ 13.3.0 on Linux x86-64 (`-mpopcnt` only makes the program faster on x86-64, a hardware popcount; the results do not depend on it). It reached 3880 words in round 3202, 3881 in round 3940, 3882 in round 11624, 3883 in round 13381, 3884 in round 16069, 3885 in round 17749, 3886 in round 18056 and 3887 in round 18086, and found nothing larger up to round 20000; its output file then held the 3887-word code with the first line `# rr 28 8 11 <code> <out> --seed 1 --rounds 20000 --iters 20000 --no-fill | round 18086 M=3887`. `logs/original-rr-seed1-run.log` is the output of that run (all 20000 rounds; its last line is `RESULT start 3879 best 3887 rounds 20000`). rr1-out.txt of the command above is `stage1-3887words.txt`, byte for byte (sha256 c787ac5f83190ceba1266b1473803aeb30d28acd1637bcc71ea2e3ebd706c1f8, 3887 words, first line `# rr 28 8 11 <code> <out> --seed 1 --rounds 18086 --iters 20000 --no-fill | round 18086 M=3887`).

## Stage 2: random seed 5, 3887 to 3888 words

```sh
./rr 28 8 11 rr1-out.txt rr2-out.txt --seed 5 --rounds 180 --iters 20000 --no-fill
```

The original run read the original stage-1 output file and had `--rounds 20000`, on the same machine and build. It reached 3888 words in round 180 and found nothing larger up to round 20000. `logs/original-rr-seed5-run.log` is the output of that run (all 20000 rounds; its last line is `RESULT start 3887 best 3888 rounds 20000`). rr2-out.txt of the command above is the object, byte for byte (first line `# rr 28 8 11 <code> <out> --seed 5 --rounds 180 --iters 20000 --no-fill | round 180 M=3888`).

## Why the round counts can be cut

`--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 18086` makes the same rounds as the original run up to that round, and its output file differs from the original run's output file only in the number after `--rounds` in the header; the same holds for `--rounds 180`. The original stage-2 run read the original stage-1 output file, whose header line said `--rounds 20000`; the program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it, so that file and `stage1-3887words.txt` (which differ only in that number) give the same run. The original logs record no run times.

## The rebuild

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), checks the sha256 of `start-3879words.txt`, compiles `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs stage 1 on a copy of that file, checks the sha256 of its output and compares it with `stage1-3887words.txt` byte for byte, runs stage 2 on that output, prints the time and the shell's `times`, and compares the stage-2 output with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on Linux x86-64 (g++ 13.3.0) at nice 5: it started at 2026-12-17T07:36:55Z and finished at 2026-12-18T10:50:56Z (UTC; about 27.2 hours of wall time); its last `times` line gives 1609m6.540000s user and 24m49.850000s system CPU for the program and the compiler, 98036.4 CPU seconds (about 27.2 hours); its last lines are `equals the object, byte for byte` and `PASS`. Every `IMPROVE` and `round` line of its stage 1 equals the corresponding line of `logs/original-rr-seed1-run.log`, and every `IMPROVE` and `round` line of its stage 2 equals the corresponding line of `logs/original-rr-seed5-run.log`.
