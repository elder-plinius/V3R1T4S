# Commands

The object was built in three stages from the 8817-word code of Warren Smith that the table hosts for this cell: an orbit search (`orb2.cpp`), a ruin-and-recreate run (`rr.cpp`) on its output, and a second ruin-and-recreate run on that output. `rebuild.sh` replays all three from the hosted file.

## Start code

https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H (label Smi in the table: Warren Smith), fetched 2026-12-24T03:42:37Z: HTTP status 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 70545, sha256 e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df. Its first line is `$BASE=16`, then 8817 hexadecimal numbers, one per line. The file carries no licence statement, so it is not copied into this package; `rebuild.sh` downloads it (or takes a local copy as its first argument) and checks that sha256.

`hex_to_rows.py` (our own, Python 3 standard library) writes each number as its 25-digit binary expansion, padded on the left, in the same order: `python3 hex_to_rows.py a25.6.11.8817H 25 start-8817.txt`. The result (sha256 21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e, 8817 lines) is byte for byte the start file of the original run of stage 1. Character i of a line is then the coefficient of 2^(24-i) of the hosted number; both programs read character i as coordinate i.

## The group, and why this one

Point (g, j) is coordinate 5g + j (g = block 0..4, j = place 0..4, both mod 5). T: (g, j) -> (g, j + 1), L: (g, j) -> (g, j + g), Q: (g, j) -> (g, j + g^2), B: (g, j) -> (g + 1, j); G = <T, L, Q, B> has order 625. `structure.py` (ours, Python 3 standard library) counts, for the start code, the words whose whole orbit under a map or group lies in the code, and scans all 3125 per-block shifts (g, j) -> (g, j + s_g): `python3 structure.py start-8817.txt 25`. Its output is `logs/structure-of-start-code.txt`:

```
code start-8817.txt: 8817 words, n = 25
<T>	order 5	words in full orbits 8085
<L>	order 5	words in full orbits 8030
<Q>	order 5	words in full orbits 6740
<B>	order 5	words in full orbits 5165
<T,L>	order 25	words in full orbits 7350
<T,L,Q>	order 125	words in full orbits 5375
<T,B,L>	order 125	words in full orbits 3500
<T,L,Q,B>	order 625	words in full orbits 1875
non-trivial quadratic shifts: 124, keeping 7623 to 8461 words
other shifts: 3000, keeping at most 242 words
```

So the start code is close to invariant under each of T and L and under the per-block shifts by a polynomial of degree at most 2 in g (the group <T, L, Q> of order 125), and much less so under the other shifts. The orbit search used G = <T, L, Q, B>, the largest of these groups (its 3 full orbits in the start code are 1875 words). Five other groups (<T, L, Q>, <T, B, L>, <T, L, M2>, <T, L, Rj>, <T, L>) were searched side by side; see HOW_WE_FOUND_IT.md.

## Stage 1: orbit search, 8125 words invariant under G

`orb2.cpp` (C++17, standard library and threads, with `cwlib64.hpp`; sha256 7d284e7f5dcd7de61bfec49c411c15585f45a6950ab1f3c5ae3b5406b412c41d and 1ba5a5c4c8b410889573f28ca5ea1c97541269ad0167fa3c07acc122a4e5125b) lists the orbits of weight-11 words under G, keeps as vertices the orbits of full size 625 whose words are pairwise at distance at least 6, and joins two vertices when some pair of their words is closer than 6 (tested from one representative against the other orbit). A code invariant under G is an independent set of this graph, plus short orbits that fit. Each thread t runs an iterated local search for a maximum independent set (the same search as in `rr.cpp`, after D. V. Andrade, M. G. C. Resende and R. F. Werneck) with its own random generator std::mt19937_64(S * 1000003 + t), in chunks of C perturbations up to I in all; with `--start both` the even threads start from the incumbent (the full orbits contained in the start code) and the odd threads from the empty set. Each thread writes `<prefix>.t<t>.txt` whenever it beats its own best size; threads share no random state, so each thread's file depends only on the arguments, the start file and the thread count. `cwlib64.hpp` is `cwlib.hpp` with 64-bit offsets in the graph's adjacency arrays (needed for a larger cell); nothing else differs.

