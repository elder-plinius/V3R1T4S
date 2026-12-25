# How we found it (contributor text, unverified)

The brief was the V3R1T4S target diagonal-latin-square-spectra-vatutin: find an explicit diagonal Latin square of order n (10 <= n <= 28) that strictly improves one listed cell of Vatutin's OEIS proving lists, here the minimum number of intercalates in a diagonal Latin square (A307163). This package claims only A307163(16).

Setting the bar. We fetched the OEIS A307163 entry and its proving list a307163_4.txt, which give a(16) <= 2, and Eduard I. Vatutin's own live proving list https://evatutin.narod.ru/A307163_proving_list.txt (last modified Nov 14 2026), which gives "n=16, a(16)<=2". The square posted there under that header is a diagonal Latin square with 2 intercalates when recounted, so the live bar for this cell is <= 2.

What worked. We wrote a randomized local search in C (how-we-built-it/ls_dls_search.c). It proposes cycle switches between two rows, two columns or two symbols, keeps a move only if the square is still a diagonal Latin square, and accepts or rejects it by simulated annealing on the intercalate count, with restarts from the best square and random kicks when stuck. Each run had a 12-second time limit. For n = 16 the recorded runs were seed 1608 (start 2, best 2), seed 1615 from the same start square (start 2, best 1, reached at iteration 1818400) and seed 1622 from the 1-intercalate square (start 1, best 1). The start square of seeds 1608 and 1615 is the square posted under "n=16, a(16)<=2" in Vatutin's proving list, a diagonal Latin square with 2 intercalates. The seed-1615 output is object/A307163_n16.txt.

What we could not fully reconstruct. No provenance gap: the start square of the seed-1615 run is the posted n = 16 square, which is kept in the package as how-we-built-it/controls/vatutin_proving_list_n16_2.txt.

Checking. Two independently written verifiers, one in C and one in Python, both confirm that the object is a 16 x 16 diagonal Latin square with exactly 1 intercalate, and both recount Vatutin's live baseline square as 2.

Limits. The search is heuristic and randomized, so 1 is an upper bound for A307163(16), not a minimum. The solver stops on wall-clock time, so the number of iterations, and hence the output, depends on machine speed: a 2-second rerun of the same seed returned 2 intercalates instead of 1. Any output square can be checked with the verifiers; the claim rests on the object file itself.
