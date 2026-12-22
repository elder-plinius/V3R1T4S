# How we found it (contributor text, unverified)

Earlier runs looked at A15-type fragments with slow Python basin hopping and concluded that the crossover with the table's
polyicosahedral rows lay near N = 207. This run replaced the search with a compiled one (dls.c: relocate up to 14 atoms to the best
surface sites, peel and refill slices of up to 30 atoms, cut-and-splice, twist), about 25 times faster, and started it from cuts
of five bulk Frank-Kasper phases instead of older states. Sigma-phase cuts won by 1 to 2.8 at many sizes between 171 and 210.
N = 195 had the largest margin over every bar in PREREG.md. The posted N = 195 structure is a cut of the C15 phase.
What failed: starting from the posted structures at N = 195 (stays at the row), random spheres at N = 101, and C14, C15 and Z cuts.
The first description of the motif (160 of 195 atoms on a sigma crystal) was wrong; a skeptic showed that all 195 fit.
