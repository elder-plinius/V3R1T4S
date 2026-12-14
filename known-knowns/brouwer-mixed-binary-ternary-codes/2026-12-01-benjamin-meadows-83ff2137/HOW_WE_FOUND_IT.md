# How we found it (contributor text, unverified)

Method: a search over the cosets of a known linear code. The table page credits N(3,11,3) >= 40095 to Código and, in an HTML comment, gives the construction as 55 cosets of a 3^6 code with a 6 x 5 matrix of ternary digits. Reading that matrix as the non-identity part of a generator matrix [I6 | A] gives a ternary [11,6,3] code C. With three binary places in front there are 8 * 243 = 1944 cosets of {0}^3 x C; two cosets can share a code only if their binary parts and the least weight of the difference of their ternary parts add up to at least 3. This makes a graph on 1944 vertices with 173016 edges, and an independent set of k vertices gives a code of 729k words with minimum distance 3. A swap-based local search for an independent set (how-we-built-it/COMMANDS.md) was run with target sizes 55 and 56 and random seeds 1 to 3.

What worked: the run with random seed 2 and target 56 found 56 compatible cosets after 488934 swap moves (under two seconds of CPU time when rerun); expanding them gives 40824 words.

What did not: the runs with seed 1 (target 55) and seed 3 (target 56) left the first phase at 42 and 39 cosets, and their logs end there. No search for 57 or more cosets of this code, and no search over other base codes for this cell, is reported here.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 56 is the most cosets of this C that fit together was not checked (no exact independent-set computation on the 1944-vertex graph).
- Whether the code is maximal (no further word can be added) was not checked.
- Which 55 cosets Código used is not on the page, so how this code relates to Código's (whether it contains 55 of the same cosets) is not known.
- Our reading of the matrix in the page's HTML comment as [I6 | A] is an interpretation; the claim does not depend on it, because the object is checked directly.
