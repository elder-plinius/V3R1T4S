# Commands

The object was built in three stages from the 4260-word code that the table hosts for this cell (A. E. Brouwer's shortening of his A(26,6,9) >= 5760 code): an orbit search (`orb3.cpp`), a ruin-and-recreate run (`rr.cpp`) on its output, and a second ruin-and-recreate run on that output. `rebuild.sh` replays all three from the hosted file.

## Start code

https://aeb.win.tue.nl/codes/cwc/d6/a25.6.9.4260H (label sb in the table), fetched 2026-12-24T03:42:39Z: HTTP status 200, Last-Modified Sun, 18 Apr 2010 16:21:55 GMT, Content-Length 34089, sha256 549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f. Its first line is `$BASE=16`, then 4260 hexadecimal numbers, one per line. The file carries no licence statement, so it is not copied into this package; `rebuild.sh` downloads it (or takes a local copy as its first argument) and checks that sha256.

`hex_to_rows.py` (our own, Python 3 standard library) writes each number as its 25-digit binary expansion, padded on the left, in the same order: `python3 hex_to_rows.py a25.6.9.4260H 25 start-4260.txt`. The result (sha256 31b93d0efe7beef7366c090729e2b5140f0f36a2a88d02613b8930ab9f5affc6, 4260 lines) is byte for byte the start file of the original run of stage 1. Character i of a line is then the coefficient of 2^(24-i) of the hosted number; both programs read character i as coordinate i.

### Its parent

The table's label sb means "shortened code (from code of length n+1 and weight w), using explicit inspection"; the cell names no parent. The parent is the table's A(26,6,9) >= 5760 code, https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5760H (fetched 2026-12-23T08:31:56Z: HTTP status 200, Last-Modified Sun, 18 Apr 2010 16:18:02 GMT, Content-Length 46089, sha256 47697f5b9adfb7da4225531499766738e0ff89a222e55e72504fd9880c85a457). `shorten.py` (ours, Python 3 standard library) keeps the words of a code of length 26 whose coefficient of 2^k is 0, deletes that bit and compares the result with a code of length 25:

```sh
python3 shorten.py a26.6.9.5760H a25.6.9.4260H 25
```

Its output (`logs/start-code-as-shortening.txt`) begins:

```
a26.6.9.5760H: 5760 words; 4260 with bit 2^25 equal to 0
a25.6.9.4260H: 4260 words
shortened code equals it as a set: True; in the same order: True
```

So the hosted 4260-word code is exactly the 5760-word code shortened at its leading bit (coordinate 0 of the 26), in the same order; no other bit gives more than 3768 words. The 5760 code was the table's A(26,6,9) entry from 2010 (both files have Last-Modified 2010-04-18) until 2026, when larger codes replaced it (5761, then 5986, 5997 and now 5998 words); the 4260 entry stayed. In the archived copies of the table at https://web.archive.org/web/20110414125540/http://www.win.tue.nl/~aeb/codes/Andw.html, https://web.archive.org/web/20120502083530/http://www.win.tue.nl/~aeb/codes/Andw.html and https://web.archive.org/web/20200527170020/https://www.win.tue.nl/~aeb/codes/Andw.html, the A(26,6,9) cell reads `<td class="nw"><a href="cwc/d6/a26.6.9.5760H">5760</a>-16122</td>` (no label; class nw is the page's light yellow background), and the 2012 copy's introduction says: "Unmarked lower bounds (for n ≤ 28) are taken from BSSS [...] For n ≤ 28, the lower bounds first given here are shown with a light yellow background." The 5760 code and its shortening are therefore A. E. Brouwer's own entries on his table.

## The group, and why this one

Point (g, j) is coordinate 5g + j (g = block 0..4, j = place 0..4, both mod 5). T: (g, j) -> (g, j + 1), B: (g, j) -> (g + 1, j); G = <T, B> is the group of the 25 translations (g, j) -> (g + a, j + b). `g25.txt` holds the two generators as the orbit program reads them, one per line as the 25 images of coordinates 0..24 (its first line is a comment naming them: in-block shift T and the shift by 5). `structure.py` (ours, Python 3 standard library) counts, for the start code, the words kept by a few maps and the words whose whole orbit under a group lies in the code: `python3 structure.py start-4260.txt`. Its output is `logs/structure-of-start-code.txt`:

