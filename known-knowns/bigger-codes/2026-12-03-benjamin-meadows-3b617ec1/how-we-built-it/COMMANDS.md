# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H (sha256 f98d0c289371f4c044ec976aedf1837902c13c436d15d891e72b90496b499e30), words of length 28. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a28.8.10.2167H https://aeb.win.tue.nl/codes/cwc/d8/a28.8.10.2167H
python3 how-we-built-it/seed_to_rows.py a28.8.10.2167H 28 > start.txt
./cwbst 28 10 8 2168 5301 3600 out-2168.txt start.txt 5 15 1000000
```

Arguments: n = 28, w = 10, d = 8, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 8 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 8 of 8 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 (replay) | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 2168 | 5301 | 5 15 1000000 | 19436051 | 960.4 |
| 2 | 2169 | 1006 | 1 5 1000000000 | 0 | 8.9 |
| 3 | 2170 | 5044 | 1 5 1000000000 | 14659269 | 688.9 |
| 4 | 2171 | 1011 | 5 15 1000000 | 1976166 | 99.7 |
| 5 | 2172 | 1007 | 5 15 1000000 | 4825 | 8.9 |
| 6 | 2173 | 5023 | 5 15 1000000 | 5195809 | 200.0 |
| 7 | 2174 | 5009 | 5 15 1000000 | 4563986 | 167.9 |
| 8 | 2175 | 1015 | 5 15 1000000 | 2021686 | 91.2 |

For this cell the host that ran the original runs was shut down before its run records were copied, so the original step counts were not kept. The step counts in `chain.tsv` and in the table above are those of a replay (`logs/rebuild-run.log`), and the CPU seconds are the ones written into the first line of each code the original runs found. The replay's final output is compared with the object byte for byte, which does not depend on those counts.

Total CPU time of the original runs: 2225.9 s. The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
