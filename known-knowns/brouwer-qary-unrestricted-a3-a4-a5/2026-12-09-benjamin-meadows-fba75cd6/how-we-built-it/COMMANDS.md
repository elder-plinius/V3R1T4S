# Commands

## The construction

The construction, in words: five steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; step 2 takes a subcode of it and puts two zero places in front; step 3 finds a set of cosets of that code whose union keeps minimum distance 5; step 4 takes a subcode of dimension one less; step 5 is a seeded tabu search for a larger set of cosets of that subcode, started from the step 3 code. The object is a union of 14 cosets of the linear [15,6,5] code H of step 4. Places are numbered 0 to 14.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [15,7,5] code D). The subcode of A that is 0 in place 0, with that place deleted (a [13,7,5] code), with two zero places put in front (how-we-built-it/padgen.py): a linear [15,7,5] code of 2187 words, 0 in places 0 and 1. Generator: how-we-built-it/gen_D_15_7_5.txt.

Step 3 (start code, 8748 words). Two cosets x + D, y + D are compatible when every word of the coset (x - y) + D has weight at least 5, so that their union has minimum distance 5. how-we-built-it/cayclique.c builds the graph of compatible pairs on the 1568 cosets other than D that hold no word of weight below 5 (159424 edges), takes a first set from 200 seeded greedy runs (3 cosets) and runs a branch and bound with a greedy-colouring bound for a largest set of pairwise compatible cosets, seed 1, node limit 2000000. It finishes after 1993 nodes, below the limit, with 3 cosets, so the start code is D and those 3 cosets: 4 cosets of D, 8748 words.

Step 4 (the linear [15,6,5] code H). how-we-built-it/hyp.py writes all 1093 subcodes of D of dimension 6, H_v = { mG : m . v = 0 } for the nonzero v in F3^7 whose first nonzero entry is 1, in lexicographic order of v, where G is the generator of D. Number 185 (counting from 0), v = (0,1,0,2,1,0,1), is the code H used here: a linear [15,6,5] code of 729 words. Generator: how-we-built-it/gen_H_15_6_5.txt. H lies inside D, so each coset of D is a union of 3 cosets of H and the start code is a union of 12 cosets of H.

Step 5 (the object, 10206 words). how-we-built-it/caykf.c, a tabu search over the 3^9 = 19683 cosets of H with the same compatibility rule (10137 of the 19683 cosets, H itself included through the zero word, hold a word of weight below 5; 9546 do not), started from the 12 cosets of the step 3 code, seed 1, 50000 steps, target 999 (more than the search can reach, so it runs all 50000 steps). It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 13 pairwise compatible cosets at step 126 and 14 at step 129, and finds no 15th in the 50000 steps. The object is the union of these 14 cosets: 14 x 729 = 10206 words.

Explicit form: the object is the union over the 14 words r of how-we-built-it/coset_reps.txt of the cosets r + H; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 14 representatives (the smallest word of each coset) from the object.

## The programs

