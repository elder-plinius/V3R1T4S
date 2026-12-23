# Commands

The object was built in two stages from the 13887-word code of Warren Smith that the table hosts for this cell: an orbit search (`orb.cpp`) and a ruin-and-recreate run (`rr.cpp`) on its output. `rebuild.sh` replays both from the hosted file.

## Start code

https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H (label Smi in the table: Warren Smith), fetched 2026-12-23T10:01:25Z: HTTP status 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 111105, sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422. Its first line is `$BASE=16`, then 13887 hexadecimal numbers, one per line. The file carries no licence statement, so it is not copied into this package; `rebuild.sh` downloads it (or takes a local copy as its first argument) and checks that sha256.

`hex_to_rows.py` (our own, Python 3 standard library) writes each number as its 26-digit binary expansion, padded on the left, in the same order: `python3 hex_to_rows.py a26.6.11.13887H 26 start-13887.txt`. The result (sha256 e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33, 13887 lines) is byte for byte the start file of the original run of stage 1. Character i of a line is then the coefficient of 2^(25-i) of the hosted number; both programs read character i as coordinate i.

## The group, and why this one

Coordinate 0 is fixed; point (g, j) is coordinate 1 + 5g + j (g = block 0..4, j = place 0..4, both mod 5). T: (g, j) -> (g, j + 1), L: (g, j) -> (g, j + g), Q: (g, j) -> (g, j + g^2), B: (g, j) -> (g + 1, j); G = <T, L, Q, B> has order 625. `structure.py` (ours, Python 3 standard library) counts, for the start code, the words whose whole orbit under a map or group lies in the code, and scans all 3125 per-block shifts (g, j) -> (g, j + s_g): `python3 structure.py start-13887.txt 26`. Its output is `logs/structure-of-start-code.txt`:

```
code start-13887.txt: 13887 words, n = 26
<T>	order 5	words in full orbits 13615
<L>	order 5	words in full orbits 13325
<Q>	order 5	words in full orbits 13005
<B>	order 5	words in full orbits 12985
<T,L>	order 25	words in full orbits 12900
<T,L,Q>	order 125	words in full orbits 11250
<T,B,L>	order 125	words in full orbits 10875
<T,L,Q,B>	order 625	words in full orbits 9375
non-trivial quadratic shifts: 124, keeping 13102 to 13750 words
other shifts: 3000, keeping at most 258 words
```

So the start code is close to invariant under each of T and L and under the per-block shifts by a polynomial of degree at most 2 in g (the group <T, L, Q> of order 125), and much less so under the other shifts. The orbit search used G = <T, L, Q, B>, the largest of these groups (its 15 full orbits in the start code are 9375 words). Three other groups (<T, L, Q>, <T, B, L>, <T, L>) were searched side by side; see HOW_WE_FOUND_IT.md.

## Stage 1: orbit search, 13135 words invariant under G

`orb.cpp` (C++17, standard library and threads, with `cwlib.hpp`; sha256 9af4161a893b872c5b16ed85df49e88ef0f0919963122431b9b3296d6018d16d and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b) is written for n = 26, d = 6, w = 11. It lists the orbits of weight-11 words under G, keeps as vertices the orbits of full size 625 whose words are pairwise at distance at least 6, and joins two vertices when some pair of their words is closer than 6 (tested from one representative against the other orbit). A code invariant under G is an independent set of this graph, plus short orbits that fit. Each thread t runs an iterated local search for a maximum independent set (the same search as in `rr.cpp`, after D. V. Andrade, M. G. C. Resende and R. F. Werneck) with its own random generator std::mt19937_64(S * 1000003 + t), from the incumbent (the full orbits contained in the start code), in chunks of C perturbations up to I in all, each chunk continuing from the previous chunk's best. The output file is rewritten whenever a thread beats the best size seen, with a `#` header line holding the options (no file paths), the chunk and the size; it holds all words of the chosen orbits plus the self-compatible short orbits that fit, added greedily in orbit order. With one thread the run depends only on the arguments and the start file.

```sh
c++ -O2 -std=c++17 -pthread -o orb how-we-built-it/orb.cpp
./orb T,L,Q,B start-13887.txt orb-out.txt --seed 11 --iters 200000 --chunk 200000 --threads 1
```

The orbits: 12464 in all; 12338 of size 625, of which 7820 are self-compatible; 2 of size 5 (both self-compatible), 6 of size 25 (none) and 118 of size 125 (10 self-compatible). The graph has 7820 vertices and 11310700 edges. The incumbent is 15 full orbits (9375 words), 9385 words with the 10 words of the two orbits of size 5. The first chunk found 21 orbits: with the same 10 words, 13135 words. The output file (sha256 21023fd0370341792ec38b70e4b0245bb7ebc9ade1160eafb7e1af77f6d15938, first line `# orb T,L,Q,B <start> <out> --seed 11 --iters 200000 --chunk 200000 --threads 1 | thread 0 chunk 0 orbits 21 shortwords 10 M=13135`) is the input of stage 2. 13097 of its words are words of the start code.

