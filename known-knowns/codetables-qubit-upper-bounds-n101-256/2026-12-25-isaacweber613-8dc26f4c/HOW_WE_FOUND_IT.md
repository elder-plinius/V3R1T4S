# How we found it (contributor text, unverified)

This continuation descends six k=1 leads left by our previous run. For [[189,1]] (live table lower
37, upper 63), an exact shadow-LP certificate at the live upper bound already existed; we ran the
same exact LP at d = 62, 61, ... until the first feasible d, using 1536-bit Phase-1 simplex
with window 8 and standard-library integer and Fraction checkers. The strongest infeasible d is
62, so the upper bound is at most 61 (gain 2).
Propagation closure at (189,1) is 63 on the live table and 63
after adding the 68 accepted known-knowns values and the 1355 Hexagon updates, so the improvement is
not propagation-implied. No claim on this cell was found in the 68 accepted packages, the 597 open
PR snapshot, or TROPHY_CASE.md. The solver and checker approach follows the accepted verexxi package
for [[154,1]]; search and write-up were produced by AI agents.
