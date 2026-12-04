# Commands

Three stages; each stage's output is the next stage's start. All programs are the contributor's own.

## Stage 1: a partition product, 8338 words

`construct_product.py` (with `partitions_lib.py`) builds a product code from partitions of weight classes (the construction of [BSSS] and Brouwer & Etzion behind the table's label p): length 22 = 10 + 12, left weights 1, 3, 5, 7. For each term (left weight w1, right weight 7 - w1) the classes of a partition of the weight-w1 words of length 10 and of the weight-(7 - w1) words of length 12 are paired largest with largest, and every word of a left class is joined with every word of the paired right class. Partitions used (Brouwer's partition files, https://aeb.win.tue.nl/codes/partitions/):

| term | left (length 10) | right (length 12) | words |
|---|---|---|---|
| 1 + 6 | the 10 singletons | part12.6/e.pk (sha256 20b5cdc516cd380f4487e2b40dd54c50a72a11da4700e88951bac86b7c3ef4ae) | 924 |
| 3 + 4 | part10.3/a.pk (sha256 3cd5c57010157ee5a4a09082586f1fa7ea03a2471e9ba8a1a316531a9dd2d166) | part12.4/by.pk (sha256 a370052d089efc2748fd3821e85cf19d7ce224fe2619184b67cdd45814e396e1) | 5889 |
| 5 + 2 | part10.5/a.pk (sha256 c3a387c619dcebba85ee6b65b8a9625c93268bbd08cde4f278d58ab0d6a0a405) | a proper edge colouring of K12 | 1512 |
| 7 + 0 | complements of part10.3/a.pk | the empty word | 13 |

The `.pk` files give the class of each weight-w word of length n as one character, words in increasing order of their value as a binary number (bit i = position i). The output (8338 words, sha256 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0) is the file the stage-2 search read: the original search workspace's file has the same sha256. The original run selected the split and the partition variants with `analyze_products.product_bound_var(22,7)` (`logs/construct_small.log`); the package copy `construct_product.py` takes that recorded choice directly, and its only other changes are the folder of the partition files (an argument instead of a fixed path) and the import path; `original/` holds the original scripts.

## Stage 2: iterated local search, 8338 -> 8347

`ils_d4.cpp`, original command: `OMP_NUM_THREADS=1 ils_d4 22 7 prod22_7.txt PREFIX 1200 8`. Each iteration restarts from the incumbent (or, after 2000 iterations without improvement, from the start code with probability 1/4), removes 8 to 40 random words (four times as many with probability 1/100), and refills greedily: it scans all 170544 weight-7 words of length 22 in a shuffled order from a random point and adds every word at distance >= 4 from the current code. A result at least as large as the incumbent becomes the incumbent. It reached 8347 words at iteration 5773 (`logs/stage2-original-run.log`); that file (sha256 bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0) is the start of stage 3. `std::shuffle` is implemented differently by different C++ standard libraries, so this stage replays only with GCC's libstdc++.

## Stage 3: fixed-size search, 8347 -> 8348

`fixedsize_d4b.cpp`, original command (from `logs/stage3-batch.log`, the second run of that batch): `fixedsize_d4b 22 7 cw-22-4-7.txt OUT 8348 420 1 SEEDBASE 0 100000 3` with SEEDBASE = 1000 + (start second of the batch modulo 100000) + 17. The program reads the 8347 words (sorted), adds random words up to 8348, and then repeatedly removes a word that has conflicts (distance 2) and inserts a non-selected, non-tabu word with the fewest conflicts with the selection (with probability 3/100 one or two more), with tabu lists, perturbations and restores, until no conflict is left; it writes the words in increasing order. It succeeded at iteration 9402 (`logs/stage3-original-run.log`).

## Replay

```sh
PARTITIONS_DIR=partitions python3 how-we-built-it/construct_product.py prod22_7.txt
g++ -O2 -std=c++17 -o ils how-we-built-it/ils_d4_replay.cpp
g++ -O2 -std=c++17 -o fs how-we-built-it/fixedsize_d4b_replay.cpp
./ils 22 7 prod22_7.txt ils 5773 1795845506 8
./fs 22 7 ils.best.txt out.txt 8348 100000000 1 52712 0 100000 3 1796151698
cmp out.txt object/A-22-4-7-8348words.txt
```

The original programs seed their random generator with the start second of the run (`time(0)`) and stop on a wall-clock limit, and they did not print the seed. The replay programs (`*_replay.cpp`) are the original sources with exactly these changes (the `*.replay.diff` files are the complete diffs): the start second is an argument, the run stops after a given number of iterations instead of a number of seconds, OpenMP is removed (every original run used one thread) and timing fields are dropped from the log lines. The start seconds were recovered by replaying the start of each run for every second in a window around its recorded start (from file times and the logged run times) and keeping the one second that reproduced the first improvement of the original log at the same iteration; the full replays then reproduce every improvement line of the original logs (sizes, iterations and move counters) and the output files byte for byte. The original logs are in `logs/`. Stage 2: start second 1795845506 (2026-11-28T05:58:26Z), generator seed 1234567 + start second. Stage 3: the generator seed is SEEDBASE + 0x9e3779b9 + start second (modulo 2^32); seedbase 52712 with start second 1796151698 (2026-12-01T19:01:38Z) is the pair consistent with the batch log's times, and the pairs (52711, 1796151699) and (52713, 1796151697) give the same seed. `rebuild.sh` checks the stage outputs against the recorded sha256 values and the object byte for byte. Stage 2 takes about 80 s and stage 3 about 2 s on the machine that ran them.
