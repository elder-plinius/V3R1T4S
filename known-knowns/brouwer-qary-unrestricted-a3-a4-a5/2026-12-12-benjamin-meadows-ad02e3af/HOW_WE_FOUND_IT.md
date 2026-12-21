# How we found it (contributor text, unverified)

Method: codes that are unions of cosets of a linear ternary code with minimum distance 5. Two cosets can share a code when their difference coset has no word of weight below 5; a search over the cosets (how-we-built-it/caykf.c, described in how-we-built-it/COMMANDS.md) looks for many pairwise compatible cosets. The linear codes come from one linear [14,8,5] code A made by a seeded hill climb. With two zero places in front, A becomes a [16,8,5] code; each of its 3280 subcodes of dimension 7 has 3^9 cosets to choose from, and the search was run on these subcodes one by one in the order step 3 writes them.

What worked:

The construction, in words: four steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; step 2 puts two zero places in front of it; step 3 lists the subcodes of dimension 7 of the result in a fixed order and takes number 8, a linear [16,7,5] code H8; step 4 is a seeded tabu search for a large set of cosets of H8 whose union keeps minimum distance 5. The object is a union of 11 cosets of H8. Places are numbered 0 to 15.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [16,8,5] code 00A). Two zero places put in front of every word of A (how-we-built-it/padzero.py): a linear [16,8,5] code of 6561 words, 0 in places 0 and 1. Generator: how-we-built-it/gen_A16_16_8_5.txt.

Step 3 (the linear [16,7,5] code H8). how-we-built-it/hyp.py writes all 3280 subcodes of 00A of dimension 7, H_v = { mG : m . v = 0 } for the nonzero v in F3^8 whose first nonzero entry is 1, in lexicographic order of v, where G is the generator of 00A. Number 8 (counting from 0), v = (0,0,0,0,0,1,1,1), is the code H8 used here: a linear [16,7,5] code of 2187 words. Generator: how-we-built-it/gen_H8_16_7_5.txt.

Step 4 (the object, 24057 words). Two cosets x + H8, y + H8 are compatible when every word of the coset (x - y) + H8 has weight at least 5, so that their union has minimum distance 5. Of the 3^9 = 19683 cosets of H8, 10905 (H8 itself included, through the zero word) hold a word of weight below 5 and 8778 do not. how-we-built-it/caykf.c, a tabu search over the cosets, started from H8 alone, seed 1, at most 50000 steps, target 11. It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 9 pairwise compatible cosets at step 13, 10 at step 32690 and 11 at step 32697, and stops there because 11 is its target. The object is the union of these 11 cosets: 11 x 2187 = 24057 words. H8 itself is not one of the 11.

Explicit form: the object is the union over the 11 words r of how-we-built-it/coset_reps.txt of the cosets r + H8; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 11 representatives (the smallest word of each coset) from the object.

How subcode number 8 was chosen: the same step 4 search (seed 1, 50000 steps, target 11) was run on the subcodes in the order step 3 writes them, beside an exact maximum-clique search on each that is not part of this package. Among the first 62 subcodes, numbers 8, 11, 12, 18 and 21 reached 11 cosets with the step 4 search, and number 8 was the first; that sweep had not finished when this package was made. Runs of the step 4 search with 300000 steps and target 13 on those five subcodes found no 12th coset.

Other runs were made on this cell (the same step 4 search on other subcodes written by step 3, and longer step 4 runs with a higher target); their logs are not part of this package, and nothing here depends on them.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 24057 is the most this search allows was not checked by an exact method.
- Whether the code is maximal (no further word can be added) was not checked.
