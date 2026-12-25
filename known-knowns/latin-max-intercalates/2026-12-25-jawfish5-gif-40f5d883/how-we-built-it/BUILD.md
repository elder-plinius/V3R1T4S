# Build and search commands

Tools: gcc (C, pthreads, libm). No other requirements.

## Starting square

how-we-built-it/controls/baseline_a307164_n22_887.txt is the order-22 diagonal Latin square posted for "n=22, a(22)>=887" in https://oeis.org/A307164/a307164_5.txt ("Way of finding: neighborhoods of special types of DLS", Eduard I. Vatutin, Feb 26 2025). It is identical to the posted square, and both verifiers confirm it is a diagonal Latin square with 887 intercalates.

## Local search in diagonal mode

    gcc -O3 -march=native -pthread how-we-built-it/code/ls_search.c -o ls_search -lm
    ./ls_search how-we-built-it/controls/baseline_a307164_n22_887.txt SECONDS 2 1 OUTPREFIX [RNGSEED]

Arguments: seed file, time limit in seconds, threads (at most 4), diag_mode (0 = general Latin squares, 1 = diagonal Latin squares), output prefix; the best square is written to OUTPREFIX_best.txt. The search is randomized.

The recorded run used 2 threads in diagonal mode. Its log is how-we-built-it/logs/n22_diag_from_d5.log:

    thread 0 best 1011 iters 3614720
    thread 1 best 1069 iters 3557376
    BEST 1069 n 22 file runs/n22_diag_from_d5_best.txt

object/square_n22_diag_1069.txt is byte-identical to that run's best square. The exact time limit and RNG seed of the recorded run were not kept in the log. Because the search is randomized, a rerun can return a different square, and shorter reruns reached less: three 60-second 2-thread reruns from the same start reached 971, 935 and 973. Check any output square with the verifiers in verify-it-yourself/, with the fifth argument `diagonal`.

## Other recorded attempts

- logs/diag_iso.log: attempt to make the order-22 square with 1,551 intercalates diagonal by row and column permutations, all six conjugates; none found in 90 seconds.
- logs/n22_diag_from_1551.log: diagonal-mode local search from that 1,551 square; best 460.

No PREREG.md was written before the search, so none is included.
