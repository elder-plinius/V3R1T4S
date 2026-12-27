# How we found it (contributor text, unverified)

Brief: the Cambridge Cluster Database Finnis-Sinclair Mo and Fe tables (N = 3..100, Elliott, Shibuta and Wales 2009) come
from one basin-hopping campaign. Open V3R1T4S PR #365 claims 11 sizes of these tables, none of them Fe_74.

What we did: we downloaded the live CCD FS_Fe and FS_Mo tables and point archives, calibrated the Finnis-Sinclair energy
on 10 randomly drawn posted point files of each metal (largest difference about 5e-11 eV), and wrote a compiled C solver
(how-we-built-it/fs.c) with the analytic gradient, L-BFGS local minimisation and basin hopping. For each unclaimed size
we ran three 32-second basin-hopping runs: from the posted structure of that N (inc), from the posted N-1 structure plus
one atom at the best surface site (grow), and from the posted N+1 structure with its highest-energy atom removed
(shrink). The batch covered 45 unclaimed Fe and Mo sizes, 135 runs, about 1.97 million local minimisations.

What worked: the Fe_74 shrink run (seed 74013, started from the posted Fe_75 structure, sha256 ac39030a...11b, with its
highest-energy atom removed; start energy -266.589137205749 eV) reported a new best -266.726084348286 eV at basin-hopping
step 2148, and finished at -266.7260843482857 eV after 21813 local minimisations. The Fe_74 inc and grow runs stayed at
the CCD value. The double-precision result was then polished with 40-digit Newton steps to a gradient norm of about
1e-33, giving object/Fe_74.txt (saved with 25 significant digits).

What failed: no Mo run beat its table by more than about 1e-10 eV. Three other Fe sizes beat the live table (Fe_75,
Fe_83, Fe_84), but Fe_75 was already published by Yang et al. 2018 and Fe_83 and Fe_84 are very likely the two structures
announced by Liu et al. 2016, so only Fe_74 is claimed here.

Reproducibility: basin hopping here is limited by wall-clock seconds, so the number of steps depends on machine speed and
load, and a rerun with the same seed may follow a different path. The certificate does not depend on the search: the
checker recomputes the energy, gradient, Hessian and margins from the coordinates alone.
