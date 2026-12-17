# Gate

status: CONFIRMED_PARTIAL

confirmed_scope: For the 22 cells in objects/ties_step_unbounded.tsv with bars 1 to 11, exhaustive enumeration of every canonical, wrapping, 8-bit, no-I/O program of length at most 10 whose pointer never goes left of the origin shows that none halts with the listed value at the final pointer at any step count in fewer instructions than the bar, and a program of exactly the bar length does, subject to the 2^-128 cycle-detection collision bound.

## Panel

- reproduce.md: pass true. Own checker from the definition; 22/22 witnesses at exact bar length; own DP reproduces 2,067,601 and 9,811,237; counters and cap decisions byte-identical; own exact cycle decider proves the 10 cap hitters non-halting; two runs of each tool identical; as an extra control, an enumeration including `,` over 16,487,794 programs found no shorter counterexample.
- novelty.md: pass true. Both pages fetched once, HTTP 200. `crunchfuck-5.c` has `static int max_steps = 5000` with a plain cutoff and no cycle detection; the page shows raising the cap to 1,000,000 yields shorter strings, so the bound is load-bearing. The step-unbounded statement strictly beats it. No recent literature or code covers it.
- criterion.md: pass true for exhaustive-optimality, with the scope above. Full criterion not met by design.

## Honesty notes

- The 205,758 `loop_state` and 52,860 `loop_front` verdicts rest on a 128-bit Zobrist repeat and a window repeat, not exact_t. Residual false-positive risk about 2^-128, now named in the scope sentence. The step-unbounded conclusion does not depend on them for late halts: the only programs that could hide one are the 10 cap hitters, all decided exactly.
- `exact_t` reads `p == 0` as left-of-origin without adding `base`. No slide occurs on the deciding path of any of the 10, and no ILLEGAL or UNRES arose, so the verdicts stand.
- The class excludes I/O, and that is named in the scope.
