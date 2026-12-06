# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code follows William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own.

Start code: https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124 (Rusty McMurray, label Mur; sha256 d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66), a `$BASE=16` file of 124 hexadecimal words of length 29. It is converted to one 0/1 row per word, in the file's order, by `seed_to_rows.py` (each hexadecimal number written in binary, padded on the left to 29 digits).

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
curl -sS -o a29.12.12.124 https://aeb.win.tue.nl/codes/cwc/d12/a29.12.12.124
python3 how-we-built-it/seed_to_rows.py a29.12.12.124 29 > start.txt
./cwbst 29 12 12 125 1004 3600 out-125.txt start.txt 1 5 1000000000
```

Arguments: n = 29, w = 12, d = 12, target size, random seed, CPU-second limit, output file, start file, tabu tenure minimum and maximum, restart after this many iterations without improvement. The program reads the start file's words and adds the missing word(s): since C(29,12) = 51,895,935 is above the program's full-enumeration limit of 5×10^7 words, the candidates are a random sample of min(2,000,000, 4×10^9 / number of start words) weight-12 words, which is 2,000,000 for 124 to 128 start words, drawn with replacement from a second std::mt19937 seeded from the first (a draw equal to a start word is skipped); among the draws of least distance shortfall against the start words, the first generator picks the word that is added. On a restart the program re-reads the start words and picks the added word again from the same draws. It then repeats: pick a random word in conflict (distance below 12 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 from a position where both words have a 1 to a position where both have a 0, and apply the move with the lowest penalty (sum over pairs at distance below 12 of 12 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). It stops when the penalty is 0 and writes the words. It is deterministic for a given random seed and start file; the CPU limit only decides whether a run stops before it succeeds.

The runs, in order (`chain.tsv`; each run's output is the next run's start file; tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000):

| step | size | random seed | tabu min, max, restart | steps to penalty 0 | CPU s (original) | CPU s (replay) |
|---|---|---|---|---|---|---|
| 1 | 125 | 1004 | 1 5 1000000000 | 11123620 | 93.9 | 51.7 |
| 2 | 126 | 1005 | 5 15 1000000 | 8522 | 2.1 | 1.3 |
| 3 | 127 | 1007 | 5 15 1000000 | 1191861 | 11.3 | 7.4 |
| 4 | 128 | 1009 | 5 15 1000000 | 5253515 | 46.9 | 28.2 |
| 5 | 129 | 1015 | 5 15 1000000 | 1899175 | 23.4 | 11.5 |

Total CPU time of these runs: 177.6 s in the original, 100.1 s in the replay. The original runs were started by a watcher that reads Brouwer's table every hour on one Linux x86-64 machine: when the A(29,12,12) cell changed to 124 (Mur) with a hosted file, it downloaded that file, decoded it (124 words; the same 0/1 rows, in the same order, as `seed_to_rows.py` gives), ran a first stage and then the tabu search, two runs at a time, each with a CPU limit of 120 seconds (the program's sixth argument), with seeds 1001 upward. Each time a run reached the target size, the target went up by one and the next pair of runs started from that code; when both runs of a pair reached it, the one that finished first was kept (it is listed first in the log). The job stopped after 12 runs in a row at 130 words found nothing.

The first stage was `spanswap.cpp` (included here; it looks for "remove k words, add k+1" swaps among the weight-12 words of the GF(2) span of the code, extended by random vectors). On this code it ran for 201.8 CPU seconds and found no larger code (`logs/spanswap.log`: "RESULT start 124 best 124"), so it wrote no output and the chain starts from the decoded start code itself. It is not needed for the rebuild.

Logs: `logs/job.log` is the watcher's log of the job, unedited (times UTC); `logs/original-runs.tsv` lists all 28 tabu-search runs of the job from that log, with the 5 chain runs marked; `logs/spanswap.log` is the first stage's output; `logs/rebuild-run.log` is the output of one replay. `sh how-we-built-it/rebuild.sh` downloads the start file, checks its sha256, converts it, compiles with -O2 (plus -mpopcnt on x86-64, for speed only), replays every step with the recorded seed and settings and a 3600 CPU-second limit, checks that each ends with the recorded step count, and compares the final output with the object byte for byte.
