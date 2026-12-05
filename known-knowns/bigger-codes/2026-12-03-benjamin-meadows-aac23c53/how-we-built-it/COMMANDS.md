# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H (sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992), words of length 30. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`. The third and later arguments of `seed_to_rows.py` (`shorten 1 0`) derive the start code from the file, shortened at position 1 (counting from 0, left to right): the words with a 0 there, with that position deleted.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a30.10.10.373H https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H
python3 how-we-built-it/seed_to_rows.py a30.10.10.373H 30 shorten 1 0 > start.txt
./cwbst 29 10 10 267 5007 3600 out-267.txt start.txt 5 15 1000000
```

Arguments: n = 29, w = 10, d = 10, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 10 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 10 of 10 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 267 | 5007 | 5 15 1000000 | 61977484 | 423.2 |
| 2 | 268 | 5021 | 5 15 1000000 | 165227159 | 901.7 |
| 3 | 269 | 1007 | 5 15 1000000 | 9418153 | 52.5 |
| 4 | 270 | 5011 | 5 15 1000000 | 54538126 | 366.9 |
| 5 | 271 | 5015 | 5 15 1000000 | 86033719 | 830.4 |
| 6 | 272 | 5013 | 5 15 1000000 | 33953859 | 187.9 |

Total CPU time of the original runs: 2762.6 s. The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
