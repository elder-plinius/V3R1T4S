# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H (sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe), words of length 27. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a27.8.12.3387H https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H
python3 how-we-built-it/seed_to_rows.py a27.8.12.3387H 27 > start.txt
./cwbst 27 12 8 3388 5001 3600 out-3388.txt start.txt 5 15 1000000
```

Arguments: n = 27, w = 12, d = 8, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 8 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 8 of 8 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 3388 | 5001 | 5 15 1000000 | 16231030 | 422.8 |
| 2 | 3389 | 1011 | 5 15 1000000 | 1229560 | 32.9 |
| 3 | 3390 | 5001 | 5 15 1000000 | 21031063 | 544.7 |
| 4 | 3391 | 1004 | 1 5 1000000000 | 2202685 | 56.8 |
| 5 | 3392 | 5001 | 5 15 1000000 | 18185807 | 431.2 |
| 6 | 3393 | 1017 | 5 15 1000000 | 2240188 | 55.3 |
| 7 | 3394 | 5035 | 5 15 1000000 | 21564836 | 538.7 |
| 8 | 3395 | 5003 | 5 15 1000000 | 13697 | 1.0 |
| 9 | 3396 | 5019 | 5 15 1000000 | 7010489 | 173.2 |
| 10 | 3397 | 5001 | 5 15 1000000 | 4075161 | 98.5 |
| 11 | 3398 | 1005 | 5 15 1000000 | 2004901 | 48.9 |
| 12 | 3399 | 5039 | 5 15 1000000 | 26104279 | 645.4 |
| 13 | 3400 | 5037 | 5 15 1000000 | 29022137 | 726.9 |

Total CPU time of the original runs: 3776.3 s. The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
