# Commands

Three stages; each stage's output is the next stage's start. All programs in this folder are the contributor's own.

## Stage 1: a partition product, 16527 words

`construct_product22_8.py` builds a product code from partitions of weight classes (the construction of [BSSS] and Brouwer & Etzion behind the table's label p): length 22 = 10 + 12, left weights 0, 2, 4, 6, 8. For each term (left weight w1, right weight 8 - w1) the classes of a partition of the weight-w1 words of length 10 and of the weight-(8 - w1) words of length 12 are sorted (largest first, ties by smallest word), class k on the left is paired with class k on the right, and every word of a left class is joined with every word of the paired right class. Partitions used (Brouwer's partition files, https://aeb.win.tue.nl/codes/partitions/, and round-robin 1-factorizations):

| term | left (length 10) | right (length 12) | words |
|---|---|---|---|
| 0 + 8 | the empty word | complements of part12.4/ag.pk (sha256 8866dfb4405c83e111a81f013e184702c2820db4592e2561ddfd19c299c870a8) | 51 |
| 2 + 6 | a round-robin 1-factorization of K10 | part12.6/j.pk (sha256 ddffecfc1b17701e828e38a79917bfa49ae29ee2d1f41a1cb17f71f01f3bd399) | 4620 |
| 4 + 4 | part10.4/a.pk (sha256 7f03c2165a2202475b924ad2b70b0ce20e27abcf2e5add4d447cb88d0e9abf0f) | part12.4/ap.pk (sha256 83a70203a57ca5f65427add4db8b1eda32c4ab9eef4f4c21285ca99787246d60) | 10591 |
| 6 + 2 | complements of part10.4/d.pk (sha256 4227c31bf6797d51f0b84ba3f9bd1e5d1e12d164879e7fa21e10603e61ae1aeb) | a round-robin 1-factorization of K12 | 1260 |
| 8 + 0 | complements of the K10 1-factorization | the empty word | 5 |

The `.pk` files give the class of each weight-w word of length n as one character, words in increasing order of their value as a binary number (bit i = position i). The output (16527 words, sha256 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff) is byte for byte the file the stage-2 search read. The original run (2026-11-30, `python3 construct_scan_product.py 22 8 p22_8_exact.txt`, log `logs/stage1-original-run.log`) chose the split and the partition variants by scanning the available partitions; `original/construct_scan_product.py` and `original/scan_alllib_products.py` are those scripts. They took the 1-factorization builder and a `.pk` reader from Casey Lee Race's repository https://github.com/Calera-Labs/bt011-constant-weight-codes and read part12.4/ag.pk and part12.6/j.pk from that repository's copy of Brouwer's 2010 partition archive (byte-identical to the files Brouwer hosts); none of that repository's code is in this package. `construct_product22_8.py` takes the recorded choice directly, reads the partition files that `rebuild.sh` downloads from Brouwer's site and builds the 1-factorizations itself.

## Stage 2: fixed-size search, 16527 -> 16529

`fixedsize_d4otf.cpp`, run by a batch script (`original/fixedsize_batch.py`, one thread, at most 300 s per cell; this cell was the first of its batch, `logs/stage2-batch.log`). Original command (2026-12-01): `fixedsize_d4otf 22 8 p22_8_exact.txt OUT 16529 300 1 SEEDBASE 0 100000 3` with SEEDBASE = 1000 + (the batch script's start second modulo 100000). The program reads the 16527 words (sorted), adds random words up to 16529, and then repeatedly removes a word that has conflicts (distance 2) and inserts a non-selected, non-tabu word with the fewest conflicts with the selection (with probability 3/100 one or two more), with tabu lists, perturbations and restores, until no conflict is left; it writes the words in increasing order. It succeeded at iteration 84294, 7.40 s into the run (`logs/stage2-original-run.log`); that file (sha256 0e345e0f131cff294f2a030318a4a92cdd9cf6b0408e10410b8cef9ff0ab7aad) is the start of stage 3.

## Stage 3: fixed-size search, 16529 -> 16545

The same program, run by another batch script (`original/controller_r4.py`, one thread, at most 900 s per cell; `logs/stage3-batch.log`). Original command (2026-12-04): `fixedsize_d4otf 22 8 cw-22-4-8.txt OUT 16545 900 1 SEEDBASE 0 100000 3` with SEEDBASE = 730000 + 4 * 911 + (the batch script's start second for this cell modulo 1000). It succeeded at iteration 329047, 17.22 s into the run (`logs/stage3-original-run.log`), and wrote the words in increasing order: that file is the object.

## Replay

```sh
PARTITIONS_DIR=partitions python3 how-we-built-it/construct_product22_8.py prod22_8.txt
g++ -O2 -std=c++17 -o fs how-we-built-it/fixedsize_d4otf_replay.cpp
./fs 22 8 prod22_8.txt s2.txt 16529 84294 1 55269 0 100000 3 1796154269
./fs 22 8 s2.txt out.txt 16545 329047 1 733865 0 100000 3 1796376222
cmp out.txt object/A-22-4-8-16545words.txt
```

The original program seeds its random generator with SEEDBASE + 0x9e3779b9 + the start second of the run (`time(0)`, modulo 2^32) and stops on a wall-clock limit, and it did not print the seed. The replay program (`fixedsize_d4otf_replay.cpp`) is the original source with exactly these changes (`fixedsize_d4otf.replay.diff` is the complete diff): the start second is an argument, the run stops after a given number of iterations instead of a number of seconds, OpenMP is removed (both original runs used one thread) and timing fields are dropped from the log lines. The start seconds were recovered by replaying the start of each run for every second in a window around its recorded start (batch script second from 30 to 40 s before to 30 to 40 s after the logged start, program second equal to it or one later) and keeping the pair that reproduced the first logged improvements at the same iterations; in each window exactly one pair did. Stage 2: batch script second and program second 1796154269 (2026-12-01T19:44:29Z), SEEDBASE 55269. Stage 3: batch script second 1796376221, SEEDBASE 733865, program second 1796376222 (2026-12-04T09:23:42Z). Only the sum SEEDBASE + start second matters, so for example (55268, 1796154270) gives the same seed as the stage-2 pair. The full replays reproduce every improvement line and the success line of both original logs (and, for stage 3, its final counters) and the stage outputs byte for byte; `rebuild.sh` checks each stage's output against its recorded sha256 and the object byte for byte.

Run times: stage 2 succeeded 7.40 s and stage 3 17.22 s into their original runs. One full replay took 15 s from start to end (GCC 14.2 on Linux x86-64, one core; verify-it-yourself/RECEIPTS.md). The program includes `<bits/stdc++.h>`, a header of GCC's standard library, so the replay needs g++; it was checked with GCC 14.2 on Linux x86-64.
