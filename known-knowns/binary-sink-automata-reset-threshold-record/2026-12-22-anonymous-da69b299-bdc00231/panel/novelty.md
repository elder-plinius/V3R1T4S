context: hermes headless run (hermes -z)
url: https://arxiv.org/abs/2508.15655 (v4, last revised 13 Jan 2026; abs page HTTP 200 at 2026-12-22T17:25:21Z; item B1 read from https://arxiv.org/pdf/2508.15655v4, HTTP 200 at 2026-12-22T17:25:58Z)
quoted_value: "For automata with two input letters, the best currently known lower bound for the maximum reset threshold of n-state synchronizing automata with zero is 1/4 n^2 + 2n - 9. This bound is attained for n = 4 (mod 12), starting from n = 16, by a series of automata presented in [9]."
fetched_at: 2026-12-22T17:25:21Z
published_best_n17: 97 (bank pitfall tail construction; Volkov B1's listed series give at most 94 at n = 17 -- Martugin [40] ceil(n^2/4 + 3n/2 - 4) = 94; the 1/4 n^2 + 2n - 9 series is only witnessed for n = 4 mod 12, and the formula value at 17 is 97.25, bar ceil = 98)
reason: object re-verified independently (subset BFS, first singleton at depth 99, 7173 reachable subsets, sink 11 fixed by both letters); 99 strictly exceeds 98 (bar) and 97 (best recorded at n = 17), so it is a record, not a tie; last-24-months arXiv hits (0.12055 n^3 upper bound 2026-12-19, Open Problems survey 2026-08-25) contain no higher n = 17 lower-bound value.
pass: true
