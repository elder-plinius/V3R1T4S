# How we found it (contributor text, unverified)

Method: codes that are unions of cosets of a linear ternary code with minimum distance 5. Two cosets can share a code when their difference coset has no word of weight below 5; a search over the cosets (how-we-built-it/cayclique.c and caykf.c, described in how-we-built-it/COMMANDS.md) looks for many pairwise compatible cosets. The linear codes come from one linear [14,8,5] code made by a seeded hill climb; taking a subcode of smaller dimension gives more, smaller cosets to choose from, and a search started from a good union of cosets of the larger code can then add cosets of the subcode.

What worked:

The construction, in words: five steps. Step 1 makes a linear ternary code A of length 14, dimension 8 and minimum distance 5 by a seeded hill climb; step 2 takes a subcode of it and puts two zero places in front; step 3 finds a set of cosets of that code whose union keeps minimum distance 5; step 4 takes a subcode of dimension one less; step 5 is a seeded tabu search for a larger set of cosets of that subcode, started from the step 3 code. The object is a union of 14 cosets of the linear [15,6,5] code H of step 4. Places are numbered 0 to 14.

Step 1 (the linear [14,8,5] code A). how-we-built-it/lingen.py, seed 2, at most 30000 steps, hill-climbs the 8 x 6 part P of a generator [I | P] until every nonzero codeword has weight at least 5; it gets there at step 17050 (its output line `code ok, iters 17050`). The generator is how-we-built-it/gen_A_14_8_5.txt.

Step 2 (the linear [15,7,5] code D). The subcode of A that is 0 in place 0, with that place deleted (a [13,7,5] code), with two zero places put in front (how-we-built-it/padgen.py): a linear [15,7,5] code of 2187 words, 0 in places 0 and 1. Generator: how-we-built-it/gen_D_15_7_5.txt.

Step 3 (start code, 8748 words). Two cosets x + D, y + D are compatible when every word of the coset (x - y) + D has weight at least 5, so that their union has minimum distance 5. how-we-built-it/cayclique.c builds the graph of compatible pairs on the 1568 cosets other than D that hold no word of weight below 5 (159424 edges), takes a first set from 200 seeded greedy runs (3 cosets) and runs a branch and bound with a greedy-colouring bound for a largest set of pairwise compatible cosets, seed 1, node limit 2000000. It finishes after 1993 nodes, below the limit, with 3 cosets, so the start code is D and those 3 cosets: 4 cosets of D, 8748 words.

Step 4 (the linear [15,6,5] code H). how-we-built-it/hyp.py writes all 1093 subcodes of D of dimension 6, H_v = { mG : m . v = 0 } for the nonzero v in F3^7 whose first nonzero entry is 1, in lexicographic order of v, where G is the generator of D. Number 185 (counting from 0), v = (0,1,0,2,1,0,1), is the code H used here: a linear [15,6,5] code of 729 words. Generator: how-we-built-it/gen_H_15_6_5.txt. H lies inside D, so each coset of D is a union of 3 cosets of H and the start code is a union of 12 cosets of H.

Step 5 (the object, 10206 words). how-we-built-it/caykf.c, a tabu search over the 3^9 = 19683 cosets of H with the same compatibility rule (10137 of the 19683 cosets, H itself included through the zero word, hold a word of weight below 5; 9546 do not), started from the 12 cosets of the step 3 code, seed 1, 50000 steps, target 999 (more than the search can reach, so it runs all 50000 steps). It holds a set of K cosets, lowers the number of incompatible pairs by swapping one coset out and one in, and when that number reaches 0 it writes the union and adds one more coset. It reaches 13 pairwise compatible cosets at step 126 and 14 at step 129, and finds no 15th in the 50000 steps. The object is the union of these 14 cosets: 14 x 729 = 10206 words.

Explicit form: the object is the union over the 14 words r of how-we-built-it/coset_reps.txt of the cosets r + H; how-we-built-it/expand.py writes it from these two files without any search, and how-we-built-it/reps.py recomputes the 14 representatives (the smallest word of each coset) from the object.

Other runs were made on this cell (the same step 5 search, with the same seed and step count, on the other dimension-6 subcodes of D written by step 4, and on other start codes); their logs are not part of this package, and nothing here depends on them. The step 3 start code was first made with an earlier version of cayclique.c whose colouring bound could prune too much; the version in this package gives the same 8748-word start code (sha256 checked by rebuild.sh). No log of that earlier run is kept.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 10206 is the most this search allows was not checked by an exact method.
- Whether the code is maximal (no further word can be added) was not checked.
