# Commands

The search program is `cwbst.cpp` (C++17, standard library only): a seeded bit-swap tabu search for binary constant-weight codes. Its move scheme and parameter names (tabu tenure drawn from a range, aspiration on a new best penalty, restart after a run without improvement) follow `bit-swap-tabu.c` by Christopher D. Rosin (https://github.com/Constructive-Codes/CWBC, MIT licence; notice in `LICENSE-CWBC`); starting from a known code follows William Echols (arXiv:2608.13906). The bitset bookkeeping is the program's own. The file is byte for byte the `cwbst.cpp` of the package of pull request #1347 (sha256 b3dd92ead97e784dde31329985fade291cca7ad1489d26ac3c37c66a3dc4c36a).

Arguments: n w d size seed cpu_seconds outfile startfile tabu_min tabu_max restart_after. A run reads the start file's words (lines starting with `#` are skipped; here M distinct words) and adds the missing word(s): a word of least penalty against the start words among a random sample of min(2,000,000, 4x10^9 / M) weight-12 words drawn by a generator seeded from the run's own generator, ties broken by that generator. Then it repeats: pick a random word in conflict (distance below 8 to some other word) and a random partner it conflicts with; over both words, try every move of a 1 from a position where both words have a 1 to a position where both words have a 0, and apply the move with the lowest penalty (sum over pairs at distance below 8 of 8 minus their distance), skipping tabu moves unless they beat the best penalty so far, ties broken by the seeded generator (std::mt19937). After restart_after steps without a new best penalty it restarts from the start words with a new added word from the same sample. It stops when the penalty is 0 and writes the words, one 0/1 row per word, with no header line. It reads the clock only to stop at the CPU-second limit, so a run that finishes gives the same output for the same seed and start file.

## The chain

`chain.tsv` lists the 14 runs, in order; each run's output is the next run's start file, and run 1 starts from https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H (sha256 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe), converted to one 0/1 row per word; that 3387-word code was itself built by the same search from Kerem Dilker's 3374-word code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H (pull request #1262). Tabu settings by seed parity: even seeds 1 5 1000000000, odd seeds 5 15 1000000.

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
| 14 | 3401 | 5081 | 5 15 1000000 | 42004113 | 999.5 |

Runs 1 to 13 are the chain of pull request #1347 of this repository; its object, the output of run 13 with a one-line `#` description added, is included here as `start-3400words.txt` (sha256 ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53). The original runs ran on Linux x86-64 hosts of one worker pool (compiled with -O3 -march=native), each with a CPU-second limit of 120 or 1200 (`logs/original-runs.tsv`; the runs that found nothing are not listed there). Run 14 had a 1200 CPU-second limit, started from the output file of run 13 (the same 3400 words as `start-3400words.txt`, after a different one-line `#` description), and finished on 2026-12-12 at 18:59:03 UTC. The object is the output of run 14 with a one-line `#` description added by the pool; the description lists the root code and the chain as size/seed/CPU limit/CPU seconds.

## Run 14, the step this package replays

```sh
c++ -O2 -std=c++17 -o cwbst how-we-built-it/cwbst.cpp
./cwbst 27 12 8 3401 5081 7200 out-3401.txt how-we-built-it/start-3400words.txt 5 15 1000000
```

The CPU limit of 7200 s instead of the original 1200 s does not change a run that finishes. In the sample step M = 3400, so the sample has min(2,000,000, 4x10^9 / 3400) = 1,176,470 words. `out-3401.txt` is then the object without its first line, byte for byte.

## The rebuild

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), checks the sha256 of `start-3400words.txt`, compiles `cwbst.cpp` with -O2 (plus -mpopcnt on x86-64, which changes only the speed), runs the command of run 14 above, prints the program's output (the line `padlib size ...` reports the number of least-penalty sample words, their penalty and the number of start words; the `RESULT` line the step count, restarts and CPU seconds), the shell's `times` and the end time, checks that the run ended with penalty 0 after 42004113 steps, and compares the output with the object (without its first line) byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on Linux x86-64 (g++ 13.3.0) at nice 5: it started at 2026-12-13T04:51:52Z and finished at 2026-12-13T05:25:47Z (UTC; about 34 minutes of wall time); its `times` line gives 33m54.24s user and 0m0.24s system CPU for the program and the compiler, 2034.5 CPU seconds; the program's own `RESULT` line reads `RESULT FOUND pen 0 steps 42004113 restarts 42 cpu 2033.3`; its last lines are `search output equals the object (without its first line), byte for byte` and `PASS`.

## Runs 1 to 13

This package does not replay runs 1 to 13. The merged package of pull request #1347 (https://github.com/elder-plinius/V3R1T4S/tree/3885b25744c5a72f69606f1dd6b3ec8cdf2a2e94/known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d) has the same `cwbst.cpp`, the chain of runs 1 to 13 (`how-we-built-it/chain.tsv`), a `rebuild.sh` that downloads the 3387-word code, checks its sha256 and replays the 13 runs, and the log of one such replay (`how-we-built-it/logs/rebuild-run.log`), whose last lines are `search output equals the object (without its first line), byte for byte` and `PASS`.
