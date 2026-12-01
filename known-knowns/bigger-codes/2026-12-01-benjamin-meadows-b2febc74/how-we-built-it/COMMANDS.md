# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d14/a30.14.13.46 (sha256 892ec73137a83c55a5265dc7e029a9a5bc4becbc004905b2e401afe3edcc6722), words of length 30. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`. The third and later arguments of `seed_to_rows.py` (`lengthen 1`) derive the start code from the file, lengthened by appending a 1 to every word.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a30.14.13.46 https://aeb.win.tue.nl/codes/cwc/d14/a30.14.13.46
python3 how-we-built-it/seed_to_rows.py a30.14.13.46 30 lengthen 1 > start.txt
./cwbst 31 14 14 67 5003 3600 out-67.txt start.txt 5 15 1000000
```

Arguments: n = 31, w = 14, d = 14, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 14 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 14 of 14 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 67 | 5003 | 5 15 1000000 | 70243170 | 324.1 |
| 2 | 68 | 1001 | 5 15 1000000 | 354 | 0.9 |
| 3 | 69 | 1001 | 5 15 1000000 | 3 | 1.0 |
| 4 | 70 | 1001 | 5 15 1000000 | 16 | 0.9 |
| 5 | 71 | 1001 | 5 15 1000000 | 562 | 0.9 |
| 6 | 72 | 1001 | 5 15 1000000 | 140 | 0.9 |
| 7 | 73 | 1001 | 5 15 1000000 | 411 | 1.0 |
| 8 | 74 | 1001 | 5 15 1000000 | 377 | 0.9 |
| 9 | 75 | 1001 | 5 15 1000000 | 512 | 0.9 |

Total CPU time of the original runs: 331.5 s. The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
