# How we found it (contributor text, unverified)

The brief was partial win p1 of the V3R1T4S target latin-max-intercalates: find a diagonal Latin square (both diagonals transversals) of order n, 10 <= n <= 28 and n not 15 or 16, with more intercalates than the live OEIS A307164 bound for that n. For n = 22 that bound is 887.

What failed. We first tried to turn the order-22 Latin square with 1,551 intercalates from the main search into a diagonal Latin square using only row and column permutations, which keep the intercalate count, trying all six conjugates. The recorded attempt (how-we-built-it/logs/diag_iso.log, 90 seconds) found none. A diagonal-mode local search started from that 1,551 square reached only 460 (how-we-built-it/logs/n22_diag_from_1551.log).

What worked. The same local search in diagonal mode (how-we-built-it/code/ls_search.c, diag_mode 1, which subtracts a large penalty for each repeated symbol on either diagonal) was started from the order-22 diagonal Latin square with 887 intercalates posted in a307164_5.txt. A 2-thread run reached 1,069 (how-we-built-it/logs/n22_diag_from_d5.log: thread 0 best 1011, thread 1 best 1069). Two independently written verifiers, one in C and one in Python, both confirm that the saved square is Latin, that both diagonals are transversals, and that it has 1,069 intercalates.

Limits. The local search is heuristic and randomized, so 1,069 is a lower bound for A307164(22), not a maximum. Shorter reruns from the same starting square reached lower values (for example 971 and 973 in 60-second 2-thread reruns), so the result depends on the run length and the random seeds.
