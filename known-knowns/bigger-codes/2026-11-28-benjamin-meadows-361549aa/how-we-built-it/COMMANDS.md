# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H (sha256 dd5d12e69e0b56364f8aef3be821c02c05960dd0425f526eace971f89bd39735), words of length 28. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`. The third and later arguments of `seed_to_rows.py` (`lengthen 0`) derive the start code from the file, lengthened by appending a 0 to every word.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a28.4.5.3822H https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H
python3 how-we-built-it/seed_to_rows.py a28.4.5.3822H 28 lengthen 0 > start.txt
./cwbst 29 5 4 4492 1003 3600 out-4492.txt start.txt 5 15 1000000
```

Arguments: n = 29, w = 5, d = 4, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 4 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 4 of 4 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000) (the first and last five of the 48 runs; all of them are in `chain.tsv` and `logs/original-runs.tsv`):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 4492 | 1003 | 5 15 1000000 | 2042 | 0.4 |
| 2 | 4493 | 1001 | 5 15 1000000 | 0 | 0.3 |
| 3 | 4494 | 1001 | 5 15 1000000 | 0 | 0.3 |
| 4 | 4495 | 1001 | 5 15 1000000 | 0 | 0.3 |
| 5 | 4496 | 1001 | 5 15 1000000 | 0 | 0.3 |
| ... | | | | | |
| 44 | 4535 | 1001 | 5 15 1000000 | 1 | 0.3 |
| 45 | 4536 | 1001 | 5 15 1000000 | 38724 | 2.0 |
| 46 | 4537 | 1001 | 5 15 1000000 | 25077 | 1.4 |
| 47 | 4538 | 1001 | 5 15 1000000 | 31318 | 1.7 |
| 48 | 4539 | 1001 | 5 15 1000000 | 177792 | 7.9 |

Total CPU time of the original runs: 26.6 s. The original runs ran on the Linux x86-64 and macOS arm64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
