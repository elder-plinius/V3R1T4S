# Commands

One run of `walk_d4_guided.cpp` (C++17, OpenMP, standard library only; the contributor's own program), started from the 7800-word code Brouwer hosts for A(25,4,6), https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H (sha256 b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e; one hexadecimal word per line after `$BASE=16`). `parse_hfile.py` decodes it to one 0/1 row per word in the file's order, bit i of the hexadecimal value as character i.

The original command (one thread, at most 240 s):

```sh
OMP_NUM_THREADS=1 timeout 240 walk_d4_guided 25 6 h25_6.txt PREFIX 235 17 220 12 1
```

Arguments: n, w, start file, output prefix, seconds, seed offset 17, sample size 220, accept a candidate with two conflicts with probability 12%, with three conflicts with probability 1%. The program keeps a valid code at all times. Each iteration first adds every word that has become free (no current word at distance 2, not tabu); then it samples up to 220 candidates (880 after 20000 iterations without improvement), each a current word with one 1 moved to a 0 position, and takes one with the fewest current words at distance 2 (ties at random). A candidate with one such word is always accepted, with two or three only with the probabilities above: those words are removed and made tabu for 20 to 119 iterations, and the candidate is inserted. After 100000 iterations without improvement and no accepted move, 3 to 12 random words are removed. Every new largest size is written to PREFIX.best.txt.

The run reached 7891 words at iteration 1696699 and found nothing larger before its time limit (log: `logs/original-run.log`; its first line names the start file inside the search workspace).

Replay (what `rebuild.sh` does):

```sh
python3 how-we-built-it/parse_hfile.py a25.4.6.7800H 25 6 start.txt
g++ -O2 -std=c++17 -o walk how-we-built-it/walk_d4_guided_replay.cpp
./walk 25 6 start.txt walk 1696699 17 1796129326 220 12 1
cmp walk.best.txt object/A-25-4-6-7891words.txt
```

The original programs seed their random generator with the start second of the run (`time(0)`) and stop on a wall-clock limit, and they did not print the seed. The replay programs (`*_replay.cpp`) are the original sources with exactly these changes (the `*.replay.diff` files are the complete diffs): the start second is an argument, the run stops after a given number of iterations instead of a number of seconds, OpenMP is removed (every original run used one thread) and timing fields are dropped from the log lines. The start seconds were recovered by replaying the start of each run for every second in a window around its recorded start (from file times and the logged run times) and keeping the one second that reproduced the first improvement of the original log at the same iteration; the full replays then reproduce every improvement line of the original logs (sizes, iterations and move counters) and the output files byte for byte. The original logs are in `logs/`. For this run the start second is 1796129326 (2026-12-01T12:48:46Z); the generator seed is 17 + 1796129326 modulo 2^32, as in the original source. The replay takes about the original run time (231 s on the machine that ran it). The results depend only on integer arithmetic and std::mt19937, so the compiler and optimization flags do not matter (the original was compiled with GCC and OpenMP).
