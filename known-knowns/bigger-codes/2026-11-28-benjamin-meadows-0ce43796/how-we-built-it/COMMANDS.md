# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H (sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7), words of length 28. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a28.10.14.817H https://aeb.win.tue.nl/codes/cwc/d10/a28.10.14.817H
python3 how-we-built-it/seed_to_rows.py a28.10.14.817H 28 > start.txt
./cwbst 28 14 10 818 1009 3600 out-818.txt start.txt 5 15 1000000
```

Arguments: n = 28, w = 14, d = 10, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 10 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 10 of 10 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 818 | 1009 | 5 15 1000000 | 2529676 | 53.8 |
| 2 | 819 | 1001 | 5 15 1000000 | 122731 | 6.5 |
| 3 | 820 | 1011 | 5 15 1000000 | 1750006 | 37.9 |
| 4 | 821 | 1005 | 5 15 1000000 | 295278 | 10.2 |
| 5 | 822 | 1019 | 5 15 1000000 | 848278 | 18.5 |
| 6 | 823 | 1005 | 5 15 1000000 | 178688 | 7.3 |
| 7 | 824 | 5001 | 5 15 1000000 | 9691055 | 195.2 |
| 8 | 825 | 1007 | 5 15 1000000 | 1533872 | 33.8 |
| 9 | 826 | 1001 | 5 15 1000000 | 169077 | 7.1 |
| 10 | 827 | 1011 | 5 15 1000000 | 544742 | 14.9 |
| 11 | 828 | 5005 | 5 15 1000000 | 25968645 | 522.1 |

Total CPU time of the original runs: 907.3 s. The original runs ran on the Linux x86-64 and macOS arm64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