```
code start-4260.txt: 4260 words, n = 25
T	keep 4230
B	keep 4206
L	keep 2430
Q	keep 0
M2	keep 2435
Rj	keep 2420
reversal	keep 4200
<T>	order 5	words in full orbits 4200
<B>	order 5	words in full orbits 4200
<T,B>	order 25	words in full orbits 4200
non-trivial translations: 24, keeping 4200 to 4230 words
```

So 4200 of the start code's 4260 words lie in 168 full orbits of G and the other 60 words are scattered; the maps (g, j) -> (g, j + g), (g, j + g^2), (g, 2j) and (g, -j) keep far fewer words. The start code is also close to invariant under some linear maps of the 5 x 5 grid read as the plane over the field with 5 elements; four other groups were searched side by side with G: two of these affine groups (orders 800 and 10), G with the reversal i -> 24 - i added (order 50), and <T> (order 5); see HOW_WE_FOUND_IT.md.

## Stage 1: orbit search, 4250 words invariant under G

`orb3.cpp` (C++17, standard library and threads, with `cwlib64.hpp`; sha256 2df5e71df0c75b6bb1358b5ef179ec3a56a3fd54ccbd709de51707f67150529e and 1ba5a5c4c8b410889573f28ca5ea1c97541269ad0167fa3c07acc122a4e5125b) is the orbit program orb2 of pull request #1545 with permutations of up to 32 points and generators read from a file (`@FILE`). It lists the orbits of weight-9 words under G, keeps as vertices the orbits of full size whose words are pairwise at distance at least 6, and joins two vertices when some pair of their words is closer than 6 (tested from one representative against the other orbit). A code invariant under G is an independent set of this graph, plus short orbits that fit. Each thread t runs an iterated local search for a maximum independent set (the same search as in `rr.cpp`, after D. V. Andrade, M. G. C. Resende and R. F. Werneck) with its own random generator std::mt19937_64(S * 1000003 + t), in chunks of C perturbations up to I in all; with `--start both` the even threads start from the incumbent (the full orbits contained in the start code; the program calls this start mode `smith`, a name kept from its first use on codes of Warren Smith; it has no other meaning here, and no code of his is used in this package) and the odd threads from the empty set (`scratch`). Each thread writes `<prefix>.t<t>.txt` whenever it beats its own best size; threads share no random state, so each thread's file depends only on the arguments, the start file and the thread count. The program writes its group argument into the header line of its output files, so `rebuild.sh` puts `g25.txt` at the relative path of the original run, `scan/gens/25.6.9/g25.txt`. The `orb3.cpp` of this package differs from the file the original run compiled (sha256 1a21c4391c0a6f7b334b4bb5d9bceadd1ac0bd404aec61b202f255b27d8a166e) only in three comment lines at the top; the rebuild compiles this package's file.

```sh
c++ -O2 -std=c++17 -pthread -o orb3 how-we-built-it/orb3.cpp
mkdir -p scan/gens/25.6.9 && cp how-we-built-it/g25.txt scan/gens/25.6.9/
./orb3 25 6 9 @scan/gens/25.6.9/g25.txt start-4260.txt g25 --seed 3003 --iters 200000 --chunk 20000 --threads 3 --start both
```

The orbits: 81719 in all, all of size 25, of which 80615 are self-compatible. The graph has 80615 vertices and 175621340 edges. The incumbent is 168 full orbits (4200 words). Thread 0 (from the incumbent) found 170 orbits in its second chunk, 4250 words, and nothing larger in the other eight chunks; its file `g25.t0.txt` (sha256 d2eaf6a4247f8feea41410a96dc5cdc972aee012dc62f4c9b7991ae0470978ed, first line `# orb3 25 6 9 @scan/gens/25.6.9/g25.txt <start> <out> --seed 3003 --iters 200000 --chunk 20000 --threads 3 --start both | thread 0 start smith chunk 1 orbits 170 shortwords 0 M=4250`) is the input of stage 2. It holds 153 of the 168 incumbent orbits (3825 words of the start code). Thread 2 (from the incumbent) stayed at 168 orbits and thread 1 (from the empty set) reached 149; their files are not used. `logs/original-orb3-run.log` is the output of the original run (Linux x86-64, g++ 13.3.0, compiled with -O3; the rebuild compiles with -O2 -mpopcnt and reproduces the same file).

