# Commands

The object was built in three stages from the 12504-word code the table hosts for this cell. `rebuild.sh` replays stage 3 only, from the 12717-word output of stage 2 included as `start-12717words.txt`; stages 1 and 2 are given below with their exact commands and original logs, and are not replayed by `rebuild.sh`. The whole chain was replayed once by `logs/full-chain-replay.sh` (last section).

## Start code

https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H (sha256 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130), hexadecimal, one word per line. `seed_to_rows.py FILE 26` writes one 0/1 row per word in the file's order (the hexadecimal number's binary expansion, padded on the left to 26 digits). The rows have sha256 0fa179065ba2c50bf5c9d05dc8c9fbfcb091adbe322ee491ec30e86a1241d462.

## Stage 1: four tabu runs, 12504 to 12508 words

`cwbst.cpp` (C++17, standard library only) is a seeded bit-swap tabu search. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code follows William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Arguments: n w d size seed cpu_seconds outfile startfile tabu_min tabu_max restart_after. A run reads the start file's words (here the previous code, M words) and adds one more: the word of least penalty against them among a random sample of min(2,000,000, 4x10^9 / M) weight-11 words drawn by a generator seeded from the run's own generator (here 319,897, 319,872, 319,846 and 319,820 words for M = 12504, 12505, 12506, 12507). Then it repeats: pick a random word in conflict (distance below 6 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 from a position where both words have a 1 to a position where both words have a 0, and apply the move with the lowest penalty (sum over pairs at distance below 6 of 6 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It reads the clock only to stop at the CPU-second limit, so a run that finishes gives the same output for the same seed and start file.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
./cwbst 26 11 6 12505 5030 7200 out-12505.txt start.txt 1 5 1000000000
./cwbst 26 11 6 12506 5031 7200 out-12506.txt out-12505.txt 5 15 1000000
./cwbst 26 11 6 12507 5035 7200 out-12507.txt out-12506.txt 5 15 1000000
./cwbst 26 11 6 12508 5026 7200 out-12508.txt out-12507.txt 1 5 1000000000
```

`chain.tsv` lists the four runs with the sha256 of each output file. The first run's added word had no conflict, so that run made no moves: the hosted 12504-word code is not maximal (pull request #1364 observed the same). The 12508-word code (out-12508.txt) is our own code of 2026-12-01; it was never claimed or sent to the table. The four runs were made with a 1200 CPU-second limit on Linux x86-64 (compiled with -O3 -march=native); `logs/original-tabu-runs.tsv` gives their CPU times as recorded then:

| step | size | random seed | tabu min, max, restart | CPU s (original) |
|---|---|---|---|---|
| 1 | 12505 | 5030 | 1 5 1000000000 | 7.9 |
| 2 | 12506 | 5031 | 5 15 1000000 | 501.7 |
| 3 | 12507 | 5035 | 5 15 1000000 | 519.1 |
| 4 | 12508 | 5026 | 1 5 1000000000 | 9.9 |

The commands above use a 7200 CPU-second limit, which does not change a run that finishes.

## Stages 2 and 3: ruin and recreate, 12508 to 12717 to 12726 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`) is a ruin-and-recreate search. Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--no-fill] ...` (all options in the source). Words of weight 11 are at distance at least 6 exactly when they share at most 8 ones. Each round:

1. ruin: remove a region of the code, between 3% and 12% of its words (and at most 2x10^7 / 5941 words, 5941 being the number of weight-11 words closer than 6 to a given word). The region is, at random, either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern, or the code words sharing the most ones with a random code word.
2. recreate: every weight-11 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. An iterated local search for a maximum independent set starts from the removed words and runs 20000 iterations (`--iters 20000`): (1,2)-swaps (remove one solution word, insert two of its neighbours whose only solution neighbour it was), forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls 2 or more below it (when it falls 1 below, with probability 1/2), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. the region is replaced by the best set found when that set is not smaller.

`--no-fill` skips the program's optional first step (adding free words before round 1). The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options and the round. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 26 6 11 out-12508.txt rr1-out.txt --seed 2 --rounds 19932 --iters 20000 --no-fill
./rr 26 6 11 rr1-out.txt rr2-out.txt --seed 4 --rounds 9751 --iters 20000 --no-fill
```