The original run of stage 1 had `--iters 100000000` (up to 500 chunks of 200000). It found the 21 orbits in chunk 0 and nothing larger in chunk 1; its output file was written in chunk 0 and not again (first line `# orb T,L,Q,B <start> <out> --seed 11 --iters 100000000 --chunk 200000 --threads 1 | thread 0 chunk 0 orbits 21 shortwords 10 M=13135`, sha256 0511bc0c8d7933b7130db19551ad81218ccba3119528f0d5f859a57643f0cad2), and the run was then stopped. `--iters` only bounds the loop over chunks and is written into the header line (orb.cpp, `main`), so a run with `--iters 200000` makes the same first chunk, and its output file differs from the original only in the number after `--iters` in the header. `logs/original-orb-run.log` is the output of the original run (Linux x86-64, g++ 14.2.0; its compile options were not recorded; the rebuild's -O2 build reproduces the same words).

## Stage 2: fill, then ruin and recreate, 13135 to 13854 to 13926 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`; sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b, the same files, byte for byte, as in the packages of pull requests #1460, #1517 and #1544 of this repository). Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--fmin F] [--fmax F] [--work W] [--ruin KIND] [--no-fill]` (all options in the source). Words of weight 11 are at distance at least 6 exactly when they share at most 8 ones. The program reads the code and sorts it. Fill (on by default): it lists every weight-11 word at distance at least 6 from all code words (all C(26,11) = 7726160 words are tested) and adds an independent set of them found by the same search (exact up to 64 words, otherwise the iterated local search with 10 times `--iters` iterations). Then each round:

1. ruin: removes a region of the code of between `--fmin` 0.5% and `--fmax` 3% of its words (the cap 2x10^7 divided by 5941, the number of weight-11 words closer than 6 to a given word, is 3366 words, above 3% of the code, so it does not bind here). The kind is drawn at random each round (`--ruin mix`, the default): either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern (the first of up to 400 draws whose size lies in the range; when none does, the draw closest to it, cut to the upper limit), or the code words sharing the most ones with a random code word.
2. recreate: every weight-11 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. When the region has at most 64 candidate words, an exact branch-and-bound search for a maximum independent set solves it (cwlib.hpp, `max_independent`); otherwise an iterated local search for a maximum independent set starts from the removed words and runs 50000 iterations (`--iters 50000`; it stops earlier only if every candidate word is in the solution): (1,2)-swaps, forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls 2 or more below it (with probability 1/2 when it is 1 below, and always when the undo log passes 200000 entries or the search ends), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. replaces the region by the best set found when that set is not smaller.

The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options (no file paths), the round and the size. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 26 6 11 orb-out.txt rr-out.txt --seed 202 --rounds 16067 --iters 50000 --fmin 0.005 --fmax 0.03
```

| step | words | IMPROVE lines (round: words) | sha256 of the output file |
|---|---|---|---|
| fill | 13135 -> 13854 (13750 free words, 719 added) | 0: 13854 | |
| rounds 1 to 16067 | 13854 -> 13926 | 19: 13857, 31: 13861, 45: 13863, 49: 13875, 61: 13877, 78: 13878, 85: 13879, 93: 13889, 110: 13893, 115: 13894, 136: 13895, 170: 13896, 182: 13897, 241: 13898, 367: 13899, 369: 13900, 396: 13901, 434: 13902, 456: 13904, 462: 13905, 549: 13906, 611: 13907, 783: 13908, 889: 13909, 944: 13910, 1088: 13911, 1311: 13912, 1362: 13913, 1960: 13914, 2480: 13915, 3114: 13916, 3208: 13917, 3283: 13918, 3927: 13919, 4045: 13920, 5566: 13921, 6571: 13922, 7431: 13923, 8842: 13924, 9484: 13925, 16067: 13926 | 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4 |

The output file of stage 2 is the object, byte for byte (first line `# rr 26 6 11 <code> <out> --seed 202 --rounds 16067 --iters 50000 --fmin 0.005 --fmax 0.03 | round 16067 M=13926`).

The original run of stage 2 had `--rounds 20000` and read the original output file of stage 1; it reached 13926 words in round 16067, found nothing larger in the remaining rounds and ended after round 20000 (last line `RESULT start 13135 best 13926 rounds 20000`); its output file holds that code (first line `# rr 26 6 11 <code> <out> --seed 202 --rounds 20000 --iters 50000 --fmin 0.005 --fmax 0.03 | round 16067 M=13926`, sha256 09837dfb47d416a3729605b801b8e7a2e56b98c5adeccad6c925f50f6abfcb8d). `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 16067` makes the same rounds as the original run up to that round, and its output file differs from the original output file only in the number after `--rounds` in the header. The program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it, so input files that differ only in the header start the same run. `logs/original-rr-seed202-run.log` is the output of the original run of stage 2, copied after the run ended (its last line is the RESULT line after round 20000). That run was made on Linux x86-64 (g++ 14.2.0; its compile options were not recorded). The original logs record no run times.

## The rebuild (stages 1 and 2)

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), downloads the hosted file (or copies the file given as its argument), checks its sha256, writes it as 0/1 rows with `hex_to_rows.py` and checks the sha256 of that file, compiles `orb.cpp` and `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs the two commands above in a temporary folder, after each stage prints the time and the shell's `times` and checks the sha256 of that stage's output file against the values above, and compares rr-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on Linux x86-64 (g++ 14.2.0, Python 3.13.5) at nice 12: it started at 2026-12-23T09:55:15Z and finished at 2026-12-23T15:55:53Z (UTC; 6 hours 0 minutes of wall time); its last `times` line gives 282m25.870000s user and 0m2.190000s system CPU for the programs and the compiler, 16948.1 CPU seconds; its last lines are `equals the object, byte for byte` and `PASS`. Its stage 1 lines equal the lines of logs/original-orb-run.log up to the end of chunk 0, and every `start M`, `fill`, `IMPROVE` and `round` line of its stage 2 equals the corresponding line of logs/original-rr-seed202-run.log up to round 16067.
