# Build and search commands

Tools: gcc (C, libm) and python3 (standard library only). No other requirements.

## The solver

how-we-built-it/ls_dls_search.c is the local search used. Usage:

    ls_dls_search n seed seconds mode infile outfile

mode 0 minimizes the number of intercalates. The input is n lines of n integers (0-based; a 1-based square is detected and shifted). The program keeps the square a diagonal Latin square: a proposed row, column or symbol cycle switch is rolled back if a row, a column, the main diagonal or the anti-diagonal stops being a permutation. Moves are accepted by simulated annealing with a repeating cooling schedule, and after 60000 iterations without improvement the search restarts from the best square with 2 to 7 random kicks. The best square is written to outfile. The run stops after the given wall-clock seconds. The pseudo-random generator is xorshift64 seeded from the seed argument, so for a fixed start square and seed the sequence of proposals is fixed; only the number of iterations depends on machine speed.

## Recorded chain for n = 16

The recorded runs used a 12-second limit. Their log is how-we-built-it/logs/recorded_log_16.txt:

    n=16 seed=1608 ... start 2 (Vatutin's posted n=16 square), best 2
    n=16 seed=1615 ... start 2 (Vatutin's posted n=16 square), best 1 (new best 1 at iter 1818400)
    n=16 seed=1622 ... start 1 (the seed-1615 output), best 1

- how-we-built-it/controls/vatutin_proving_list_n16_2.txt: the square posted under "n=16, a(16)<=2" in https://evatutin.narod.ru/A307163_proving_list.txt (sha256 1bf9fafb74783d715053f2f4fb39d5fb72b837ae5f6b15f2cab7d061dd3ab55b), 2 intercalates; the same square is posted in OEIS A307163/a307163_4.txt.
- object/A307163_n16.txt: the output of the recorded seed-1615 run (sha256 5d1a2c52c4fe5752385d5ce95f9bb943120cdb6291d869f6795cc7c739ff06b6), 1 intercalate.

Provenance: the recorded seed-1615 run reports start=2, matching the posted square, and the rerun below reproduces the object from it.

## Reproduce the object

From the package folder, build the solver in a folder outside the package:

    mkdir build && gcc -O2 how-we-built-it/ls_dls_search.c -o build/ls_dls_search -lm
    build/ls_dls_search 16 1615 12 0 how-we-built-it/controls/vatutin_proving_list_n16_2.txt build/out_1615.txt
    cmp build/out_1615.txt object/A307163_n16.txt && echo identical
    python3 verify-it-yourself/verify_dls_intercalates.py build/out_1615.txt

Observed on 2026-12-25 on the packaging machine (gcc 14.2.0), rerunning the solver compiled from this source. The rerun with the recorded 12-second limit gave:

    RESULT n=16 seed=1615 start=2 best=1 iters=5082112 acc=53860 valid=1 recount=1

with stderr improvement "new best 1 at iter 1818400", the same iteration as the recorded log, and cmp reported the output identical to object/A307163_n16.txt. A 45-second rerun also gave best=1 and an identical output (31729664 iterations).

Determinism: for a fixed start square and seed the trajectory is fixed, and the reruns follow the recorded improvement iteration exactly. The stopping point, however, depends on wall-clock speed. A 2-second rerun on the same machine stopped after 1133568 iterations, before iteration 1818400, and returned the start count 2 (RESULT ... start=2 best=2 iters=1133568 ...). So the recorded seed reproduces object/A307163_n16.txt byte for byte only when the run stops after iteration 1818400, where 1 is first reached; in the 45-second rerun (31729664 iterations) no better square appeared, but a still longer run could in principle find one. On a slower or busier machine, use a longer time limit and check the output. Whatever the output, the claim rests on the object file itself, which the verifiers in verify-it-yourself/ check directly.

Delete the build folder afterwards.

## Files

- ls_dls_search.c: the local search.
- controls/vatutin_proving_list_n16_2.txt: Vatutin's live posted n = 16 square, the start square of the seed-1615 run.
- logs/recorded_log_16.txt: the recorded log of the n = 16 runs.
- logs/rerun_seed1615_12s_from_vatutin2.txt, logs/rerun_seed1615_45s_from_vatutin2.txt, logs/rerun_seed1615_2s_from_vatutin2.txt: logs of the reruns made while packaging.

No PREREG.md was written before the search, so none is included.
