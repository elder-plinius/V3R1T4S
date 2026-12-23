# How we found it

contributor text, unverified

1. We scored every public packing we could find for this cell and used the lowest value as the bar.
2. We searched among unions of 7 free orbits and one fixed line of a cyclic group of order 3 acting on C^7 with characters (0,0,0,1,1,2,2). That leaves 8
   vectors to optimise instead of 22. Each chain used 24 random starts, then replaced or shifted single orbits as long as it helped.
3. In 70 seconds of search (379 chains, several group orders) at least 4 chains ended at the same value. Linear programs on the true maximum
   gave the last 1e-7 or less. No published packing was used as a starting point.
4. What failed in the same scan: 7x17, 6x43, 6x23, 6x21, 5x37, 5x35, 5x31, 5x46 and 4x41 to 4x49 (without 4x45) stayed above the public values.
5. Control: 4,042 random kicks of the best public file, relaxed again, never went below that file (best 0.3212470881).
