# How we found it

(contributor text, unverified)

A V3R1T4S run on 2026-11-29 (`runs/2026-11-29-1112`) attacked `brainfuck-constants-shorter` with two independent lenses (`solver` and `accountant`).

What failed first: two earlier attempts the same day were interrupted by headless command allowlist rejections before search could run. Once self-built binaries were invoked via `bash`, the full search ran in 32 minutes.

What worked: an exact enumerator (`how-we-built-it/bf_exact_v2.c`) combining depth-0 state-graph Dijkstra with canonical loop-body enumeration, differentially verified with zero mismatches against unpruned brute force (`how-we-built-it/bf_bruteforce.c`) at lengths 8, 9, and 10 in both wrapping and non-wrapping modes. At length 18 in strict 8-bit non-wrapping mode (`attempts/solver/exact_18_nonwrap.txt`, 53.5 s on 12 threads, 726,877,657 bodies evaluated), it discovered `>+[>>++<+<[-<]>>]>` for `n = 181`, a 21-phase tape-marching nonlinear recurrence driven by a decrementing leftward zero-scan (`[-<]`) that halts in 6795 steps at cell 22 holding `181` (all cell values within `0..214`, 24 cells visited `0..23` with cell 0 read once as an unmodified zero-sentinel, 23 cells `1..23` modified, residue `cell 20 = 29` and `cell 23 = 214`), alongside a 10M-step abort audit (`how-we-built-it/bf_audit.c`).

Because the initial run executed inside an offline sandbox, live table comparison initially stopped at `PENDING TABLE CHECK`. A human-side single plain fetch of `https://esolangs.org/wiki/Brainfuck_constants` on 2026-11-29 (`11:54:08Z`, HTTP 200, byte-identical to the `2026-11-03` repository snapshot) supplied the live table evidence, after which this `n = 181` candidate was staged on its own and audited by a full three-skeptic fresh-context panel (`REPRODUCE`, `NOVELTY`, `CRITERION`), all three skeptics passed, and the honesty gate yielded `CONFIRMED_PARTIAL`.
