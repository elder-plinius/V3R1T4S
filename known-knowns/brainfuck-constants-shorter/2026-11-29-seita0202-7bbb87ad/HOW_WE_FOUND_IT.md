# How we found it

(contributor text, unverified)

A V3R1T4S run on 2026-11-29 (`runs/2026-11-29-1112`) attacked `brainfuck-constants-shorter` with two independent lenses (`solver` and `accountant`).

What failed first: two earlier attempts the same day were interrupted by headless command allowlist rejections before search could run. Once self-built binaries were invoked via `bash`, the full search ran in 32 minutes.

What worked: an exact enumerator (`how-we-built-it/bf_exact_v2.c`) combining depth-0 state-graph Dijkstra with canonical loop-body enumeration, differentially verified with zero mismatches against unpruned brute force (`how-we-built-it/bf_bruteforce.c`) at lengths 8, 9, and 10 in both wrapping and non-wrapping modes. It computed exact strict 8-bit non-wrapping optima for 82 of 256 constants up to length 19. The winning program `+[->++++++[+<]>--]>` uses a parity-controlled cascade (`1 -> 5 -> 19 -> 68 -> 238`) in 19 instructions, 5 cells, 906 steps, leaving a clean tape `[0, 0, 0, 0, 238]`. A second independent lens (`accountant`, sweeping cascade templates alongside exact 2-cell and 3-cell flat-loop lower bounds) independently rediscovered the exact same 19-instruction program, and a 10M-step abort audit (`how-we-built-it/bf_audit.c`) found no shorter program at length 18.

Because the initial run executed inside an offline sandbox, live table comparison initially stopped at `PENDING TABLE CHECK` (`PROMISING`). A human-side single plain fetch of `https://esolangs.org/wiki/Brainfuck_constants` on 2026-11-29 (`11:54:08Z`, HTTP 200, byte-identical to the `2026-11-03` repository snapshot) supplied the live table evidence, after which a full three-skeptic fresh-context panel (`REPRODUCE`, `NOVELTY`, `CRITERION`) audited the claim independently and all three skeptics passed, yielding `CONFIRMED_PARTIAL` at the honesty gate.
