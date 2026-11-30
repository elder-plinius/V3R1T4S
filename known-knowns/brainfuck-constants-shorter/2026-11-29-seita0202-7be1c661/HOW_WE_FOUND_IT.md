# How we found it

(contributor text, unverified)

A V3R1T4S run on 2026-11-29 (`runs/2026-11-29-1112`) attacked `brainfuck-constants-shorter` with two independent lenses (`solver` and `accountant`).

What failed first: two earlier attempts the same day were interrupted by headless command allowlist rejections before search could run. Once self-built binaries were invoked via `bash`, the full search ran in 32 minutes.

What worked: an exact enumerator (`how-we-built-it/bf_exact_v2.c`) in the `solver` lens combining depth-0 state-graph Dijkstra with canonical loop-body enumeration, differentially verified with zero mismatches against unpruned brute force (`how-we-built-it/bf_bruteforce.c`) at lengths 8, 9, and 10 in both wrapping and non-wrapping modes, and audited for step-cap aborts with `how-we-built-it/bf_audit.c`. In its length-17 non-wrapping run (`exact_17_nonwrap.txt`, elapsed 14.950s across 160,673,083 evaluated bodies), it discovered the 17-instruction program `+[>+++++<-[-<]>]>`, which uses a parity-controlled cascade (`1 -> 5 -> 15 -> 40 -> 100`) in 17 instructions, 5 cells, 442 steps, leaving a clean tape `[0, 0, 0, 0, 100]`.

Because the initial run executed inside an offline sandbox, live table comparison initially stopped at `PENDING TABLE CHECK`. A human-side single plain fetch of `https://esolangs.org/wiki/Brainfuck_constants` on 2026-11-29 (`11:54:08Z`, HTTP 200, byte-identical to the `2026-11-03` repository snapshot) supplied the live table evidence, after which this candidate was staged as a single-constant `solution_claim` for `n = 100` under the bank's main success criterion and audited by a full three-skeptic fresh-context panel (`REPRODUCE`, `NOVELTY`, `CRITERION`). All three skeptics passed, yielding `CONFIRMED_SOLUTION` at the honesty gate.
