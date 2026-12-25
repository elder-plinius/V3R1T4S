# How we found it

contributor text, unverified

1. We scored every public packing we could find for this cell and used the lowest value as the bar.
2. We searched among unions of 16 orbits of a cyclic group of order 3 acting on C^5 with characters (0,0,0,1,2). That leaves 16
   vectors to optimise instead of 48. Each chain used 24 random starts, then replaced or shifted single orbits as long as it helped.
3. At least five chains with different seeds ended at the same value, 0.5337576. Linear programs on the true maximum gave
   0.5337573703. No published packing was used as a starting point.
4. What failed: the same search on 4x41 to 4x49 (without 4x45) and 5x46 stayed above the public values. Releasing the symmetry of this packing
   did not lower it further.
5. Control: about 1,230 random kicks of the two best public files, relaxed again, never came near this value (best 0.5347059).
