# Commands

## The construction

The construction, in words: five steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; steps 2 and 4 take two subcodes of it and put three zero places in front; steps 3 and 5 are seeded tabu searches for a large set of cosets of a linear code whose union keeps minimum distance 5. The object is a union of 32 cosets of the linear [16,6,5] code D6z of step 4. Places are numbered 0 to 15.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [16,7,5] code D7). The subcode of A that is 0 in place 0, with that place deleted (a [13,7,5] code), with three zero places put in front (how-we-built-it/mkD.py): a linear [16,7,5] code of 2187 words, 0 in places 0, 1 and 2. Generator: how-we-built-it/gen_D_16_7_5.txt.

Step 3 (start code, 21870 words). how-we-built-it/caytabu.c, a tabu search over the 3^9 = 19683 cosets of D7, keeps a set of cosets x + D7 that are pairwise compatible (x + D7 and y + D7 are compatible when every word of the coset (x - y) + D7 has weight at least 5, so that their union has minimum distance 5). Started from D7 itself, seed 1, 200000 steps, target 30: its best set has 10 cosets, first reached at step 63944, so the step 3 code is a union of 10 cosets of D7 with 21870 words.

Step 4 (the linear [16,6,5] code D6z). The subcode of D7 whose words are also 0 in place 7 (how-we-built-it/mkD.py: the subcode of A that is 0 in place 0, with that place deleted, then the words that are 0 in place 4 of the result, then three zero places in front): a linear [16,6,5] code of 729 words, 0 in places 0, 1, 2 and 7. Generator: how-we-built-it/gen_D_16_6_5_z7.txt. D6z lies inside D7, so each coset of D7 is a union of 3 cosets of D6z and the step 3 code is a union of 30 cosets of D6z.

Step 5 (the object, 23328 words). how-we-built-it/caykf.c, a tabu search over the 3^10 = 59049 cosets of D6z with the same compatibility rule (14265 of the 59049 cosets, D6z itself included through the zero word, hold a word of weight below 5; 44784 do not), started from the 30 cosets of the step 3 code, seed 1, 1000000 steps, target 60. It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 31 pairwise compatible cosets at step 1254 and 32 at step 5011, and finds no 33rd in the 1000000 steps. The object is the union of these 32 cosets: 32 x 729 = 23328 words.

Explicit form: the object is the union over the 32 words r of how-we-built-it/coset_reps.txt of the cosets r + D6z; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 32 representatives (the smallest word of each coset) from the object.

## The programs

- `lingen.py N K D SEED STEPS OUT` (needs numpy): hill-climbs the K x (N-K) part P of a systematic generator [I | P] from a seeded random start. Cost: the sum over all nonzero codewords of max(0, D - weight). One step changes one random entry of P to another random symbol; the change is kept if the cost does not rise, or with probability 0.02 even if it does. It stops at cost 0 (every nonzero word has weight at least D) or after STEPS steps, and writes the generator rows to OUT (and all codewords to OUT.code).
- `padgen.py`: the row reduction and minimum-distance routines that mkD.py imports.
- `mkD.py GEN SHORT ZERO PAD OUT` (needs numpy): row-reduces GEN, takes the subcode that is 0 in the places SHORT and deletes those places, then takes the subcode that is 0 in the places ZERO of the result (those places are kept, as zero columns), then puts PAD zero places in front; writes the generator rows and prints [n,k,d] (d by listing all codewords).
- `caytabu.c` (C, standard library only). Usage: `caytabu DGEN d SEED STEPS TARGET OUT`. Cosets of the linear code D are named by their syndromes. A coset is "bad" if it holds a word of weight below d; the program marks all of them by listing every vector of weight below d. Two cosets x + D, y + D are compatible when (x - y) + D is not bad. The search keeps a set S of pairwise compatible cosets, starting from D itself. Each step: if some coset outside S is compatible with all of S, a random one of them (not tabu, or making a new best) is added; else, if some coset conflicts with exactly one member, a random such coset (not tabu) replaces that member, which becomes tabu for 7 to 16 steps; else a random member is dropped (tabu 7 to 16 steps). After 20000 steps without a new best it drops 3 random members (tabu 50 steps). It stops at STEPS steps or when the best set reaches TARGET cosets, and writes all words of the best set.
- `caykf.c` (C, standard library only). Usage: `caykf DGEN d SEED STEPS TARGET OUT [INIT]`. Same cosets and compatibility rule. It keeps a set of K cosets (at first the cosets of the words of INIT) and lowers f, the number of incompatible pairs in the set, by moves that swap one member of the set for one non-member, taking among sampled candidate moves (mostly ones that take out a member with the most conflicts) one that lowers f most (ties broken at random); the coset swapped out is tabu for 5 + (random 0 to 9) + f steps, unless a move gives a new lowest f. Whenever f = 0 and the set is larger than any written before, it writes the union of its cosets to OUT; while f = 0 it adds a non-member with the fewest conflicts it finds, a random one among those (K + 1). It stops at STEPS steps or when the written set reaches TARGET cosets. It prints a status line every 2000 steps. The three tabu numbers 5, 10 and 1.0 can be changed by the environment variables KF_TT0, KF_TTR and KF_TTF; the original run had none of them set (its first log line shows `tt=5+rnd(10)+1.00*f`), and rebuild.sh unsets them.
- `reps.py DGEN CODE OUT`: checks that CODE is a union of complete cosets of D and writes the smallest word of each coset, sorted.
- `expand.py DGEN REPS OUT`: writes the union of the cosets r + D, r in REPS, sorted.

