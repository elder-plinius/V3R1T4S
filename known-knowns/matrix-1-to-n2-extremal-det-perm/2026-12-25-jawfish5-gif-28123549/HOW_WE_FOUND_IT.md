# How we found it (contributor text, unverified)

The brief: partial win p1 of matrix-1-to-n2-extremal-det-perm asks, for A350859(7), for an explicit 7 x 7 matrix filled with the first 49 primes whose exact permanent is strictly larger than the reference obtained by putting those primes into the rank pattern of the A350566(7) record matrix.

What worked: the p1 reference matrix (permanent 706643486981929248) was used as the starting arrangement. Iterated local search followed by tabu search over pair swaps in how-we-built-it/sa.c, started from the p1 reference matrix. The search evaluates every candidate permanent exactly with Ryser's formula on 128-bit integers and writes its best matrix with the permanent on a leading line. The witness in object/A350859_7_matrix.txt is that best matrix without the leading line.

The run logs are in how-we-built-it/logs/. The witness permanent 734767410804026256 was then recomputed independently by a direct expansion over all 7! = 5040 permutations, by Ryser's formula and by Glynn's formula, and the reference 706643486981929248 was recomputed from the A350566(7) rank pattern.

Limits: the search is heuristic, so nothing here says 734767410804026256 is optimal.
