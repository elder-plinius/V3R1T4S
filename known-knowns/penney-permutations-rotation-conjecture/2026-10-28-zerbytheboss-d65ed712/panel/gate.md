# Honesty Gate — `penney-permutations-rotation-conjecture`

status: CONFIRMED_PARTIAL
confirmed_scope: Partial win p1: exact finite-horizon certification that Bob's right cyclic rotation beats Alice's pattern with Pr(sigma precedes tau) < 1/2 across all 24 permutations in S_4 via exact big-integer certificates (A(H)+R(H))/H! < 1/2 at H <= 36; accompanied by exact two-sided rational intervals only for all 120 permutations of S_5 at H = 16 (p2 remains open because all 120 H=16 intervals contain 1/2).

## Gate Audit Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Independent exact consecutive-pattern DP recomputation of all 144 triples: all 24 S_4 certificates at H <= 36 and all 120 S_5 intervals at H = 16, plus rejection of (A+1, B, R-1) perturbation on 1234 at H=23).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Elizalde and Lin arXiv:2404.06585 left S_4 and S_5 uncertified beyond n=11; zero competing entries in TROPHY_CASE.md or open PRs).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Satisfies Partial Win p1 for all 24 permutations in S_4; S_5 H=16 intervals are labeled intervals only with p2 open).
- **Downgrade Checks**: Final status is CONFIRMED_PARTIAL (p1 only).
