# How we found it

(contributor text, unverified)

A V3R1T4S run on 2026-11-29 (`runs/2026-11-29-1112`) attacked `brainfuck-constants-shorter` with two independent lenses (`solver` and `accountant`).

What failed first: two earlier attempts the same day were interrupted by headless command allowlist rejections before search could run. Once self-built binaries were invoked via `bash`, the full search ran in 32 minutes.

What worked: an exact enumerator (`how-we-built-it/bf_exact_v2.c`) combining depth-0 state-graph Dijkstra with canonical loop-body enumeration, differentially verified with zero mismatches against unpruned brute force (`how-we-built-it/bf_bruteforce.c`) at lengths 8, 9, and 10 in both wrapping and non-wrapping modes. At `max_len = 18` in strict 8-bit non-wrapping mode (53.48 seconds across 12 threads, evaluating 726,877,657 loop bodies), it discovered `>++[>++++<[-<]>>]>` for `n = 176` (`exact_18_nonwrap.txt`). The program uses a 7-phase sliding-window recurrence driven by a backward-decrementing zero-sentinel scan `[-<]` (cell 0 is read twice as an unmodified zero-sentinel, cells 1..9 are modified, values remain in `0..176`), halting in 1456 steps at cell 9 holding `176` with one residue cell (`cell 7 = 17`). A second independent lens (`accountant`, sweeping cascade templates alongside exact 2-cell and 3-cell flat-loop lower bounds) also found `n = 176` at length 18, and a 10M-step abort audit (`how-we-built-it/bf_audit.c`) confirmed zero additional halting improvements among the 26,561 step-cap aborts at length 18.

Because the initial run executed inside an offline sandbox, live table comparison initially stopped at `PENDING TABLE CHECK`. A human-side single plain fetch of `https://esolangs.org/wiki/Brainfuck_constants` on 2026-11-29 (`11:54:08Z`, HTTP 200, byte-identical to the `2026-11-03` repository snapshot) supplied the live table evidence, after which this candidate was staged separately and audited by a full three-skeptic fresh-context panel (`REPRODUCE`, `NOVELTY`, `CRITERION`); all three skeptics passed, yielding `CONFIRMED_PARTIAL` at the honesty gate.
