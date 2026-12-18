# How we found it

contributor text, unverified

The brief was the bank target binary-polynomial-multiplication-gates: a circuit for some n <= 100 with fewer AND/XOR gates than the best published one. All 99 Find-Peralta circuits (n = 2..100) were recounted and verified first; every count matched their Table 5.

Each of these circuits has three layers: XORs of inputs, one AND per product, then XORs of products. The first layer was already tight (one XOR per distinct non-unit form), and the products were linearly independent, so the only slack was in the last layer. A randomised Paar common-subexpression elimination rebuilt that layer from its 0/1 matrix while keeping the top layer and the products. For n = 18 it went from 204 to 199 XORs, giving 433 total versus 438. The same method gave smaller gains for a few other n. For n >= 46 it was worse than the published circuits, because a greedy rebuild from scratch loses their recursive structure. A set-based local search did not improve n = 18 further in a few minutes.

The claim is the saved 433-gate program, not the search procedure.
