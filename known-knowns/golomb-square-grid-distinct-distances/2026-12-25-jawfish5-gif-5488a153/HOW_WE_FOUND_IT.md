# How we found it (contributor text, unverified)

The brief: main win (A) of golomb-square-grid-distinct-distances asks, for some n from 15 to 26, for an explicit set of n points of the k x k lattice grid with all mutual distances distinct and with k strictly below the live best known upper bound for A193838(n).

What worked: a compiled C local search (how-we-built-it/golomb_grid.c) that places n points in a k x k grid and tries to drive the number of repeated squared distances to zero, with restarts, annealing-style moves and small repair searches. Starting from the known contest configurations and nearby grid sizes, the search was run for n = 15..26. For n = 20 and k = 32, one below the live bound 33, it found a placement with no repeated squared distance (how-we-built-it/logs/best_n20_k32.txt).

The witness object/A193838_20_k32.txt is that placement in canonical position. It was then checked by two independent exact-integer verifiers (verify-it-yourself/verify_py.py and verify-it-yourself/verify_c.c).

Limits: the search is heuristic, so nothing here says 32 is optimal, and no exact value of A193838(20) is claimed.
