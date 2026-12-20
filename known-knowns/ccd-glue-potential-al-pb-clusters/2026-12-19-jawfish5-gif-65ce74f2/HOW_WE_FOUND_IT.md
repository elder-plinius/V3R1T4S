# How we found it (contributor text, unverified)

Brief: the Cambridge Cluster Database glue aluminium table (N = 3..190, Doye 2003) and glue lead table
(N = 3..160, Doye and Hendy 2003) come from basin-hopping campaigns. Open V3R1T4S PR #1223 claims only Pb_121.

What we did: we downloaded the live CCD Al and lead glue tables and point archives (2026-12-19T17:50:47Z) and the
GMIN potential sources Alglue.f and Pbglue.f, and calibrated a Python implementation of both potentials on every
posted point file (largest difference about 5e-7 eV, the 6-decimal table rounding, apart from the slightly
unrelaxed posted Pb_116). We wrote a compiled C solver (how-we-built-it/glue_hunt.c, constants in glue_params.h)
with the analytic gradient and L-BFGS local minimisation. It agreed with the Python energies to 1.1e-13 eV.
We then ran one capped sweep over 96 unclaimed sizes: 48 Pb (low-symmetry sizes in N = 115..160 except 121, plus
sizes in N = 81..114 with the largest second-difference anomalies) and 48 Al (low-symmetry sizes in N = 150..190,
plus sizes in N = 90..149 with the largest second-difference anomalies). Each size got 20 seconds on one of 8 cores
(241 s wall-clock, 82,719 local minimisations). Each run started from the posted structure and tried: the other
metal's posted structure of the same N, rescaled; the posted N-1 structure plus one atom on surface sites; the
posted N+1 structure with one atom removed; surface-atom relocations; hemisphere twists; basin hopping at several
temperatures; and Deaven-Ho cut-and-splice crossover between a pool of low minima.

What worked:
- Pb_120 (seed 20261258, 2242 local minimisations): the best structure came from the Deaven-Ho crossover stage,
  -196.742914732 eV, 0.381387 eV below the posted value.
- Al_123 (seed 20261306, 331 minimisations), Al_104 (seed 20261312, 475 minimisations) and Al_130 (seed 20261313,
  290 minimisations): each best structure came from the N+1 stage (posted N+1 structure with one atom removed),
  at -362.144488731, -303.610482196 and -383.921310945 eV.

The double-precision results were polished with Newton steps using the analytic Hessian and checked in 45-digit
arithmetic, giving the four files in object/. The posted structures were polished the same way, giving the four
files in the-record-we-beat/.

What failed: the other 92 sizes in the sweep did not beat their table by more than 1e-4 eV. Pb_106 came out
0.000078 eV lower, below the margin, so it is not claimed.

Reproducibility: the search is limited by wall-clock seconds, so step counts depend on machine speed and load, and
a rerun with the same seed may follow a different path. The certificates do not depend on the search: the checker
recomputes energies, gradients, Hessians and margins from the coordinates alone.
