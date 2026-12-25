# Build and search commands

Tools: gcc (C, pthreads, libm) and python3 (standard library only). No other requirements.

## 1. Starting square: reverse prolongation of the order-23 square of a092237_3.txt

how-we-built-it/code/reduce_prolongation.py is self-contained (standard library only; it parses the proving list itself). Download the proving list, then reduce its order-23 square on symbol 8:

    curl -sS -A "V3R1T4S-research-agent" -o a092237_3.txt https://oeis.org/A092237/a092237_3.txt
    python3 how-we-built-it/code/reduce_prolongation.py a092237_3.txt 23 8 rebuilt_start.txt

Observed output (the copy of a092237_3.txt fetched 2026-12-25T12:27:55Z, sha256 012160866db1a08a0f4f404e12b37638accf897e57137b5c3fa51e29d70122c5):

    source: order 23, listed a(23) >= 2002, intercalates = 2002
    symbol 8, deleted row 21, column 14: order 22 Latin, intercalates = 1515

followed by the 22 rows of the reduced square. rebuilt_start.txt is byte-identical to how-we-built-it/controls/start_n22_1515_from_a3_n23.txt. Of the 23 symbols of the order-23 square, only symbol 8 gives a Latin reduction.

## 2. Local search from the starting square

    gcc -O3 -march=native -pthread how-we-built-it/code/ls_search.c -o ls_search -lm
    ./ls_search how-we-built-it/controls/start_n22_1515_from_a3_n23.txt SECONDS THREADS 0 OUTPREFIX [RNGSEED]

Arguments: seed file, time limit in seconds, threads (at most 4), diag_mode (0 = general Latin squares, 1 = diagonal Latin squares), output prefix; the best square is written to OUTPREFIX_best.txt. The search is randomized.

The recorded run used 4 threads in general mode. Its log is how-we-built-it/logs/n22_push.log:

    thread 0 best 1551 iters 19563520
    thread 1 best 1551 iters 19729408
    thread 2 best 1551 iters 19644416
    thread 3 best 1551 iters 19589120
    BEST 1551 n 22 file runs/n22_push_best.txt

object/square_n22_1551.txt is not byte-identical to that run's best square (runs/n22_push_best.txt): the two files differ only by swapping rows 16 and 22 (1-based), an isotopism that preserves the exact 1,551 intercalate count. The exact time limit and RNG seed of the recorded run were not kept in the log. Because the search is randomized, a rerun can return a different square with 1551 intercalates; a single-thread rerun of 20 seconds from the same start did reach 1551 with a square different from the object. Check any output square with the verifiers in verify-it-yourself/.

## Files

- code/reduce_prolongation.py: reverse prolongation, as above.
- code/ls_search.c: the local search.
- controls/start_n22_1515_from_a3_n23.txt: the order-22 starting square with 1515 intercalates.
- controls/baseline_a092237_n22_1497.txt: the order-22 square posted for a(22) >= 1497 in a092237_3.txt (identical to the posted square), used by the checker as the standing baseline.
- logs/n22_push.log: the recorded local-search log.

No PREREG.md was written before the search, so none is included.