Stage 2 (random seed 2) reached 12717 words in round 19932. Its output file is included as `start-12717words.txt` (sha256 6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b, 12717 words, first line `# rr 26 6 11 <code> <out> --seed 2 --rounds 20000 --iters 20000 --no-fill | round 19932 M=12717`; the original run had `--rounds 20000` and found no larger code after round 19932). Stage 3 reads that file (the `#` line is a comment to the program) and reaches 12726 words in round 9751; rr2-out.txt is then the object, byte for byte (first line `# rr 26 6 11 <code> <out> --seed 4 --rounds 9751 --iters 20000 --no-fill | round 9751 M=12726`).

The original stage-3 run had `--rounds 20000`. `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 9751` makes the same rounds as the original run up to round 9751, and its output file differs from the original run's output file of round 9751 only in the number after `--rounds` in the header. `logs/original-rr-seed2-run.log` is the output of the original stage-2 run (all 20000 rounds). `logs/original-rr-seed4-run.log` is the output of the original stage-3 run up to round 9751 (its first 107 lines). The original logs record no run times for these stages.

## The rebuild (stage 3)

```sh
sh how-we-built-it/rebuild.sh
```

It checks the sha256 of `start-12717words.txt`, compiles `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs `./rr 26 6 11 in-12717.txt rr2-out.txt --seed 4 --rounds 9751 --iters 20000 --no-fill` on a copy of that file, prints the shell's `times` and compares rr2-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one replay on Linux x86-64 (g++ 14.2.0), made on 2026-12-09 and 2026-12-10 at nice 10 by `logs/replay-script.sh`, which runs the same commands as `rebuild.sh` but takes the start file as an argument and does not check its sha256 (it was given a byte-identical copy of `start-12717words.txt`; the file is kept as it was run, and its comment line still gives the name it had then, segB.sh, when it sat in the folder above the package folder). Its `times` line gives 828m39.01s user and 2m31.83s system CPU for the program and the compiler, 49870.8 CPU seconds (about 13.9 hours). Every `IMPROVE` and `round` line of that replay equals the corresponding line of `logs/original-rr-seed4-run.log`.

## One replay of the whole chain

```sh
sh how-we-built-it/logs/full-chain-replay.sh
```

Run from the package folder (curl, a C++17 compiler and Python 3; one core). It downloads https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H and checks its sha256, converts it with `seed_to_rows.py`, compiles `cwbst.cpp` and `rr.cpp` (with -mpopcnt on x86-64), replays the four tabu runs of `chain.tsv` with a 7200 CPU-second limit each (checking each output's sha256), runs stage 2 as `./rr 26 6 11 out-12508.txt rr1-out.txt --seed 2 --rounds 19932 --iters 20000 --no-fill` and checks its output against sha256 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2 (the bytes of `start-12717words.txt` with `--rounds 20000` in its header line written as `--rounds 19932`), then runs stage 3 from that output as `rebuild.sh` does and compares the result with the object byte for byte. The script is kept as it was run; it was run as `how-we-built-it/rebuild.sh` of a copy of this folder, which its comment lines still say.

`logs/full-chain-replay.log` is its output. Every tabu output matched `chain.tsv`; stage 2 reached 12717 words in round 19932 and its output matched the sha256 above; stage 3 reached 12726 words in round 9751, and the last lines are `second ruin-and-recreate output file equals the object, byte for byte` and `PASS`. Its `IMPROVE` lines equal those of `logs/original-rr-seed2-run.log` up to round 19932 and those of `logs/rebuild-run.log` for stage 3. It ran as one process at nice 10 on a shared Linux x86-64 machine (g++ 14.2.0), launched on 2026-12-09 at about 21:07Z (the time recorded at launch); its output file was last written at 2026-12-11T12:20:40Z (the file's modification time), about 39.2 hours of wall time. Its CPU time was not recorded: the log's "CPU seconds" lines read 0.0 because the script calls the shell's `times` inside a command substitution `$(...)`, which reports the time of that subshell, not of the steps. The tabu runs print their own CPU times in the log (9.6, 768.3, 952.4 and 13.7 seconds).
