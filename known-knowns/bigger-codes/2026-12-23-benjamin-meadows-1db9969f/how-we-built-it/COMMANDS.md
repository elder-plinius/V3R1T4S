# Commands

The object was built in two stages, two runs in a row of the ruin-and-recreate program `rr.cpp`, from the 13887-word code of Warren Smith that the table hosts for this cell. `rebuild.sh` replays both from the hosted file.

## Start code

https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H (label Smi in the table: Warren Smith), fetched 2026-12-23T02:03:24Z: HTTP status 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 111105, sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422. Its first line is `$BASE=16`, then 13887 hexadecimal numbers, one per line. The file carries no licence statement, so it is not copied into this package; `rebuild.sh` downloads it (or takes a local copy as its first argument) and checks that sha256.

`hex_to_rows.py` (our own, Python 3 standard library) writes each number as its 26-digit binary expansion, padded on the left, in the same order: `python3 hex_to_rows.py a26.6.11.13887H 26 start-13887.txt`. The result (sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, 13887 lines) is byte for byte the start file of the original run of stage 1. Character i of a line is then the coefficient of 2^(25-i) of the hosted number; `rr.cpp` reads character i as coordinate i.

## Stages 1 and 2: ruin and recreate, 13887 to 13918 to 13920 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`; sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b, the same files, byte for byte, as in the packages of pull requests #1460 and #1517 of this repository) is a ruin-and-recreate search. Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--fmin F] [--fmax F] [--work W] [--ruin KIND] [--no-fill]` (all options in the source). Words of weight 11 are at distance at least 6 exactly when they share at most 8 ones. The program reads the code, sorts it, and in each round:

1. ruin: removes a region of the code of between 3% and 12% of its words (the defaults; the cap 2x10^7 divided by 5941, the number of weight-11 words closer than 6 to a given word, is 3366 words, above 12% of the code, so it does not bind here). With `--ruin pattern` the region is the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern (the first of up to 400 draws whose size lies in that range; when none does, the draw closest to it, cut to the upper limit, so such a region can be smaller than 3%).
2. recreate: every weight-11 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. An iterated local search for a maximum independent set starts from the removed words and runs 20000 iterations (`--iters 20000`): (1,2)-swaps (remove one solution word, insert two of its neighbours whose only solution neighbour it was), forced insertion of an old non-solution word (two to four of them with probability 1/16) as the perturbation, and a return to the best solution when the walk falls 2 or more below it (when it falls 1 below, with probability 1/2, and always when the undo log holds more than 200000 entries), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. replaces the region by the best set found when that set is not smaller.

`--no-fill` skips the program's optional first step (adding free words before round 1). The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options (no file paths), the round and the size. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 26 6 11 start-13887.txt rr1-out.txt --seed 106 --rounds 991 --iters 20000 --no-fill --ruin pattern
./rr 26 6 11 rr1-out.txt rr2-out.txt --seed 201 --rounds 227 --iters 20000 --no-fill --ruin pattern
```

| stage | random seed | rounds | start words | IMPROVE lines (round: words) | output words | sha256 of the output file |
|---|---|---|---|---|---|---|
| 1 | 106 | 991 | 13887 | 3: 13889, 12: 13891, 19: 13892, 26: 13893, 57: 13894, 73: 13895, 93: 13899, 155: 13900, 194: 13902, 202: 13903, 217: 13904, 225: 13905, 269: 13908, 282: 13909, 305: 13910, 310: 13911, 406: 13912, 867: 13914, 876: 13915, 890: 13916, 991: 13918 | 13918 | d8d9e48dfcb49a5c2e4d9b1db89eb08d574a90108189e8584cab6e797dcee452 |
| 2 | 201 | 227 | 13918 | 200: 13919, 227: 13920 | 13920 | 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee |

The output file of stage 2 is the object, byte for byte (first line `# rr 26 6 11 <code> <out> --seed 201 --rounds 227 --iters 20000 --no-fill --ruin pattern | round 227 M=13920`). The output file of stage 1 is not included; `rebuild.sh` checks its sha256 as given in the table.

The original runs of both stages had `--rounds 20000`. The original run of stage 1 reached 13918 words in round 991 and 13919 words in round 1703; its output file was copied when it held the 13918-word code of round 991, and that copy (first line `# rr 26 6 11 <code> <out> --seed 106 --rounds 20000 --iters 20000 --no-fill --ruin pattern | round 991 M=13918`) was the input of the original run of stage 2. `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 991` makes the same rounds as the original run up to that round, and its output file differs from that copy only in the number after `--rounds` in the header. The program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it, so input files that differ only in that number give the same run. `logs/original-rr-seed106-run.log` and `logs/original-rr-seed201-run.log` are the outputs of the original runs of stages 1 and 2, copied while both runs were still going (at rounds 3100 and 2100; neither has a RESULT line yet). `logs/original-fill-check-run.log` is the output of `rr 26 6 11 start-13887.txt <out> --seed 1 --rounds 0`, run on the start file before the search: it found no weight-11 word at distance at least 6 from all 13887 words (`fill: 0 free words`), so the hosted code is maximal. Those runs were made on Linux x86-64 (g++ 14.2.0). The original logs record no run times.

## The rebuild (stages 1 and 2)

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), downloads the hosted file (or copies the file given as its argument), checks its sha256, writes it as 0/1 rows with `hex_to_rows.py` and checks the sha256 of that file, compiles `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs the two commands above in a temporary folder, after each stage prints the time and the shell's `times` and checks the sha256 of that stage's output file against the table above, and compares rr2-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on Linux x86-64 (g++ 14.2.0, Python 3.13.5) at nice 10: it started at 2026-12-22T23:59:56Z and finished at 2026-12-23T01:06:52Z (UTC; 66 minutes 56 seconds of wall time); its last `times` line gives 66m41.640000s user and 0m12.600000s system CPU for the program and the compiler, 4014.2 CPU seconds; its last lines are `equals the object, byte for byte` and `PASS`. Every `IMPROVE` and `round` line of each stage in it equals the corresponding line of the original log of that stage, up to the stage's last round.
