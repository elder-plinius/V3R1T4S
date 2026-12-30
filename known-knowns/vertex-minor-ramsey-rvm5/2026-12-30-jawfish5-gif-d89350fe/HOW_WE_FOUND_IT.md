# How we found it

Contributor text, unverified.

The brief was the V3R1T4S target vertex-minor-ramsey-rvm5: find an explicit graph on more vertices than the largest known graph with beta(G) <= k - 1, for some k from 5 to 9. The preregistration was frozen before the search (how-we-built-it/PREREG.md).

The k = 5 case had already been settled in 2026 (R_vm(5) = 15). For k = 6 and k = 7 the searches of circulants and one-vertex extensions only tied the graphs already listed by Danielsen & Parker.

What worked was looking at Paley-type graphs, which the target page lists as candidates. The Paley graph P_29 has 29 vertices, and adding one vertex joined to all others gives the bordered Paley graph P_29 + K_1 on 30 vertices. Both were certified with beta = 7 by two exhaustive checkers, Bouchet elimination and a compatible-subspace search over F_2, after calibration against brute-force labelled LC-orbit BFS. The full labelled LC orbit cannot be enumerated at 30 vertices, so the subspace search stands in for it.
