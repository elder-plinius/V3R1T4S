# How we found it (contributor text, unverified)

Method: codes that are unions of cosets of a linear ternary code with minimum distance 5. Two cosets can share a code when their difference coset has no word of weight below 5; a search over the cosets (how-we-built-it/caytabu.c and caykf.c, described in how-we-built-it/COMMANDS.md) looks for many pairwise compatible cosets. The linear codes come from one linear [14,8,5] code made by a seeded hill climb; taking a subcode of smaller dimension gives more, smaller cosets to choose from, and a search started from a good union of cosets of the larger code can then add cosets of the subcode.

What worked:

The construction, in words: five steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; steps 2 and 4 take two subcodes of it and put three zero places in front; steps 3 and 5 are seeded tabu searches for a large set of cosets of a linear code whose union keeps minimum distance 5. The object is a union of 32 cosets of the linear [16,6,5] code D6z of step 4. Places are numbered 0 to 15.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [16,7,5] code D7). The subcode of A that is 0 in place 0, with that place deleted (a [13,7,5] code), with three zero places put in front (how-we-built-it/mkD.py): a linear [16,7,5] code of 2187 words, 0 in places 0, 1 and 2. Generator: how-we-built-it/gen_D_16_7_5.txt.

Step 3 (start code, 21870 words). how-we-built-it/caytabu.c, a tabu search over the 3^9 = 19683 cosets of D7, keeps a set of cosets x + D7 that are pairwise compatible (x + D7 and y + D7 are compatible when every word of the coset (x - y) + D7 has weight at least 5, so that their union has minimum distance 5). Started from D7 itself, seed 1, 200000 steps, target 30: its best set has 10 cosets, first reached at step 63944, so the step 3 code is a union of 10 cosets of D7 with 21870 words.

Step 4 (the linear [16,6,5] code D6z). The subcode of D7 whose words are also 0 in place 7 (how-we-built-it/mkD.py: the subcode of A that is 0 in place 0, with that place deleted, then the words that are 0 in place 4 of the result, then three zero places in front): a linear [16,6,5] code of 729 words, 0 in places 0, 1, 2 and 7. Generator: how-we-built-it/gen_D_16_6_5_z7.txt. D6z lies inside D7, so each coset of D7 is a union of 3 cosets of D6z and the step 3 code is a union of 30 cosets of D6z.

Step 5 (the object, 23328 words). how-we-built-it/caykf.c, a tabu search over the 3^10 = 59049 cosets of D6z with the same compatibility rule (14265 of the 59049 cosets, D6z itself included through the zero word, hold a word of weight below 5; 44784 do not), started from the 30 cosets of the step 3 code, seed 1, 1000000 steps, target 60. It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 31 pairwise compatible cosets at step 1254 and 32 at step 5011, and finds no 33rd in the 1000000 steps. The object is the union of these 32 cosets: 32 x 729 = 23328 words.

Explicit form: the object is the union over the 32 words r of how-we-built-it/coset_reps.txt of the cosets r + D6z; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 32 representatives (the smallest word of each coset) from the object.

Other runs were made on this cell (the same step 5 search on other [16,6,5] subcodes of D7, and on other start codes); their logs are not part of this package, and nothing here depends on them.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 23328 is the most this search allows was not checked by an exact method.
- Whether the code is maximal (no further word can be added) was not checked.