Both C programs take their randomness only from a 64-bit xorshift generator seeded from SEED, read no clock, and write the words of each coset with the coset's representative in the non-pivot places. lingen.py uses Python's `random.Random(SEED)`.

The generator files: how-we-built-it/gen_A_14_8_5.txt (step 1), how-we-built-it/gen_D_16_7_5.txt (step 2) and how-we-built-it/gen_D_16_6_5_z7.txt (step 4). how-we-built-it/coset_reps.txt holds the coset representatives of the object.

## The commands of the object

```sh
cc -O2 -o caytabu how-we-built-it/caytabu.c
cc -O2 -o caykf how-we-built-it/caykf.c
python3 how-we-built-it/lingen.py 14 8 5 2 30000 genA.txt
python3 how-we-built-it/mkD.py genA.txt 0 - 3 genD7.txt
./caytabu genD7.txt 5 1 200000 30 step3raw.txt
LC_ALL=C sort step3raw.txt > step3.txt
python3 how-we-built-it/mkD.py genA.txt 0 4 3 genD6z.txt
./caykf genD6z.txt 5 1 1000000 60 step5raw.txt step3.txt
LC_ALL=C sort step5raw.txt > step5.txt
```

Step 3 writes a code of 21870 words (sha256 5e970474847b71371660949c836dc3ce47011543a28b6579262c7507a580df54 after sorting). Step 5 writes the object's words; the object is the sorted step 5 code with a one-line description put in front. `sh how-we-built-it/rebuild.sh` does the same in a temporary folder: it compiles the programs, writes the generator files again and compares them with the ones here, runs every step, checks the sha256 of the step 3 code, compares the step 5 log with logs/original-step5.log line for line and the step 5 code with the object (without its first line) byte for byte, then writes the code from coset_reps.txt with expand.py and recomputes the representatives with reps.py. `logs/rebuild-run.log` is the output of one such replay (Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5); the replay took 591.9 CPU seconds there (compiling and all steps; the checks after step 5 are not counted).

## Logs

`logs/original-step5.log` is the output of the original run of step 5, as the program wrote it (the program prints no command line; its first line gives its arguments). The original run was made with a copy of caykf.c kept under another folder, on the generator file and start code that steps 1 to 4 write. For steps 1 to 4 no original logs are kept; logs/rebuild-run.log shows their output in the replay. The original logs record no run times.

Other runs were made on this cell (the same step 5 search on other [16,6,5] subcodes of D7, and on other start codes); their logs are not part of this package, and nothing here depends on them.