```sh
c++ -O2 -std=c++17 -pthread -o orb2 how-we-built-it/orb2.cpp
./orb2 25 6 11 T,L,Q,B start-8817.txt g625 --seed 1001 --iters 200000 --chunk 20000 --threads 3 --start both
```

The orbits: 7176 in all; 7122 of size 625, of which 4830 are self-compatible; 6 of size 25 and 48 of size 125, none self-compatible. The graph has 4830 vertices and 6145610 edges. The incumbent is 3 full orbits (1875 words). Thread 0 (from the incumbent) found 13 orbits in its first chunk, 8125 words, and nothing larger in the other nine chunks; its file `g625.t0.txt` (sha256 df44f531e3afd73e6a908bd39a03e2cc9e98314c2e3b8f71b0099ae488225f1f, first line `# orb2 25 6 11 T,L,Q,B <start> <out> --seed 1001 --iters 200000 --chunk 20000 --threads 3 --start both | thread 0 start smith chunk 0 orbits 13 shortwords 0 M=8125`) is the input of stage 2. It contains none of the 3 incumbent orbits and no word of the start code. Threads 1 (from the empty set) and 2 (from the incumbent) also reached 13 orbits; their files are not used. `logs/original-orb2-run.log` is the output of the original run (Linux x86-64, g++ 14.2.0, compiled with -O3; the rebuild compiles with -O2 and reproduces the same file).

## Stage 2: fill, then ruin and recreate, 8125 to 8806 to 8847 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`; sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b, the same files, byte for byte, as in the packages of pull requests #1460, #1517, #1544, #1545, #1546 and #1547 of this repository). Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--fmin F] [--fmax F] [--work W] [--ruin KIND] [--no-fill]` (all options in the source). Words of weight 11 are at distance at least 6 exactly when they share at most 8 ones. The program reads the code and sorts it. Fill (on by default): it lists every weight-11 word at distance at least 6 from all code words (all C(25,11) = 4457400 words are tested) and adds an independent set of them found by the same search (exact up to 64 words, otherwise the iterated local search with 10 times `--iters` iterations). Then each round:

1. ruin: removes a region of the code of between `--fmin` 0.5% and `--fmax` 3% of its words (the cap 2x10^7 divided by 5160, the number of weight-11 words closer than 6 to a given word, is 3875 words, above 3% of the code, so it does not bind here). The kind is drawn at random each round (`--ruin mix`, the default): either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern (the first of up to 400 draws whose size lies in the range; when none does, the draw closest to it, cut to the upper limit), or the code words sharing the most ones with a random code word.
2. recreate: every weight-11 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. When the region has at most 64 candidate words, an exact branch-and-bound search for a maximum independent set solves it (cwlib.hpp, `max_independent`); otherwise an iterated local search for a maximum independent set starts from the removed words and runs 50000 iterations (`--iters 50000`; it stops earlier only if every candidate word is in the solution): (1,2)-swaps, forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls below it, after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. replaces the region by the best set found when that set is not smaller.

The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options (no file paths), the round and the size. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 25 6 11 g625.t0.txt rr-out.txt --seed 5101 --rounds 1310 --iters 50000 --fmin 0.005 --fmax 0.03
```

| step | words | IMPROVE lines (round: words) | sha256 of the output file |
|---|---|---|---|
| fill | 8125 -> 8806 (28400 free words, 681 added) | 0: 8806 | |
| rounds 1 to 1310 | 8806 -> 8847 | 1: 8808, 4: 8809, 11: 8811, 12: 8814, 15: 8815, 25: 8816, 31: 8817, 42: 8818, 43: 8819, 46: 8820, 66: 8821, 97: 8822, 115: 8823, 140: 8824, 153: 8825, 181: 8826, 222: 8827, 262: 8828, 312: 8829, 323: 8830, 345: 8831, 405: 8832, 444: 8833, 571: 8834, 628: 8835, 785: 8836, 790: 8837, 892: 8838, 1014: 8839, 1133: 8840, 1172: 8841, 1174: 8842, 1219: 8843, 1227: 8844, 1241: 8845, 1281: 8846, 1310: 8847 | d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0 |

The output file of stage 2 (first line `# rr 25 6 11 <code> <out> --seed 5101 --rounds 1310 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1310 M=8847`) is the input of stage 3; it is the object of pull request #1545.