## Stage 2: fill, then ruin and recreate, 4250 to 4265 to 4299 words

`rr.cpp` (C++17, standard library only, with `cwlib.hpp`; sha256 dcfb8fccfc57cc1f0e0275d0f5e37c8888f167c9184a00a03450d37d80dce215 and fb12f3d506db66693442c96cb0ac66f8f833c369eaad359267633bf654858b5b, the same files, byte for byte, as in the packages of pull requests #1460, #1517, #1544, #1545, #1546 and #1547 of this repository). Usage: `rr n d w codefile outfile --seed S --rounds R [--iters I] [--fmin F] [--fmax F] [--work W] [--ruin KIND] [--no-fill]` (all options in the source). Words of weight 9 are at distance at least 6 exactly when they share at most 6 ones. The program reads the code and sorts it. Fill (on by default): it lists every weight-9 word at distance at least 6 from all code words (all C(25,9) = 2042975 words are tested) and adds an independent set of them found by the same search (exact up to 64 words, otherwise the iterated local search with 10 times `--iters` iterations). Then each round:

1. ruin: removes a region of the code of between `--fmin` 0.5% and `--fmax` 3% of its words (the cap 2x10^7 divided by 4465, the number of weight-9 words closer than 6 to a given word, is 4479 words, above 3% of the code, so it does not bind here). The kind is drawn at random each round (`--ruin mix`, the default): either the code words whose values on 1 to 8 random coordinates equal a random 0/1 pattern (the first of up to 400 draws whose size lies in the range; when none does, the draw closest to it, cut to the upper limit), or the code words sharing the most ones with a random code word.
2. recreate: every weight-9 word at distance at least 6 from the rest of the code and closer than 6 to a removed word is a vertex (the removed words are among them); two vertices closer than 6 are joined. When the region has at most 64 candidate words, an exact branch-and-bound search for a maximum independent set solves it (cwlib.hpp, `max_independent`); otherwise an iterated local search for a maximum independent set starts from the removed words and runs 50000 iterations (`--iters 50000`; it stops earlier only if every candidate word is in the solution): (1,2)-swaps, forced insertion of an old non-solution word (with probability 1/16 two to four of them) as the perturbation, and a return to the best solution when the walk falls 2 or more below it (with probability 1/2 when it is 1 below, and whenever the undo log passes 200000 entries; the best solution is returned at the end), after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. replaces the region by the best set found when that set is not smaller.

The output file is rewritten whenever the code grows past every size seen before, with a `#` header line holding the options (no file paths), the round and the size. All randomness comes from std::mt19937_64 seeded with `--seed`; the program reads no clock and uses no threads.

```sh
c++ -O2 -std=c++17 -o rr how-we-built-it/rr.cpp
./rr 25 6 9 g25.t0.txt rr-out.txt --seed 5305 --rounds 1301 --iters 50000 --fmin 0.005 --fmax 0.03
```

| step | words | IMPROVE lines (round: words) | sha256 of the output file |
|---|---|---|---|
| fill | 4250 -> 4265 (150 free words, 15 added) | 0: 4265 | |
| rounds 1 to 1301 | 4265 -> 4299 | 2: 4267, 3: 4268, 4: 4269, 5: 4270, 7: 4272, 10: 4273, 11: 4274, 12: 4275, 15: 4276, 16: 4277, 17: 4278, 19: 4279, 22: 4280, 25: 4281, 30: 4282, 37: 4283, 46: 4284, 56: 4285, 82: 4286, 86: 4287, 102: 4288, 285: 4289, 325: 4290, 334: 4291, 395: 4292, 415: 4293, 484: 4294, 530: 4295, 1100: 4296, 1101: 4297, 1227: 4298, 1301: 4299 | c8c7c5a0aae1293e02f134868a78c06ba88c9f4f3bd5d1d825350e5bd6ea5220 |

The output file of stage 2 (first line `# rr 25 6 9 <code> <out> --seed 5305 --rounds 1301 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1301 M=4299`) is the input of stage 3.

The original run of stage 2 had `--rounds 1500`; it reached 4299 words in round 1301 and its output file then held that code (first line `# rr 25 6 9 <code> <out> --seed 5305 --rounds 1500 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1301 M=4299`, sha256 f9b9f31594c46952bc0f91fef0ebd31f6a3033dc9dc14a6a0df7a1752f81ec06). `--rounds` only bounds the loop over rounds and is written into the header line (rr.cpp, `main`), so a run with `--rounds 1301` makes the same rounds as the original run up to that round, and its output file differs from the original output file only in the number after `--rounds` in the header. The program ignores everything after `#` on a line (cwlib.hpp, `read_code`) and sorts the code after reading it. `logs/original-rr-seed5305-run.log` is the output of the original run of stage 2, copied after the run ended (its last line is the RESULT line after round 1500; nothing larger than 4299 was found after round 1301). That run was made on Linux x86-64 (g++ 13.3.0, compiled with -O3 -mpopcnt).

## Stage 3: ruin and recreate again, 4299 to 4308 words

The same program, the same settings and a new random seed, on the output file of stage 2 (the original run read the original output file of stage 2, which holds the same words; the program ignores the header line and sorts the code):

```sh
./rr 25 6 9 rr-out.txt rr3-out.txt --seed 7301 --rounds 19359 --iters 50000 --fmin 0.005 --fmax 0.03
```

| step | words | IMPROVE lines (round: words) | sha256 of the output file |
|---|---|---|---|
| fill | 4299 -> 4299 (0 free words) | | |
| rounds 1 to 19359 | 4299 -> 4308 | 470: 4300, 622: 4301, 1082: 4302, 1357: 4303, 3626: 4304, 5841: 4305, 6917: 4306, 13567: 4307, 19359: 4308 | 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f |

The output file of stage 3 is the object, byte for byte (first line `# rr 25 6 9 <code> <out> --seed 7301 --rounds 19359 --iters 50000 --fmin 0.005 --fmax 0.03 | round 19359 M=4308`). Its state after round 1357 (4303 words) is the object of pull request #1546.

The original run of stage 3 had `--rounds 20000`; it reached 4308 words in round 19359, found nothing larger through round 20000 and ended there; its output file holds that code (first line `# rr 25 6 9 <code> <out> --seed 7301 --rounds 20000 --iters 50000 --fmin 0.005 --fmax 0.03 | round 19359 M=4308`, sha256 06be81ec3a852f023925dc6ad5020e4e83e7bd566dadd72d26db942c596886ce). As for stage 2, the rebuild's `--rounds 19359` changes only the number in the header. `logs/original-rr-seed7301-run.log` is the full output of the original run of stage 3, copied after the run ended (its last line is the RESULT line after round 20000); the lines after round 19359 are not part of the rebuild. That run was made on the same machine and build as stage 2. The original logs record no run times.

## The rebuild (stages 1, 2 and 3)

```sh
sh how-we-built-it/rebuild.sh
```

It prints the start time (UTC), downloads the hosted file (or copies the file given as its argument), checks its sha256, writes it as 0/1 rows with `hex_to_rows.py` and checks the sha256 of that file, puts `g25.txt` in place, compiles `orb3.cpp` and `rr.cpp` (with -mpopcnt added on x86-64, which changes only the speed), runs the commands above in a temporary folder, after each stage prints the time and the shell's `times` and checks the sha256 of that stage's output file against the values above, and compares rr3-out.txt with the object byte for byte. `logs/rebuild-run.log` is the output of one run of this `rebuild.sh` from a copy of this folder, on Linux x86-64 (g++ 13.3.0, Python 3.12.3) at nice 12 with its 3 threads confined to 2 processor cores (`taskset -c`), on a machine busy with other work: it started at 2026-12-24T03:41:38Z and finished at 2026-12-24T08:32:43Z (UTC; 4 hours 51 minutes of wall time); its last `times` line gives 269m11.780000s user and 3m22.790000s system CPU for the programs and the compiler, 16354.6 CPU seconds; its peak memory was 1.4 GB (`/usr/bin/time -v`, maximum resident set size 1444700 kbytes; its output is `logs/rebuild-time.txt`); its last lines are `equals the object, byte for byte` and `PASS`. Its stage 1 lines are the lines of logs/original-orb3-run.log, in a different order of the threads, every `start M`, `fill`, `IMPROVE` and `round` line of its stage 2 equals the corresponding line of logs/original-rr-seed5305-run.log up to round 1301, and every such line of its stage 3 equals the corresponding line of logs/original-rr-seed7301-run.log up to round 19359.