- `lingen.py N K D SEED STEPS OUT` (needs numpy): hill-climbs the K x (N-K) part P of a systematic generator [I | P] from a seeded random start. Cost: the sum over all nonzero codewords of max(0, D - weight). One step changes one random entry of P to another random symbol; the change is kept if the cost does not rise, or with probability 0.02 even if it does. It stops at cost 0 (every nonzero word has weight at least D) or after STEPS steps, and writes the generator rows to OUT (and all codewords to OUT.code).
- `padgen.py GEN SHORT PAD OUT` (needs numpy): row-reduces GEN to the form [I | P] (permuting columns if needed; here none is needed), deletes the first row and column SHORT times (the subcode that is 0 in those places, with the places deleted), puts PAD zero places in front, writes the generator rows and prints [n,k,d] (d by listing all codewords).
- `cayclique.c` (C, standard library only). Usage: `cayclique GEN d SEED NODELIMIT OUT`. Cosets of the linear code D are named by their syndromes. A coset is "bad" if it holds a word of weight below d; the program marks all of them by listing every vector of weight below d. It builds the graph on the good cosets other than D with an edge between x + D and y + D when (x - y) + D is good, takes a first lower bound from 200 seeded greedy runs, then runs a branch and bound for a maximum clique with a greedy-colouring bound, stopping at NODELIMIT nodes. It prints whether the node limit was reached and writes D together with the cosets of the best clique found.
- `hyp.py GEN OUTDIR PREFIX`: writes the generators of all subcodes { mG : m . v = 0 } of dimension k - 1, one file per v (v nonzero in F3^k with first nonzero entry 1, lexicographic order), as OUTDIR/PREFIX_index.txt.
- `caykf.c` (C, standard library only). Usage: `caykf DGEN d SEED STEPS TARGET OUT [INIT]`. Same cosets and compatibility rule. It keeps a set of K cosets (at first the cosets of the words of INIT) and lowers f, the number of incompatible pairs in the set, by moves that swap one member of the set for one non-member, taking among sampled candidate moves (mostly ones that take out a member with the most conflicts) one that lowers f most (ties broken at random); the coset swapped out is tabu for 5 + (random 0 to 9) + f steps, unless a move gives a new lowest f. Whenever f = 0 and the set is larger than any written before, it writes the union of its cosets to OUT; while f = 0 it adds a non-member with the fewest conflicts it finds, a random one among those (K + 1). It stops at STEPS steps or when the written set reaches TARGET cosets. It prints a status line every 2000 steps. The three tabu numbers 5, 10 and 1.0 can be changed by the environment variables KF_TT0, KF_TTR and KF_TTF; the original run had none of them set (its first log line shows `tt=5+rnd(10)+1.00*f`), and rebuild.sh unsets them.
- `reps.py DGEN CODE OUT`: checks that CODE is a union of complete cosets of D and writes the smallest word of each coset, sorted.
- `expand.py DGEN REPS OUT`: writes the union of the cosets r + D, r in REPS, sorted.

Both C programs take their randomness only from a 64-bit xorshift generator seeded from SEED, read no clock, and write the words of each coset with the coset's representative in the non-pivot places. lingen.py uses Python's `random.Random(SEED)`.

The generator files: how-we-built-it/gen_A_14_8_5.txt (step 1), how-we-built-it/gen_D_15_7_5.txt (step 2) and how-we-built-it/gen_H_15_6_5.txt (step 4). how-we-built-it/coset_reps.txt holds the coset representatives of the object.

## The commands of the object

```sh
cc -O2 -o cayclique how-we-built-it/cayclique.c
cc -O2 -o caykf how-we-built-it/caykf.c
python3 how-we-built-it/lingen.py 14 8 5 2 30000 genA.txt
python3 how-we-built-it/padgen.py genA.txt 1 2 genD.txt
./cayclique genD.txt 5 1 2000000 step3raw.txt
LC_ALL=C sort step3raw.txt > step3.txt
python3 how-we-built-it/hyp.py genD.txt hyp h
./caykf hyp/h_185.txt 5 1 50000 999 step5raw.txt step3.txt
LC_ALL=C sort step5raw.txt > step5.txt
```

Step 3 writes a code of 8748 words (sha256 9cc3325911f6e558068d99dcfef6ffee221c9fc7907e4c66084ab231e474fe76 after sorting). Step 5 writes the object's words; the object is the sorted step 5 code with a one-line description put in front. `sh how-we-built-it/rebuild.sh` does the same in a temporary folder: it compiles the programs, writes the generator files again and compares them with the ones here, runs every step, checks the sha256 of the step 3 code, compares the step 5 log with logs/original-step5.log line for line and the step 5 code with the object (without its first line) byte for byte, then writes the code from coset_reps.txt with expand.py and recomputes the representatives with reps.py. `logs/rebuild-run.log` is the output of one such replay (Debian 13 Linux x86-64, gcc 14.2.0 (cc), Python 3.13.5 with numpy 2.5.5); the replay took 88.6 CPU seconds there (compiling and all steps; the checks after step 5 are not counted).

## Logs

`logs/original-step5.log` is the output of the original run of step 5, as the program wrote it (the program prints no command line; its first line gives its arguments). The original run was made with a copy of caykf.c kept under another folder, on the generator file and start code that steps 1 to 4 write. For steps 1 to 4 no original logs are kept; logs/rebuild-run.log shows their output in the replay. The original logs record no run times.

Other runs were made on this cell (the same step 5 search, with the same seed and step count, on the other dimension-6 subcodes of D written by step 4, and on other start codes); their logs are not part of this package, and nothing here depends on them. The step 3 start code was first made with an earlier version of cayclique.c whose colouring bound could prune too much; the version in this package gives the same 8748-word start code (sha256 checked by rebuild.sh). No log of that earlier run is kept.