The original run of stage 2 had `--rounds 1500`; it reached 8847 words in round 1310 and its output file then held that code (first line `# rr 25 6 11 <code> <out> --seed 5101 --rounds 1500 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1310 M=8847`, sha256 8d888fbce0b7f7723f9cfb94af19fc60b041309a5878cd15c0d4b30439c90740). `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 1310` makes the same rounds as the original run up to that round, and its output file differs from the original output file only in the number after `--rounds` in the header. The program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it. `logs/original-rr-seed5101-run.log` is the output of the original run of stage 2, copied after the run ended (its last line is the RESULT line after round 1500). Those runs were made on Linux x86-64 (g++ 14.2.0, compiled with -O3 -mpopcnt). The original logs record no run times.

## Stage 3: ruin and recreate again, 8847 to 8867 words

The same program, the same settings and a new random seed, on the output file of stage 2 (the original run read the original output file of stage 2, which holds the same words; the program ignores the header line and sorts the code):

```sh
./rr 25 6 11 rr-out.txt rr3-out.txt --seed 7101 --rounds 12654 --iters 50000 --fmin 0.005 --fmax 0.03
```

| step | words | IMPROVE lines (round: words) | sha256 of the output file |
|---|---|---|---|
| fill | 8847 -> 8847 (0 free words) | | |
| rounds 1 to 12654 | 8847 -> 8867 | 79: 8848, 95: 8849, 158: 8850, 777: 8851, 843: 8852, 935: 8853, 1213: 8854, 1902: 8855, 3233: 8856, 3555: 8857, 3606: 8858, 4009: 8859, 4032: 8860, 4509: 8861, 5543: 8862, 5612: 8863, 7212: 8864, 7512: 8865, 10877: 8866, 12654: 8867 | a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79 |

The output file of stage 3 is the object, byte for byte (first line `# rr 25 6 11 <code> <out> --seed 7101 --rounds 12654 --iters 50000 --fmin 0.005 --fmax 0.03 | round 12654 M=8867`).

The original run of stage 3 had `--rounds 20000`; it reached 8867 words in round 12654, found nothing larger through round 20000 and ended there; its output file holds that code (first line `# rr 25 6 11 <code> <out> --seed 7101 --rounds 20000 --iters 50000 --fmin 0.005 --fmax 0.03 | round 12654 M=8867`, sha256 562dabbeca0faaff56e97b9578a693c6896246ac15942586fb2a185f26a7cf30). As for stage 2, the rebuild's `--rounds 12654` changes only the number in the header. `logs/original-rr-seed7101-run.log` is the full output of the original run of stage 3, copied after the run ended (its last line is the RESULT line after round 20000); the lines after round 12654 are not part of the rebuild. That run was made on the same machine and build as stages 1 and 2.

## The rebuild (stages 1, 2 and 3)

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), downloads the hosted file (or copies the file given as its argument), checks its sha256, writes it as 0/1 rows with `hex_to_rows.py` and checks the sha256 of that file, compiles `orb2.cpp` and `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs the three commands above in a temporary folder, after each stage prints the time and the shell's `times` and checks the sha256 of that stage's output file against the values above, and compares rr3-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on Linux x86-64 (g++ 14.2.0, Python 3.13.5) at nice 12 confined to one processor core (`taskset -c`), on a machine busy with other work: it started at 2026-12-24T03:37:08Z and finished at 2026-12-24T07:44:48Z (UTC; 4 hours 7 minutes of wall time, of which 39 minutes 3 seconds with the run paused by a temperature hold on the machine); its last `times` line gives 208m32.560000s user and 0m0.490000s system CPU for the programs and the compiler, 12513.0 CPU seconds; its last lines are `equals the object, byte for byte` and `PASS`. Its stage 1 lines are the lines of logs/original-orb2-run.log, in a different order of the threads, every `start M`, `fill`, `IMPROVE` and `round` line of its stage 2 equals the corresponding line of logs/original-rr-seed5101-run.log up to round 1310, and every such line of its stage 3 equals the corresponding line of logs/original-rr-seed7101-run.log up to round 12654.
