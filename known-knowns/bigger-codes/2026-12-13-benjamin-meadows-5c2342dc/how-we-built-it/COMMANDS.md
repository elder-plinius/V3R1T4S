# Commands

The object was built in six stages from the 12504-word code the table hosted for this cell until 2026-12-10. `rebuild.sh` replays stage 6, from the 12734-word output of stage 5 included as `start-12734words.txt`. Stage 5 was replayed separately from the object of pull request #1448 (section "The replay of stage 5"). Stages 1 to 4 are given below with their exact commands and original logs, and are not replayed by this package (last section).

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

## Stages 2 to 6: ruin and recreate, 12508 to 12717 to 12728 to 12729 to 12734 to 12741 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`) is a ruin-and-recreate search. Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--no-fill] ...` (all options in the source). Words of weight 11 are at distance at least 6 exactly when they share at most 8 ones. Each round:

1. ruin: remove a region of the code, between 3% and 12% of its words (and at most 2x10^7 / 5941 words, 5941 being the number of weight-11 words closer than 6 to a given word). The region is, at random, either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern, or the code words sharing the most ones with a random code word.
2. recreate: every weight-11 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. An iterated local search for a maximum independent set starts from the removed words and runs 20000 iterations (`--iters 20000`): (1,2)-swaps (remove one solution word, insert two of its neighbours whose only solution neighbour it was), forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls 2 or more below it (when it falls 1 below, with probability 1/2), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. the region is replaced by the best set found when that set is not smaller.

`--no-fill` skips the program's optional first step (adding free words before round 1). The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options and the round. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 26 6 11 out-12508.txt rr1-out.txt --seed 2 --rounds 19932 --iters 20000 --no-fill
./rr 26 6 11 rr1-out.txt rr2-out.txt --seed 4 --rounds 18662 --iters 20000 --no-fill
./rr 26 6 11 rr2-out.txt rr3-out.txt --seed 7 --rounds 18105 --iters 20000 --no-fill
./rr 26 6 11 rr3-out.txt rr4-out.txt --seed 11 --rounds 16297 --iters 20000 --no-fill
./rr 26 6 11 rr4-out.txt rr5-out.txt --seed 13 --rounds 11082 --iters 20000 --no-fill
```

Stage 2 (random seed 2) reached 12717 words in round 19932 (sha256 6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b for the output file of the original run, which had `--rounds 20000`). Stage 3 reads that file; it reaches 12726 words in round 9751 (the object of pull request #1425 of this repository is the output file of that round, with `--rounds 9751` in its header line), 12727 words in round 16891 and 12728 words in round 18662; rr2-out.txt is then the 12728-word code, sha256 43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161 (the object of pull request #1445). Stage 4 reads rr2-out.txt and reaches 12729 words in round 18105; rr3-out.txt is then the 12729-word code (sha256 cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0, 12729 words, first line `# rr 26 6 11 <code> <out> --seed 7 --rounds 18105 --iters 20000 --no-fill | round 18105 M=12729`; it is the object of pull request #1448). Stage 5 reads rr3-out.txt (the `#` line is a comment to the program) and reaches 12730 words in round 383, 12731 in round 6733, 12732 in round 7311, 12733 in round 12684 and 12734 in round 16297; rr4-out.txt is then the 12734-word code, included here as `start-12734words.txt` (sha256 5c0e18014fedfee5d2c773b6bca3d9e78abeedcd1c146ad14d69a95533470476, 12734 words, first line `# rr 26 6 11 <code> <out> --seed 11 --rounds 16297 --iters 20000 --no-fill | round 16297 M=12734`). Stage 6 reads rr4-out.txt and reaches 12735 words in round 3736, 12736 in round 5611, 12737 in round 5689, 12738 in round 6263, 12739 in round 6601, 12740 in round 10933 and 12741 in round 11082; rr5-out.txt is then the object, byte for byte (first line `# rr 26 6 11 <code> <out> --seed 13 --rounds 11082 --iters 20000 --no-fill | round 11082 M=12741`).

The original stage-5 and stage-6 runs had `--rounds 20000` and found no larger code after rounds 16297 and 11082. `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 11082` makes the same rounds as the original run up to that round, and its output file differs from the original run's output file only in the number after `--rounds` in the header. The original stage-6 run read the original stage-5 output file, whose header line said `--rounds 20000`; the program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it, so that file and `start-12734words.txt` (which differ only in that number) give the same run. `logs/original-rr-seed2-run.log`, `logs/original-rr-seed4-run.log` and `logs/original-rr-seed7-run.log` are the outputs of the original stage-2, stage-3 and stage-4 runs (all 20000 rounds each). `logs/original-rr-seed11-run.log` and `logs/original-rr-seed13-run.log` are the outputs of the original stage-5 and stage-6 runs (all 20000 rounds each; their last lines are `RESULT start 12729 best 12734 rounds 20000` and `RESULT start 12734 best 12741 rounds 20000`); those two runs were made on macOS arm64. The original logs record no run times for these stages.

