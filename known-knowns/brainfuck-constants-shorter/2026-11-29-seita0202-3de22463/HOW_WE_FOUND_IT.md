# How we found it

(contributor text, unverified)

A V3R1T4S run on 2026-11-29 (`runs/2026-11-29-1112`) attacked `brainfuck-constants-shorter` with two independent lenses (`solver` and `accountant`).

What failed first: two earlier attempts the same day were interrupted by headless command allowlist rejections before search could run. Once self-built binaries were invoked via `bash`, the full search ran in 32 minutes.

What worked: an exact enumerator (`how-we-built-it/bf_exact_v2.c`) in the `solver` lens combining depth-0 state-graph Dijkstra with canonical loop-body enumeration, differentially verified with zero mismatches against unpruned brute force (`how-we-built-it/bf_bruteforce.c`) at lengths 8, 9, and 10 in both wrapping and non-wrapping modes, and audited for step-cap aborts at 10M steps with `how-we-built-it/bf_audit.c` (26,561 aborts audited at length 18 with zero improvements). In its length-18 non-wrapping run (`exact_18_nonwrap.txt`, elapsed 53.477s across 726,877,657 evaluated bodies), it discovered the 18-instruction program `>>+[>++<[-<<]>>>]>`, which uses a 3-cell sliding-window recurrence driven by the inner `[-<<]` loop to halt in 18 instructions, 24 cells (pointer span `0..23`, 22 modified cells spanning `2..23`), 6012 steps, peak cell value `108`, with final pointer cell 22 holding `90` and nonzero residue in cells `20 = 14` and `23 = 108` (permitted by both the bank criterion and the esolangs page conventions).

Because the initial run executed inside an offline sandbox, live table comparison initially stopped at `PENDING TABLE CHECK`. A human-side single plain fetch of `https://esolangs.org/wiki/Brainfuck_constants` on 2026-11-29 (`11:54:08Z`, HTTP 200, byte-identical to the `2026-11-03` repository snapshot) supplied the live table evidence, after which this candidate was staged as a single-constant `solution_claim` for `n = 90` under the bank's main success criterion and audited by a full three-skeptic fresh-context panel (`REPRODUCE`, `NOVELTY`, `CRITERION`). All three skeptics passed, yielding `CONFIRMED_SOLUTION` at the honesty gate.
