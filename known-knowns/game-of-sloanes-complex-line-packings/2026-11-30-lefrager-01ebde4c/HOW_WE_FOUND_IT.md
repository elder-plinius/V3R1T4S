# How we found it

*Contributor text, unverified.*

This came from a small study of which kinds of starting points lead a standard local optimiser to the best basins
of the Game of Sloanes landscape, on five cells: (3,33), (3,34), (4,24), (5,31) and (4,44).

1. **Random starts first.** 24,000 random starts per cell, each polished (log-sum-exp smoothing, augmented
   Lagrangian minimax, then active-set SLSQP), and the end point labelled by a basin signature (coherence to 1e-8,
   number of active pairs, sorted contact degrees). No cell saturated: about a thousand distinct basins in d = 3 and
   tens of thousands in d = 4 and 5. On (4,44), no random start reached the table's record; the best found was a
   known basin 5.7e-8 above it.
2. **Families of starts.** About 3,400 starts per cell in families: random (control), the table's record plus
   noise of amplitude 0.03 to 0.5, the (d, n+1) record minus one vector, the (d, n-1) record plus one vector, cyclic
   group orbits, and Weyl-Heisenberg orbits.
3. **What worked.** Only small perturbations (amplitude 0.03 to 0.1) of a good basin did better than random: most
   of them ended below the 1st percentile of the random starts, and they were almost the only source of new basins
   that were both rare and good. Neighbour and symmetric starts did worse than random on these cells.
4. **The (4,44) packing.** Among the 240 perturbations of amplitude 0.03 of `4x44_hlc.txt`, one ended in a
   neighbouring basin of coherence 0.6302826113, 4.9e-8 below the table value. It has 250 active pairs, like the
   record, but a different contact-degree sequence, so it is not the record re-polished: polishing the record without
   noise stays on the record (SLSQP alone) or goes up (the full chain). 960 further perturbations of the new packing
   (amplitude 0.01 to 0.1) found it again 3 times and nothing lower.

There was no pre-registration for this search: it was exploratory. The claim rests on the object and the checker
only. We do not claim the packing is optimal.