## The rebuild (stage 6)

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), checks the sha256 of `start-12734words.txt`, compiles `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs `./rr 26 6 11 in-12734.txt rr6-out.txt --seed 13 --rounds 11082 --iters 20000 --no-fill` on a copy of that file, prints the time and the shell's `times`, and compares rr6-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on macOS arm64 (Apple clang 21.0.0) at nice 5: it started at 2026-12-14T00:56:56Z and finished at 2026-12-14T04:42:17Z (UTC; about 3.8 hours of wall time); its last `times` line gives 221m9.788s user and 0m11.448s system CPU for the program and the compiler, 13281.2 CPU seconds (about 3.7 hours); its last lines are `equals the object, byte for byte` and `PASS`. Every `IMPROVE` line of it equals the corresponding line of `logs/original-rr-seed13-run.log`.

## The replay of stage 5

`start-12734words.txt` was itself reproduced byte for byte from the 12729-word code. `logs/stage5-replay.sh` is the script that was run (the same steps as `rebuild.sh`, for stage 5: sha256 check of the 12729-word code, which it reads as `how-we-built-it/start-12729words.txt`, then `./rr 26 6 11 in-12729.txt rr5-out.txt --seed 11 --rounds 16297 --iters 20000 --no-fill`, then a byte-for-byte comparison with the 12734-word code, which it reads as `object/A-26-6-11-12734words.txt`), and `logs/stage5-replay-run.log` is its output, on macOS arm64 (Apple clang 21.0.0) at nice 5: it started at 2026-12-13T17:18:11Z and finished at 2026-12-13T22:28:34Z (UTC; about 5.2 hours of wall time); its last `times` line gives 310m3.621s user and 0m14.766s system CPU for the program and the compiler, 18618.4 CPU seconds (about 5.2 hours); its last lines are `equals the object, byte for byte` and `PASS`, the object there being the 12734-word code, which is `start-12734words.txt` here. Every `IMPROVE` and `round` line of it equals the corresponding line of `logs/original-rr-seed11-run.log`. To repeat it, from this folder, with the object of pull request #1448:

```sh
mkdir s5 && cd s5
curl -sL -o in-12729.txt https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/82bfb28b1adb758d8269889a4d6fdc7f13019319/known-knowns/bigger-codes/2026-12-12-benjamin-meadows-cd966cf3/object/A-26-6-11-12729words.txt
shasum -a 256 in-12729.txt   # (or sha256sum) expected: cd966cf3bcdf982fe6acb7aa6f4adedf4452e5e8a5c9568e6016fd5eec8017a0
c++ -O2 -std=c++17 -o rr ../how-we-built-it/rr.cpp
./rr 26 6 11 in-12729.txt rr5-out.txt --seed 11 --rounds 16297 --iters 20000 --no-fill
cmp rr5-out.txt ../how-we-built-it/start-12734words.txt && echo PASS
```

The rr.cpp and cwlib.hpp of pull request #1448 have the same sha256 as the ones here (dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b).

## Stages 1 to 4

This package does not replay stages 1 to 4. The package of pull request #1448 of this repository (the 12729-word code, the start of stage 5) has the same stage-1 to stage-4 commands, `chain.tsv`, `cwbst.cpp`, `rr.cpp` and `cwlib.hpp`; its `rebuild.sh` replays stages 3 and 4 from the 12717-word output of stage 2 and reproduces the 12729-word code byte for byte, with a sha256 check of the 12728-word code in between: https://github.com/TheBenMeadows/V3R1T4S/tree/82bfb28b1adb758d8269889a4d6fdc7f13019319/known-knowns/bigger-codes/2026-12-12-benjamin-meadows-cd966cf3/how-we-built-it/logs/rebuild-run.log. The package of pull request #1425 of this repository (the 12726-word code of round 9751 of stage 3) holds a replay of stages 1 and 2 from the download of the 12504-word code: https://github.com/TheBenMeadows/V3R1T4S/tree/2a1001133c7ca94abf5f594008d2ed8ccd7dc809/known-knowns/bigger-codes/2026-12-10-benjamin-meadows-3156e8ed/how-we-built-it/logs/full-chain-replay.log (script: logs/full-chain-replay.sh in the same folder). In that replay every tabu output matched `chain.tsv` and the stage-2 output had sha256 771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2, which is the 12717-word stage-2 output with `--rounds 19932` in its header line.
