# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code, and taking that code from a neighbouring cell by lengthening or shortening, follow William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H (sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3), words of length 30. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py`. The third and later arguments of `seed_to_rows.py` (`lengthen 0`) derive the start code from the file, lengthened by appending a 0 to every word.

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a30.10.14.1467H https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H
python3 how-we-built-it/seed_to_rows.py a30.10.14.1467H 30 lengthen 0 > start.txt
./cwbst 31 14 10 1540 5003 3600 out-1540.txt start.txt 5 15 1000000
```

Arguments: n = 31, w = 14, d = 10, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words, adds the missing word(s) of least distance shortfall against them, and then repeats: pick a random word in conflict (distance below 10 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 to a 0 position, and apply the move with the lowest penalty (sum over pairs at distance below 10 of 10 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000) (the first and last five of the 232 runs; all of them are in `chain.tsv` and `logs/original-runs.tsv`):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) |
|---|---|---|---|---|---|
| 1 | 1540 | 5003 | 5 15 1000000 | 270 | 9.9 |
| 2 | 1541 | 1001 | 5 15 1000000 | 0 | 10.3 |
| 3 | 1542 | 1002 | 1 5 1000000000 | 0 | 5.1 |
| 4 | 1543 | 1003 | 5 15 1000000 | 0 | 6.5 |
| 5 | 1544 | 1001 | 5 15 1000000 | 0 | 6.6 |
| ... | | | | | |
| 228 | 1767 | 1011 | 5 15 1000000 | 3546 | 12.3 |
| 229 | 1768 | 1009 | 5 15 1000000 | 663 | 7.3 |
| 230 | 1769 | 1014 | 1 5 1000000000 | 20929 | 13.0 |
| 231 | 1770 | 5005 | 5 15 1000000 | 5593274 | 230.0 |
| 232 | 1771 | 1001 | 5 15 1000000 | 2000346 | 86.8 |

Total CPU time of the original runs: 1683.1 s. The original runs ran on the Linux x86-64 and macOS arm64 hosts of one worker pool (compiled with -O3 -march=native); `logs/original-runs.tsv` lists the original runs of the chain with their CPU limits (the runs that found nothing are not listed). `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte; `logs/rebuild-run.log` is the output of one such replay.
