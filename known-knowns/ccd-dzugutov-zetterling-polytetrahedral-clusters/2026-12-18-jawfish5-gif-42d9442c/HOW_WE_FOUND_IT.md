# How we found it (contributor text, unverified)

Brief: the Cambridge Cluster Database modified-Dzugutov table (N up to 250) comes from one seeded basin-hopping campaign
published in 2001. On 3 Dec 2026 T. V. Nguyen published lower structures for 42 modified-Dzugutov sizes, including
N = 132 to 137, but not N = 138, whose CCD entry stayed at -353.530975.

What we did: we built a combined bar from the CCD table, Nguyen's dataset, V3R1T4S PR #375 and Olivier's Zenodo deposit,
and ran a compiled C solver (how-we-built-it/dz_sweep.c) over modified-Dzugutov sizes. For each size the solver first tries
grafting atoms onto the N-1 and N-2 structures and etching atoms from the N+1 and N+2 structures, then relocates surface
atoms, then runs basin hopping (moves of high-energy atoms to surface pockets, block twists, random shakes, Metropolis
acceptance) with L-BFGS relaxation.

What worked: in the first sweep (18 s of basin hopping per size, seed 10007 + 31 N, so seed 14285 for N = 138), the N = 138
run started from the polished CCD N = 138 structure (-353.5309754736) and reported
"N=138 startE=-353.5309754736 bestE=-353.6521129005 gain=0.121137 src=bh". The label src=bh means the best structure was
first reached during the basin-hopping phase, not by the graft, etch or relocation phases. The winning structure was
therefore found by basin hopping in dz_sweep.c; it is not a direct graft of Nguyen's N = 137. Nguyen's N = 136 and N = 137
structures and the CCD N = 139 and N = 140 structures were neighbour inputs for the graft and etch phases, and their
relaxed results can enter the pool that basin hopping samples from time to time.

Polishing: the double-precision basin-hopping result was polished with 30-digit arithmetic to gradient norm about 1e-24,
giving object/mDzugutov_138.txt.

Reproducibility: a later rerun with seed 7 and 120 s of basin hopping, with the same inputs, again reported
bestE=-353.6521129005 src=bh, and its output has the same pair-distance spectrum as the object (largest difference about
3.7e-7 before polishing). Reruns with seed 7 for 60 s, and with seeds 12345 and 14285 for 60 s or 120 s, did not reach it
(they stayed at the CCD value or reached -353.5447342973). An earlier rerun of N = 138 also stayed at the CCD value, so
finding it depends on the seed and on timing and machine load. See how-we-built-it/README.md.

What failed: the same sweep over the other searched sizes matched the combined bar without beating it.
