# Commands

## The construction

The construction, in words: four steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; step 2 puts two zero places in front of it; step 3 lists the subcodes of dimension 7 of the result in a fixed order and takes number 8, a linear [16,7,5] code H8; step 4 is a seeded tabu search for a large set of cosets of H8 whose union keeps minimum distance 5. The object is a union of 11 cosets of H8. Places are numbered 0 to 15.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [16,8,5] code 00A). Two zero places put in front of every word of A (how-we-built-it/padzero.py): a linear [16,8,5] code of 6561 words, 0 in places 0 and 1. Generator: how-we-built-it/gen_A16_16_8_5.txt.

Step 3 (the linear [16,7,5] code H8). how-we-built-it/hyp.py writes all 3280 subcodes of 00A of dimension 7, H_v = { mG : m . v = 0 } for the nonzero v in F3^8 whose first nonzero entry is 1, in lexicographic order of v, where G is the generator of 00A. Number 8 (counting from 0), v = (0,0,0,0,0,1,1,1), is the code H8 used here: a linear [16,7,5] code of 2187 words. Generator: how-we-built-it/gen_H8_16_7_5.txt.

Step 4 (the object, 24057 words). Two cosets x + H8, y + H8 are compatible when every word of the coset (x - y) + H8 has weight at least 5, so that their union has minimum distance 5. Of the 3^9 = 19683 cosets of H8, 10905 (H8 itself included, through the zero word) hold a word of weight below 5 and 8778 do not. how-we-built-it/caykf.c, a tabu search over the cosets, started from H8 alone, seed 1, at most 50000 steps, target 11. It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 9 pairwise compatible cosets at step 13, 10 at step 32690 and 11 at step 32697, and stops there because 11 is its target. The object is the union of these 11 cosets: 11 x 2187 = 24057 words. H8 itself is not one of the 11.

Explicit form: the object is the union over the 11 words r of how-we-built-it/coset_reps.txt of the cosets r + H8; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 11 representatives (the smallest word of each coset) from the object.

## The programs

- `lingen.py N K D SEED STEPS OUT` (needs numpy): hill-climbs the K x (N-K) part P of a systematic generator [I | P] from a seeded random start. Cost: the sum over all nonzero codewords of max(0, D - weight). One step changes one random entry of P to another random symbol; the change is kept if the cost does not rise, or with probability 0.02 even if it does. It stops at cost 0 (every nonzero word has weight at least D) or after STEPS steps, and writes the generator rows to OUT (and all codewords to OUT.code).
- `padzero.py GEN PAD OUT`: puts PAD zero places in front of every generator row of GEN and writes OUT.
- `hyp.py GEN OUTDIR PREFIX`: writes the generators of all subcodes { mG : m . v = 0 } of dimension k - 1, one file per v (v nonzero in F3^k with first nonzero entry 1, lexicographic order), as OUTDIR/PREFIX_index.txt, counting from 0.
- `caykf.c` (C, standard library only). Usage: `caykf DGEN d SEED STEPS TARGET OUT [INIT]`. Cosets of the linear code D are named by their syndromes. A coset is "bad" if it holds a word of weight below d; the program marks all of them by listing every vector of weight below d. Two cosets x + D, y + D are compatible when (x - y) + D is not bad. It keeps a set of K cosets (at first the cosets of the words of INIT, or D alone when INIT is `-`) and lowers f, the number of incompatible pairs in the set, by moves that swap one member of the set for one non-member, taking among sampled candidate moves (mostly ones that take out a member with the most conflicts) one that lowers f most (ties broken at random); the coset swapped out is tabu for 5 + (random 0 to 9) + f steps, with f counted after it is taken out and before the new coset comes in, unless a move gives a new lowest f. Whenever f = 0 and the set is larger than any written before, it writes the union of its cosets to OUT; while f = 0 it adds a non-member with the fewest conflicts it finds (K + 1): a random one among the non-members with 0, 1 or 2 conflicts, taking the lowest count that has any, or, if none has 2 or fewer, the first lowest among 4096 random samples. It stops at STEPS steps or when the written set reaches TARGET cosets. It prints a status line every 2000 steps. The three tabu numbers 5, 10 and 1.0 can be changed by the environment variables KF_TT0, KF_TTR and KF_TTF; the runs here had none of them set (the first log line shows `tt=5+rnd(10)+1.00*f`), and rebuild.sh unsets them.
- `reps.py DGEN CODE OUT`: checks that CODE is a union of complete cosets of D and writes the smallest word of each coset, sorted.
- `expand.py DGEN REPS OUT`: writes the union of the cosets r + D, r in REPS, sorted.

caykf.c takes its randomness only from a 64-bit xorshift generator seeded from SEED, reads no clock, and writes the words of each coset with the coset's representative in the non-pivot places. lingen.py uses Python's `random.Random(SEED)`.

The generator files: how-we-built-it/gen_A_14_8_5.txt (step 1), how-we-built-it/gen_A16_16_8_5.txt (step 2) and how-we-built-it/gen_H8_16_7_5.txt (step 3). how-we-built-it/coset_reps.txt holds the coset representatives of the object.

## The commands of the object

```sh
cc -O2 -o caykf how-we-built-it/caykf.c
python3 how-we-built-it/lingen.py 14 8 5 2 30000 genA.txt
python3 how-we-built-it/padzero.py genA.txt 2 genA16.txt
python3 how-we-built-it/hyp.py genA16.txt hyp h
./caykf hyp/h_8.txt 5 1 50000 11 step4raw.txt -
LC_ALL=C sort step4raw.txt > step4.txt
```

Step 4 writes the object's words; the object is the sorted step 4 code with a one-line description put in front. `sh how-we-built-it/rebuild.sh` does the same in a temporary folder: it compiles the program, writes the generator files again and compares them with the ones here, runs every step, compares the step 4 log with logs/step4-earlier-replay.log line for line and the step 4 code with the object (without its first line) byte for byte, then recomputes the representatives with reps.py and writes the code from coset_reps.txt with expand.py. `logs/rebuild-run.log` is the output of one such replay (Debian 12 Linux x86-64, gcc 12.2.0 (cc), Python 3.13.18 with numpy 2.5.4); the replay took 44.3 CPU seconds there (compiling and steps 1 to 4; the checks after step 4 are not counted).

## Logs

`logs/step4-earlier-replay.log` is the output of step 4, as the program wrote it, from a replay of these commands made before this package was put together (the program prints no command line; its first line gives its arguments). The run that first produced the code, part of the sweep described in HOW_WE_FOUND_IT.md, ran the same program on subcode number 8 with the same seed, step count and target; only its last line (`done: best=11 cosets words=24057`) was kept, not its full log. The logs record no run times except the CPU time printed by rebuild.sh.

Other runs were made on this cell (the same step 4 search on other subcodes written by step 3, and longer step 4 runs with a higher target); their logs are not part of this package, and nothing here depends on them.
