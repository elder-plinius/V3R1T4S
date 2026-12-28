# Build notes: A193838(20) <= 32

- Search program: how-we-built-it/golomb_grid.c (compiled C, multi-threaded local search). Usage: `golomb_grid n k seconds [threads] [seed_file]`.
- Method: repeated restarts from random placements or from a perturbed seed placement, simulated-annealing style moves of one point to an empty cell, with the energy E equal to the number of repeated squared distances (plus penalties), and small repair searches when E is small. A placement with E = 0 and n distinct points inside the k x k grid is a solution.
- Output of the search: how-we-built-it/logs/best_n20_k32.txt, the best placement written by the search for n = 20, k = 32. The canonical witness object/A193838_20_k32.txt lists the same 20 points, translated to canonical position (min x = 0, min y = 0) and sorted.
- The search output is not trusted by itself: the witness is checked by the two independent verifiers in verify-it-yourself/.
