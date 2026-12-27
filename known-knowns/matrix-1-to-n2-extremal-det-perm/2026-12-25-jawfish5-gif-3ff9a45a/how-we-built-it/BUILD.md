# Build

Search program: sa.c, a C program for local search over arrangements of a fixed multiset in an n x n matrix. Arguments: mode n seedfile seconds T0 T1 seed outprefix [randstart]. Mode 2 minimises the permanent, mode 1 maximises it; permanents are computed exactly by Ryser with Gray-code updates on __int128. With the environment variable ILS=k it runs steepest-descent pair swaps with random kicks; with TABU=t it runs tabu search over pair swaps.

Compile:

    gcc -O2 -o sa sa.c -lm

The seed file is the p1 reference matrix (the primes placed in the rank pattern of the A350565(7) record matrix). Each run stops on its wall-clock limit and writes outprefix.best: a leading line with the best permanent, then the matrix.

Run logs (verbatim):

- logs/P1min_b.log: ILS mode=2 n=7 seed=25891882449166752 best=25858416181497744 evals=4941552 rounds=581
- logs/P1min_c.log: ILS mode=2 n=7 seed=25891882449166752 best=25858416181497744 evals=10760400 rounds=1354
- logs/P1min_e.log: ILS mode=2 n=7 seed=25858416181497744 best=25858416181497744 evals=10271184 rounds=1886

The witness object/A350858_7_matrix.txt is the best matrix of these runs with its leading permanent line removed and trailing spaces stripped.
