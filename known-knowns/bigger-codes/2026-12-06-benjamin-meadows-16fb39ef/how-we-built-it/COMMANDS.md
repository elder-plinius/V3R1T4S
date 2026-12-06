# Commands

Six stages; each stage's output is the next stage's input. All programs are the contributor's own. Stage 1 is the A(25,4,6) search of the merged claim known-knowns/bigger-codes/2026-12-04-benjamin-meadows-644da944 in this repository; its output is the 7891-word A(25,4,6) code of that claim, rebuilt here from the published 7800-word code rather than copied.

## Stage 1: the 7891-word A(25,4,6) code

`walk_d4_guided.cpp`, started from the 7800-word code Brouwer hosts for A(25,4,6), https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e; one hexadecimal word per line after `$BASE=16`), decoded by `parse_hfile.py` to one 0/1 row per word in the file's order, bit i of the hexadecimal value as character i. Original command (2026-12-01, one thread, at most 240 s): `OMP_NUM_THREADS=1 timeout 240 walk_d4_guided 25 6 h25_6.txt PREFIX 235 17 220 12 1`. It reached 7891 words at iteration 1696699 (`logs/stage1-original-run.log`; its first line names the start file inside the search workspace). Output sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d. The program and its replay are described in that claim's COMMANDS.md; the start second there is 1796129326 (2026-12-01T12:48:46Z).

## Stage 2: shortening, 1900 words of length 24

`shorten_code.py` (run unchanged) keeps the words of the 7891-word code with a 1 at coordinate 18 (characters counted from 0), deletes that coordinate and writes the 1900 resulting weight-5 words of length 24 sorted as strings. Original command (2026-12-04): `python3 shorten_code.py cw-25-4-6.txt 25 s24_4_5.txt 18 1`. Output sha256 6595c04f9aea628b52f0086b2da17ef5cba7986dce52a79470c574f2b2ce15e6.

## Stage 3: exchanges that remove one word and add two, 1905 words

`degree1_augment.py` (run unchanged). Each round lists, for every word not in the code, the code words at distance 2 from it; among the words blocked by exactly one code word it groups them by that blocker, takes the largest group that contains two words at distance at least 4 from each other, removes the blocker and adds those two words. It stops when no group allows this. Deterministic (no random numbers; Python 3.10 or later for `int.bit_count`). Original command (2026-12-04): `python3 degree1_augment.py s24_4_5.txt s24_4_5_aug.txt 24 5 100`; it made five such exchanges, 1900 -> 1905 (`logs/stage3-original-run.log`). Output sha256 cb3084ecd0d3777c3dd180db90f691f05ddeb0d7ac60b25601f272d0d1904345.

## Stage 4: independent-set walk, 1905 -> 1915

`mis_otf.cpp`, original command (2026-12-04): `OMP_NUM_THREADS=1 mis_otf 24 5 4 seed24_4_5.txt m24_4_5.txt 600 1 88 32 100 100000 6 0` (n, w, d, start file, output file, seconds, threads, rng offset 88, sample 32, tabu 100, patience 100000, perturbation size 6, no iteration cap). Each iteration first adds, in random order, every word not at distance 2 from the code and not tabu; then it samples 32 words (64 after 50000 iterations without improvement) that are at distance 2 from exactly one code word, scores each mainly by how many other words blocked only by the same code word are at distance at least 4 from it, and swaps the best one in (the removed word is tabu for 100 to 199 iterations); with no such word, or after 100000 iterations without improvement, it removes 1 to 6 random words. The largest code seen is kept and written when the run ends. It reached 1915 words at iteration 366 and nothing larger before its 600-second wall-clock limit ended it at iteration 438390 (`logs/stage4-original-run.log`). Output sha256 66efad3f2de838cc271d62a069d98e3ac2401f7bdb60c9b6425b5c720404aa9e.

## Stage 5: fixed-size search at 1935 words

