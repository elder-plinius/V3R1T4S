# How we found it (contributor text, unverified)

Method: codes that are unions of cosets of a linear ternary code with minimum distance 5. Two cosets can share a code when their difference coset has no word of weight below 5; a search over the cosets (how-we-built-it/cayleyfixed2.cpp, described in how-we-built-it/COMMANDS.md) looks for many pairwise compatible cosets. Here the linear code is a short code of length 8 with four zero places put after it, so that its cosets are large in number (3^9) and small (27 words each), and the search starts from a linear code that contains it and has many pairwise compatible cosets already.

What worked:

The construction, in words: four steps. Step 1 makes a linear ternary code C of length 8, dimension 3 and minimum distance 5 by a seeded hill climb; step 2 puts four zero places after it, giving a linear [12,3,5] code D; step 3 extends D by three seeded coset representatives to a linear [12,6,5] code S; step 4 is a seeded tabu search for 28 cosets of D whose union keeps minimum distance 5, started from the 27 cosets of D that make up S. The object is a union of 28 cosets of D. Places are numbered 0 to 11.

Step 1 (the linear [8,3,5] code C). how-we-built-it/linhill.cpp, seed 404, at most 300000 steps, objective powpen, noise 20, hill-climbs the 3 x 5 part A of a generator [I | A] until every nonzero codeword has weight at least 5; it gets there at step 6 (its output line `RESULT ... beststep=6 ... minweight=5`). C has 27 words with weights {0: 1, 5: 16, 6: 8, 8: 2}. Generator: how-we-built-it/gen_C_8_3_5.txt.

Step 2 (the linear [12,3,5] code D). how-we-built-it/padzeros.py puts four zero places after each row of the generator of C: a linear [12,3,5] code of 27 words, 0 in places 8, 9, 10 and 11. Generator: how-we-built-it/gen_D_12_3_5.txt.

Step 3 (the linear [12,6,5] code S). how-we-built-it/randextend.cpp, seed 504, three steps. Each step lists the cosets of the present code that hold no word of weight below 5, picks one of them at random from the seed, and adds its representative to the generator; this keeps the minimum distance at 5. It picks the cosets with syndromes 69730, 43653 and 2389 (its output line `wrote gen_S_12_6_5.txt k6 chosen 69730 43653 2389`). S is a linear [12,6,5] code of 729 words that contains D, so S is a union of 27 cosets of D. Generator: how-we-built-it/gen_S_12_6_5.txt.

Step 4 (the object, 756 words). Two cosets x + D, y + D are compatible when every word of the coset (x - y) + D has weight at least 5, so that their union has minimum distance 5. how-we-built-it/cayleyfixed2.cpp works on the 3^9 = 19683 cosets of D, of which 13888 other than D hold no word of weight below 5. It looks for 27 such cosets that are pairwise compatible (28 with D itself) by a tabu search that lowers the number of incompatible pairs in the set, seed 1501, at most 1000000 iterations, a kick when more than 100000 iterations have passed without improvement (checked on iterations where a swap is made). The start set is the 26 cosets of S other than D and one more coset chosen by fewest conflicts, with 1 incompatible pair (output line `CF2START energy=1 size=27 mode=seed`). After one kick at iteration 100001 it reaches 0 incompatible pairs at iteration 111206 (`CF2BEST it=111206 energy=0`), checks all pairs again (`CF2VERIFY pairwise=1 totalclique=28 words=756`) and writes the union of the 28 cosets, sorted: 28 x 27 = 756 words. Of the 27 cosets of D in S, only D itself is among the 28 cosets of the object.

Explicit form: the object is the union over the 28 words r of how-we-built-it/coset_reps.txt of the cosets r + D; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 28 representatives (the smallest word of each coset) from the object.

The code was first written by a run of the step 4 command in the search. The copies of the four programs kept with the search differ from the ones in how-we-built-it/ only in the comment lines they write at the top of their output files: those copies write the folder of the search's working copy in front of the program name, and the run named its files by their full paths in that folder. That run's file holds the same 756 words, in the same order, as the object; only its two comment lines differ. The object in this package is the file that how-we-built-it/rebuild.sh writes.

Other runs were made on this cell (the same programs with other seeds, base codes, padding lengths and settings, and other search programs); their logs are not part of this package, and nothing here depends on them.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 756 is the most this search allows was not checked by an exact method.
