# How we found it

contributor text, unverified

1. We scored every public packing we could find for this cell and used the lowest value as the bar.
2. We searched among unions of 5 orbits of a cyclic group of order 16 that acts on C^16 with all 16 characters. That leaves 5
   vectors to optimise instead of 80. Each chain used 12 random starts, then replaced or shifted single orbits as long as it helped.
3. One chain reached 0.2342348771. A second chain with another seed reached 0.2344665, also below the bar. More orbit
   replacements and two linear programs on the true maximum gave 0.2342346774. No published packing was used as a starting point.
4. What failed: non-cyclic groups of order 16 and the group of order 8 stayed above the bar. So did every symmetric search we
   tried for 50 lines in C^5, which was the first target of this run.
5. Control: 350 random kicks of the two best public files, relaxed again, never came near this value (best 0.2346042).