`fixedsize_d4otf_save.cpp`, original command (2026-12-04): `CLUSTERFILL=1 OMP_NUM_THREADS=3 fixedsize_d4otf_save 24 5 seed1915.txt f24w5_1935.txt 1935 1200 3 611 0 20000 5` (n, w, start file, output file, target size, seconds, threads, seedbase, initial loss %, patience, uphill %). It holds the size at 1935: it adds the 1915 words, then (CLUSTERFILL) words at distance 2 from exactly one code word, grouped by that word, larger groups first, then random words up to 1935, and repeatedly replaces a word that has conflicts (distance 2) by a non-tabu word with the fewest conflicts, with tabu lists, occasional uphill moves, perturbations and restores. Whenever the number of conflicting pairs reaches a new minimum it writes the current 1935 words, sorted, to `f24w5_1935.txt.best`. The run had three threads; each thread has its own state and generator (thread t seeds with seedbase + 0x9e3779b9 (t + 1) + start second), and the threads share only the record of the lowest conflict count, which decides whether a thread prints and writes its state. Thread 0 wrote the state that was used: 7 conflicting pairs at its iteration 300088, 11.9 s into the run (`logs/stage5-original-run.log`, last line); the log ends with that line, so no thread wrote a state with fewer conflicts before the run was stopped. Output sha256 fce9fa3936853a5cff418ed1e0d2a5ad3f4763fcd90815d78fe43979fb407b6c.

## Stage 6: deleting a minimum cover of the conflicts, 1928 words

`extract_valid_from_conf.py` (run unchanged) finds the pairs of the 1935 words at distance 2, computes a minimum vertex cover of these pairs by exact branching (deterministic), deletes it and writes the remaining words in increasing order of their value as a binary number (bit i = character i). The 7 conflicting pairs are disjoint, so the cover has 7 words and 1928 remain. Original command: `python3 extract_valid_from_conf.py f24w5_1935.txt.best 24 4 5 ex24w5.txt`. The output is the object.

## Replay

```sh
python3 how-we-built-it/parse_hfile.py a25.4.6.7800H 25 6 start.txt
g++ -O2 -std=c++17 -o walk how-we-built-it/walk_d4_guided_replay.cpp
g++ -O2 -std=c++17 -o mis how-we-built-it/mis_otf_replay.cpp
g++ -O2 -std=c++17 -o fs how-we-built-it/fixedsize_d4otf_save_replay.cpp
./walk 25 6 start.txt walk 1696699 17 1796129326 220 12 1
python3 how-we-built-it/shorten_code.py walk.best.txt 25 s24.txt 18 1
python3 how-we-built-it/degree1_augment.py s24.txt s24aug.txt 24 5 100
./mis 24 5 4 s24aug.txt m1915.txt 438390 1 88 32 100 100000 6 0 1796416484
CLUSTERFILL=1 ./fs 24 5 m1915.txt f1935.txt 1935 300088 1 611 0 20000 5 1796417993
python3 how-we-built-it/extract_valid_from_conf.py f1935.txt.best 24 4 5 out.txt
cmp out.txt object/A-24-4-5-1928words.txt
```

The original programs of stages 1, 4 and 5 seed their random generators with the start second of the run (`time(0)`) plus a fixed offset and stop on a wall-clock limit, and they did not print the seed. The replay programs (`*_replay.cpp`) are the original sources with exactly these changes (the `*.replay.diff` files are the complete diffs): the start second is an argument, the run stops after a given number of iterations instead of a number of seconds, OpenMP is removed (the replays run thread 0 only) and timing fields are dropped from the log lines. The start seconds were recovered by replaying the start of each run for every second in a window around its recorded start (from file times and the session's command times) and keeping the second that reproduced the first improvements of the original log at the same iterations; in each window exactly one second did. Stage 4: start second 1796416484 (2026-12-04T20:34:44Z), generator seed 88 + start second. Stage 5: start second 1796417993 (2026-12-04T20:59:53Z), generator seed 611 + 0x9e3779b9 + start second (modulo 2^32). The full replays then reproduce the logs: stage 4 prints the same ten improvement lines and the same final line as the original (iteration 438390, best 1915, 297385 swaps); stage 5 prints all 31 improvement lines that thread 0 printed in the original, plus one more (`bestconf 24 tid 0 iter 3786`) that the original did not print because thread 2 had already reached 24 conflicts at its iteration 2683. `rebuild.sh` checks every stage's output against the recorded sha256 and the object byte for byte.

Original run times: stage 1 reached 7891 words after 231 s; stage 4 ran until its 600-second wall-clock limit (the log does not record CPU time; the replay of its 438390 iterations takes a few seconds); stage 5's state was written 11.9 s into the run. One full replay took 344 s from start to end (GCC 14.2 on Linux x86-64, one core; verify-it-yourself/RECEIPTS.md). The stage 5 initialization uses `std::unordered_map` iteration order, `std::sort` on ties and `std::shuffle`, so the replay reproduces only with GCC's libstdc++.
