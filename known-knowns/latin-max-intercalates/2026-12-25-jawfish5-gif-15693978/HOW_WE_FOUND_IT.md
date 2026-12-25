# How we found it (contributor text, unverified)

The brief was the V3R1T4S target latin-max-intercalates: find an explicit Latin square of order n, 10 <= n <= 28 and n not 15 or 16, with strictly more intercalates than the largest bound listed for that n in OEIS A092237 and A307164, including their proving lists.

Setting the bar. We re-fetched the OEIS entries and proving lists and recounted the posted squares. The current A092237 proving list is a092237_3.txt, which is newer than the a092237_2.txt list cited by the bank, and it raises several orders (for example n = 23 to 2002). For n = 22 every source lists 1497, from the composite square (2x11) posted by Vatutin.

What the sweeps found. Reducing posted squares by reverse prolongation (the "LS N+1 -> N" route that the a092237_3.txt header itself names for its order-23 square) was tried for the posted squares up to order 32 and all six conjugates. At order 22 the best reduction came from the order-23 square of a092237_3.txt, reduced on symbol 8: an order-22 Latin square with 1515 intercalates, already above 1497. That was the only order in the sweep whose best reduction beat its bar. A separate sweep that prolonged posted squares along transversals stopped after sources of order 13 and is not part of this claim.

What worked. We wrote a randomized local search in C (how-we-built-it/code/ls_search.c) that keeps the square Latin and moves by Jacobson-Matthews chain steps and by cycle switches on rows and columns, scored by the intercalate count, with restarts from the best square found. Started from the 1515 square, a 4-thread run reached 1551 (how-we-built-it/logs/n22_push.log: all four threads report best 1551). A later single-thread rerun of 20 seconds from the same start also reached 1551, with a different square. Two independently written verifiers, one in C and one in Python, both count 1551 intercalates in the saved square and confirm it is Latin.

Limits. The local search is heuristic and randomized, so 1551 is a lower bound for A092237(22), not a maximum. The reduction sweep covered only the posted squares and conjugates we listed.
