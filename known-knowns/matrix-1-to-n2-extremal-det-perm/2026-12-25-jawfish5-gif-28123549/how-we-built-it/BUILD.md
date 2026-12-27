# Build

Search program: sa.c, a C program for local search over arrangements of a fixed multiset in an n x n matrix. Arguments: mode n seedfile seconds T0 T1 seed outprefix [randstart]. Mode 2 minimises the permanent, mode 1 maximises it; permanents are computed exactly by Ryser with Gray-code updates on __int128. With the environment variable ILS=k it runs steepest-descent pair swaps with random kicks; with TABU=t it runs tabu search over pair swaps.

Compile:

    gcc -O2 -o sa sa.c -lm

The seed file is the p1 reference matrix (the primes placed in the rank pattern of the A350566(7) record matrix). Each run stops on its wall-clock limit and writes outprefix.best: a leading line with the best permanent, then the matrix.

Run logs (verbatim):

- logs/P1max_b.log: ILS mode=1 n=7 seed=732335675285558192 best=734754394945747632 evals=10179456 rounds=542
- logs/P1max_c.log: ILS mode=1 n=7 seed=732335675285558192 best=734766353795375168 evals=11614176 rounds=931
- logs/P1max_d.log: ILS mode=1 n=7 seed=734766353795375168 best=734766353795375168 evals=10518144 rounds=1113
- logs/P1max_e.log: TABU mode=1 n=7 seed=734766353795375168 best=734767410804026256 evals=10219440 steps=8690

The witness object/A350859_7_matrix.txt is the best matrix of these runs with its leading permanent line removed and trailing spaces stripped.
