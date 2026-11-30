# How we found it

(contributor text, unverified)

A V3R1T4S run on 2026-11-29 (`runs/2026-11-29-1112`) attacked `brainfuck-constants-shorter` with two independent lenses (`solver` and `accountant`).

What failed first: two earlier attempts the same day were interrupted by headless command allowlist rejections before search could run. Once self-built binaries were invoked via `bash`, the full search ran in 32 minutes.

What worked: an exact enumerator (`how-we-built-it/bf_exact_v2.c`) combining depth-0 state-graph Dijkstra with canonical loop-body enumeration, differentially verified with zero mismatches against unpruned brute force (`how-we-built-it/bf_bruteforce.c`) at lengths 8, 9, and 10 in both wrapping and non-wrapping modes. At length 18 (`exact_18_nonwrap.txt`) it discovered `+[->++++[>+<<]>-]>` for `n = 183`, a parity-controlled multi-cell cascade (`(1,0) -> (3,1) -> (9,2) -> (25,5) -> (68,13) -> (183,34)`) halting in 18 instructions, 7 cells (`0..6`), 1083 steps, with final pointer cell 5 holding `183` and one residue cell (`cell 6 = 34`, permitted by both the bank criterion and the esolangs page conventions). A second independent lens (`accountant`, sweeping cascade templates alongside exact 2-cell and 3-cell flat-loop lower bounds) independently rediscovered `n = 183` at length 18, and a 10M-step abort audit (`how-we-built-it/bf_audit.c`) at length 18 found no shorter program among step-cap aborts.

Because the initial run executed inside an offline sandbox, live table comparison initially stopped at `PENDING TABLE CHECK`. A human-side single plain fetch of `https://esolangs.org/wiki/Brainfuck_constants` on 2026-11-29 (`11:54:08Z`, HTTP 200, byte-identical to the `2026-11-03` repository snapshot) supplied the live table evidence, after which a dedicated three-skeptic fresh-context panel (`REPRODUCE`, `NOVELTY`, `CRITERION`) audited the `n = 183` claim independently and all three skeptics passed, yielding `CONFIRMED_PARTIAL` at the honesty gate.
