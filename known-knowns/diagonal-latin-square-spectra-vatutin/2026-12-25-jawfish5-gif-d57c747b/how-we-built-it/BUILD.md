# Build and search commands

Tools: gcc (C, libm) and python3 (standard library only). No other requirements.

## The solver

how-we-built-it/ls_dls_search.c is the local search used. Usage:

    ls_dls_search n seed seconds mode infile outfile

mode 0 minimizes the number of intercalates. The input is n lines of n integers (0-based; a 1-based square is detected and shifted). The program keeps the square a diagonal Latin square: a proposed row, column or symbol cycle switch is rolled back if a row, a column, the main diagonal or the anti-diagonal stops being a permutation. Moves are accepted by simulated annealing with a repeating cooling schedule, and after 60000 iterations without improvement the search restarts from the best square with 2 to 7 random kicks. The best square is written to outfile. The run stops after the given wall-clock seconds. The pseudo-random generator is xorshift64 seeded from the seed argument, so for a fixed start square and seed the sequence of proposals is fixed; only the number of iterations depends on machine speed.

## Recorded chain for n = 18

The recorded runs used a 12-second limit. Their log is how-we-built-it/logs/recorded_log_18.txt:

    n=18 seed=1809 ... start reported as 8, best 4 (output saved as the intermediate square)
    n=18 seed=1816 ... start 9 (the n=18 square of OEIS a307163_4.txt), best 4
    n=18 seed=1823 ... start 4 (the intermediate square), best 3 (new best 3 at iter 4309873)

- how-we-built-it/controls/vatutin_proving_list_n18_6.txt: the square posted under "n=18, a(18)<=6" in https://evatutin.narod.ru/A307163_proving_list.txt (sha256 2e3fbac14678bfa60ecb64ab8dd7f80f8462e8fd2907cac2c695fe044b95ba53), 6 intercalates. It is the live baseline; it was not the start of the recorded chain.
- how-we-built-it/controls/intermediate_n18_4_seed1809.txt: the output of the recorded seed-1809 run (sha256 583012f7506ffba3baa41ec53773cfa74003550bb4f384c29449839c8106e1d6), 4 intercalates.
- object/A307163_n18.txt: the output of the recorded seed-1823 run (sha256 d57c747b27ec8c20a1c1178a15cbb57ef032dd569e716bbb61e15460a4e72a79), 3 intercalates.

Provenance gap: the recorded seed-1809 run reports a start count of 8, but its starting square was not kept. Rerunning seed 1809 from the n = 18 square of OEIS A307163/a307163_4.txt (9 intercalates) starts at 9 and does not reproduce the intermediate square (how-we-built-it/logs/rerun_seed1809_12s_from_oeis9.txt ends at 4 with a different square).

## Reproduce the object

From the package folder, build the solver in a folder outside the package:

    mkdir build && gcc -O2 how-we-built-it/ls_dls_search.c -o build/ls_dls_search -lm
    build/ls_dls_search 18 1823 12 0 how-we-built-it/controls/intermediate_n18_4_seed1809.txt build/out_1823.txt
    cmp build/out_1823.txt object/A307163_n18.txt && echo identical
    python3 verify-it-yourself/verify_dls_intercalates.py build/out_1823.txt

Observed on 2026-12-25 on the packaging machine (gcc 14.2.0), rerunning the solver compiled from this source. The rerun with the recorded 12-second limit gave:

    RESULT n=18 seed=1823 start=4 best=3 iters=5475328 acc=60607 valid=1 recount=3

with stderr improvement "new best 3 at iter 4309873", the same iteration as the recorded log, and cmp reported the output identical to object/A307163_n18.txt. A 45-second rerun also gave best=3 and an identical output (21302272 iterations).

Determinism: for a fixed start square and seed the trajectory is fixed, and the reruns follow the recorded improvement iteration exactly. The stopping point, however, depends on wall-clock speed. A 3-second rerun on the same machine stopped after 1213440 iterations, before iteration 4309873, and returned the start count 4 (RESULT ... start=4 best=4 iters=1213440 ...). So the recorded seed reproduces object/A307163_n18.txt byte for byte only when the run stops after iteration 4309873, where 3 is first reached; in the 45-second rerun (21302272 iterations) no better square appeared, but a still longer run could in principle find one. On a slower or busier machine, use a longer time limit and check the output. Whatever the output, the claim rests on the object file itself, which the verifiers in verify-it-yourself/ check directly.

A separate rerun of seed 1809 from Vatutin's live n = 18 square (6 intercalates) reached a different diagonal Latin square with 3 intercalates (how-we-built-it/logs/rerun_seed1809_12s_from_vatutin6.txt). It is not the claimed object and is not part of this claim.

Delete the build folder afterwards.

## Files

- ls_dls_search.c: the local search.
- controls/vatutin_proving_list_n18_6.txt: Vatutin's live posted n = 18 square (the baseline).
- controls/intermediate_n18_4_seed1809.txt: the start square of the seed-1823 run.
- logs/recorded_log_18.txt: the recorded log of the n = 18 runs.
- logs/rerun_seed1823_12s_from_intermediate4.txt, logs/rerun_seed1823_45s_from_intermediate4.txt, logs/rerun_seed1823_3s_from_intermediate4.txt, logs/rerun_seed1809_12s_from_oeis9.txt, logs/rerun_seed1809_12s_from_vatutin6.txt: logs of the reruns made while packaging.

No PREREG.md was written before the search, so none is included.
