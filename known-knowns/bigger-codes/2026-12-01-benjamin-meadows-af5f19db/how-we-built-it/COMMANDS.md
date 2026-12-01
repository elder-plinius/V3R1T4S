# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82 (sha256 12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff), words of length 27. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`. The third and later arguments of `seed_to_rows.py` (`shorten 15 1`) derive the start code from the file, shortened at position 15 (counting from 0, left to right): the words with a 1 there, with that position deleted.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a27.12.12.82 https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82
python3 how-we-built-it/seed_to_rows.py a27.12.12.82 27 shorten 15 1 > start.txt
./cwbst 26 11 12 42 5007 3600 out-42.txt start.txt 5 15 1000000
```

Arguments: n = 26, w = 11, d = 12, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 12 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 12 of 12 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The run, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 42 | 5007 | 5 15 1000000 | 4228265 | 13.8 |

Total CPU time of the original run: 13.8 s. The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
