# Commands

## Programs

- `chainarw.cpp` (C++17, with the shared header `cwlib.hpp`): `chainarw n w seedfile outprefix rounds batchiters seed [drop dropevery lossallow]`. It builds the graph whose vertices are all C(25,6) = 177100 weight-6 words of length 25, with an edge between two words at distance 2 (sharing 5 ones; each word has 6 x 19 = 114 neighbours), so that an independent set is a code of minimum distance 4. Starting from the words of the seed file, it runs `rounds` rounds. In each round it takes the current code, removes `drop` words chosen at random when the round number is a multiple of `dropevery`, and runs `batchiters` iterations of the iterated local search for a maximum independent set of `cwlib.hpp` (the `ILS` class: insertion of free vertices and (1,2)-swaps, in the manner of Andrade, Resende and Werneck; each iteration force-inserts one vertex, with probability 1/16 two to four, chosen as the oldest of four random vertices outside the set, then runs the local search, keeping a set at least as large as the best of the round and undoing a smaller one when it is two or more below, otherwise with probability 1/2). The round's result becomes the current code when it is at most `lossallow` words smaller. After each round it writes the current code to `outprefix.cur`, and to `outprefix.best` when the current code is larger than every earlier one (the seed file's size included); after the last round it writes the current code to `outprefix.final`. Each file is the code, sorted, as one 0/1 row per word after a one-line `#` header naming the command. All random choices come from one `std::mt19937_64` seeded with `seed`; the program reads no clock and runs one thread. It caches the adjacency table in the file /work/data/adj_25_6.bin when a folder /work/data exists (a path of the machine the search ran on); the cache only stores what the program otherwise computes.
- `merge2.py n w codeA codeB [out]` (Python 3, standard library): an exact maximum independent set in the union of two valid codes. The common words conflict with no word of either code, and the words of A not in B conflict only with words of B not in A, so the conflict graph on the exclusive words is bipartite; a maximum matching (Hopcroft-Karp, deterministic order) gives a minimum vertex cover by Koenig's theorem, and the union minus that cover is a maximum code inside the union. It writes the result, sorted, with the header `# rebuild: python3 src/merge2.py` followed by its arguments, ` | exact bipartite merge alpha=` and the size.

`cwlib.hpp` is the shared header of this contributor's earlier constant-weight programs, byte for byte the `cwlib.hpp` of the package of pull request #1448 (sha256 fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b).

## The four steps

All commands ran from one folder `work/` that held `src/` (the programs), `run/` and `cells/`, with the start codes in `../inputs/starts/` (in the original runs the two `chainarw` commands named the same files by absolute paths of that machine). The two start codes are:

- `../inputs/starts/table-cw-25-4-6-7954.txt`: the 7954-word code the table hosts for this cell, https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H (label Ali: Masoud Alipour), written there as hexadecimal numbers; decoded to 25-digit binary rows (each number's binary expansion, padded on the left), sorted (sha256 3a07b4c81e3e41a58d729533b6bdf4942b7b693186a7bad7407e7dad33572f4f). It is not copied into this package; rebuild.sh downloads and decodes it. The object of pull request #1394 has the same 7954 words.
- `../inputs/starts/own-cw-25-4-6-7891.txt`: our 7891-word code, the object of pull request #1348 (sha256 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d), included here as `start-own-7891words.txt`.

| step | command | output | what it printed (original run) |
|---|---|---|---|
| 1 | `src/chainarw 25 6 ../inputs/starts/own-cw-25-4-6-7891.txt run/grid25/b_100_3 12 100000 52 100 1 3` | `run/grid25/b_100_3.best`, a 7949-word code | `round 1 IMPROVE 7947`, `round 2 IMPROVE 7949`, `RESULT best 7949 final 7949 rounds 12` |
| 2 | `python3 src/merge2.py 25 6 ../inputs/starts/table-cw-25-4-6-7954.txt run/grid25/b_100_3.best run/m7955.tmp` | `run/m7955.tmp`, 7955 words | common 6496, exclusive 1458 and 1453, matching 1452, alpha 7955 |
| 3 | `src/chainarw 25 6 ../inputs/starts/table-cw-25-4-6-7954.txt run/test/ch25tabd 10 100000 33 100 1` | `run/test/ch25tabd.final`, a 7954-word code | every round 7954 words; `RESULT best 7954 final 7954 rounds 10` |
| 4 | `python3 src/merge2.py 25 6 run/m7955.tmp run/test/ch25tabd.final cells/cw-25-4-6.txt` | the object, 7956 words | common 7468, exclusive 487 and 486, matching 485, alpha 7956 |

Step 1 removes 100 random words at the start of every round and accepts a round that ends up to 3 words smaller; step 3 removes 100 words every round and accepts no loss, so it moves the table's code to another 7954-word code (each round ends at 7954 words again; its final code shares 7627 words with the object and differs from the table's code). The step-2 and step-4 lines are what merge2.py printed in the rebuild (the original runs' merge output was not kept; their output files are the ones rebuild.sh checks against).

The object is `cells/cw-25-4-6.txt`, the output of step 4; its first line is the header the program wrote: `# rebuild: python3 src/merge2.py 25 6 run/m7955.tmp run/test/ch25tabd.final cells/cw-25-4-6.txt | exact bipartite merge alpha=7956`.

The original runs were on Linux x86-64 (chainarw compiled with g++ -O3 -march=native) on 2026-12-13 (UTC); the logs of the two `chainarw` runs are `logs/original-step1-b_100_3.err` and `logs/original-step3-ch25tabd.err`. The original output files of steps 1 and 3 begin with header lines that name absolute paths of that machine, so rebuild.sh compares their words; the original files of steps 2 and 4 are compared whole.

## The rebuild

```sh
sh how-we-built-it/rebuild.sh            # downloads the table's 7954-word code with curl
sh how-we-built-it/rebuild.sh FILE       # or reads a local copy of it (or the object of #1394, the same words)
```

It decodes the table's code and checks its sha256 and that of the included 7891-word code, compiles `chainarw.cpp` with `-O2 -std=c++17`, recreates the folder layout above in a temporary folder, runs the four commands with the original arguments, checks the outputs of steps 1 to 3 against the original run's files by sha256, and compares the output of step 4 with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this rebuild.sh from a copy of this folder, on Linux x86-64 with g++ 13.3.0 at nice 5. Its last lines are `step 4 output equals the object, byte for byte` and `PASS`.
