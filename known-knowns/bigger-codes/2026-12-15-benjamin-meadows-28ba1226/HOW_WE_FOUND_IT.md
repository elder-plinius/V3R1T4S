# How we found it (contributor text, unverified)

Method: start from every code known for the cell (the table's 7954-word code by Masoud Alipour and our own 7891-word code of pull request #1348), make diverse codes of nearly the same size with a chained iterated local search for a maximum independent set in the graph of all weight-6 words, and recombine pairs of codes exactly: for two valid codes, the largest code inside their union follows from a maximum matching between the words that are in only one of them.

What worked: an exact merge of the two start codes as they are gives no gain (7954 words). A small grid of nine chained searches from our 7891-word code (12 rounds of 100000 iterations, removing 50 to 300 random words each round, accepting losses of 0, 3 or 8 words, random seeds 51 to 53) produced codes of 7944 to 7949 words; the run with seed 52, 100 words removed per round and a loss of up to 3 reached 7949 words, and its exact merge with the table's 7954-word code gave 7955 words. A chained search from the table's code itself (seed 33, 100 words removed per round, no loss) gave another 7954-word code, and the exact merge of that code with the 7955-word code gave 7956. how-we-built-it/COMMANDS.md lists the four steps.

What did not: nothing beyond 7956 was found. Exact merges of the 7956-word code with many other codes (outputs of further chained searches, ruin-and-recreate runs, searches with one outside word held fixed, codes built from the code's 5 x 5 affine structure) all gave 7956; exact integer programs over the union of up to 25 such codes showed that no 7957-word code lies inside any of those unions; long chained searches and ruin-and-recreate runs from the 7956-word code stayed at 7956; an exact integer program showed that no improving trade exists in which every added word conflicts with at most 3 words of the code. These runs are not part of this claim.

## What was not established

- Not optimal: see the Johnson bound in README.md.
- No symmetry: no automorphism group is claimed for the code (with the coordinates read as a 5 x 5 grid, each of the 400 maps x -> ax+b on rows and y -> cy+d on columns modulo 5 (a, c nonzero) takes the code to a code that shares at least 6000 of its words with it, but no map other than the identity shares more than 6973).
