# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d12/i26.11 (sha256 e5b123755aac7dc760b69ad1d262b38cc832fac36f03862aeca038360ec24d92), words of length 26. It is converted to one 0/1 row per word by `seed_to_rows.py`. The third and later arguments of `seed_to_rows.py` (`lengthen 0`) derive the start code from the file, lengthened by appending a 0 to every word. The start file is hosted as a group description (generators and orbit representatives), so `seed_to_rows.py` expands it and writes the words in increasing order; the search itself read the same words in another order (the order in which the worker pool's own expansion produced them). `start-positions.txt` records that order and nothing else: line k is the line number, in the expanded and derived list, of the k-th word the search read. `rebuild.sh` checks that it is an ordering of all the derived words and builds the start file from the downloaded code in that order. Because the search is order-dependent, the replay needs that order, not only the set.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o i26.11 https://aeb.win.tue.nl/codes/cwc/d12/i26.11
python3 how-we-built-it/seed_to_rows.py i26.11 26 lengthen 0 > derived.txt
awk 'NR==FNR{w[NR]=$0;next}{print w[$1]}' derived.txt how-we-built-it/start-positions.txt > start.txt
./cwbst 27 11 12 55 5003 3600 out-55.txt start.txt 5 15 1000000
```

Arguments: n = 27, w = 11, d = 12, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 12 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 12 of 12 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 55 | 5003 | 5 15 1000000 | 11821157 | 27.0 |
| 2 | 56 | 1001 | 5 15 1000000 | 10268 | 0.3 |
| 3 | 57 | 1001 | 5 15 1000000 | 62016 | 0.4 |
| 4 | 58 | 1007 | 5 15 1000000 | 9544024 | 22.8 |

Total CPU time of the original runs: 50.5 s. The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
