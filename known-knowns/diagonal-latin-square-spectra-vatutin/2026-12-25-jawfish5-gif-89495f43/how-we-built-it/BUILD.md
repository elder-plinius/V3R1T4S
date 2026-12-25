# Build and search commands

Tools: gcc (C, libm) and python3 (standard library only). No other requirements.

## The solver

how-we-built-it/ls_dls_search.c is the local search used. Usage:

    ls_dls_search n seed seconds mode infile outfile

mode 0 minimizes the number of intercalates. The input is n lines of n integers (0-based; a 1-based square is detected and shifted). The program keeps the square a diagonal Latin square: a proposed row, column or symbol cycle switch is rolled back if a row, a column, the main diagonal or the anti-diagonal stops being a permutation. Moves are accepted by simulated annealing with a repeating cooling schedule, and after 60000 iterations without improvement the search restarts from the best square with 2 to 7 random kicks. The best square is written to outfile. The run stops after the given wall-clock seconds. The pseudo-random generator is xorshift64 seeded from the seed argument, so for a fixed start square and seed the sequence of proposals is fixed; only the number of iterations depends on machine speed.

## Recorded chain for n = 21

The recorded runs used a 12-second limit. Their log is how-we-built-it/logs/recorded_log_21.txt:

    n=21 seed=2108 ... start 11 (Vatutin's posted n=21 square), best 7 (10 at iter 274973, 8 at iter 277477, 7 at iter 277805)
    n=21 seed=2115 ... start 11 (Vatutin's posted n=21 square), best 8
    n=21 seed=2122 ... start 7 (the seed-2108 output), best 7

- how-we-built-it/controls/vatutin_proving_list_n21_11.txt: the square posted under "n=21, a(21)<=11" in https://evatutin.narod.ru/A307163_proving_list.txt (sha256 3bd5c4690811f2c0fac59fed8c942043e3f49d98b2e9fe1d0fd4b4ac30b09fdc), 11 intercalates; the same square is posted in OEIS A307163/a307163_4.txt.
- object/A307163_n21.txt: the output of the recorded seed-2108 run (sha256 89495f43815acdc2f4b1aa6d79f5366192e7dd914d3b946ac948d025a93bded8), 7 intercalates.

Provenance: the recorded seed-2108 run reports start=11, matching the posted square, and the rerun below reproduces the object from it.

## Reproduce the object

From the package folder, build the solver in a folder outside the package:

    mkdir build && gcc -O2 how-we-built-it/ls_dls_search.c -o build/ls_dls_search -lm
    build/ls_dls_search 21 2108 12 0 how-we-built-it/controls/vatutin_proving_list_n21_11.txt build/out_2108.txt
    cmp build/out_2108.txt object/A307163_n21.txt && echo identical
    python3 verify-it-yourself/verify_dls_intercalates.py build/out_2108.txt

Observed on 2026-12-25 on the packaging machine (gcc 14.2.0), rerunning the solver compiled from this source. The rerun with the recorded 12-second limit gave:

    RESULT n=21 seed=2108 start=11 best=7 iters=3324928 acc=38109 valid=1 recount=7

with stderr improvements "new best 10 at iter 274973", "new best 8 at iter 277477", "new best 7 at iter 277805", the same iterations as the recorded log, and cmp reported the output identical to object/A307163_n21.txt.

Determinism: for a fixed start square and seed the trajectory is fixed, and the rerun follows the recorded improvement iterations exactly. The stopping point, however, depends on wall-clock speed, and the best square can keep changing along the trajectory. A 45-second rerun on the same machine went on past the recorded stopping point: "new best 6 at iter 10711845" (RESULT n=21 seed=2108 start=11 best=6 iters=13093888 ...). That later square is a different object and is not part of this claim.

So the recorded seed reproduces object/A307163_n21.txt byte for byte only when the run stops after iteration 277805 (where 7 is first reached) and before iteration 10711845 (where 6 is first reached). On a slower or busier machine, use a longer time limit and check the output; on a faster one, a long run may pass 7. Whatever the output, the claim rests on the object file itself, which the verifiers in verify-it-yourself/ check directly.

Delete the build folder afterwards.

## Files

- ls_dls_search.c: the local search.
- controls/vatutin_proving_list_n21_11.txt: Vatutin's live posted n = 21 square, the start square of the seed-2108 run.
- logs/recorded_log_21.txt: the recorded log of the n = 21 runs.
- logs/rerun_seed2108_12s_from_vatutin11.txt, logs/rerun_seed2108_45s_from_vatutin11.txt: logs of the reruns made while packaging.

No PREREG.md was written before the search, so none is included.
