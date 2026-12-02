# HOW WE FOUND IT

*Contributor text, unverified (the machine-verified statements are in README.md
and verify-it-yourself/).*

The target is the HP lattice-protein-folding benchmark set (Thachuk et al. 2007);
the quarry's open surface is the 2D-triangular lattice, where the published tables are small
and, for sequences longer than 64, single-source.

Earlier nights (2026-11-25..27, our own basin-hopping folders v1-v3) had reached S1-9 -99
(packaged 2026-11-27) and stalled one to six contacts above every other bar. The 2026-11-27
profile showed why: v3 mixed big regrowths ("hops") with descent moves at random, so a hop was
followed by only about ten descent iterations before the next hop destroyed it, and an inherited
inner random restart threw the compact core away every four million iterations. It was not a
basin-hopping at all.

v4 (hpfold_tri4.c) is a real iterated local search: a best-of-8 big-window regrowth hop with a
compactness-biased order, then a FULL strict quench (corner flips, two-residue pulls, end moves,
crankshafts, the 12 lattice pivot symmetries applied to a head or tail arm, best-of-4 small
regrowth) until 1,500 consecutive failures or 40,000 iterations, then "accept the basin if it is
not worse", reheat-to-best after five rejections; seeded runs never random-restart. Gates G1-G5
(lattice symmetries, checker controls, an assert that after every accepted move the incremental
energy equals a full recount and every bond is a unit step, pivots re-checked by the checker, a
completion sampler) caught two real bugs before any scored run: an energy recount taken before the
pivot coordinates were installed, and a typo in the regrowth completion test that accepted
non-adjacent last steps.

The scheduled session froze PREREG.md (04:01:39Z) and PREREG.v2.md (04:17:20Z, after the
contrarian lens decoded the bar paper's own Figure 9 and found its S1-7 drawing is a -71
conformation), launched the scored runs, built the claim packets at 04:44Z, and was killed by an
API rate limit at 04:45Z one minute after launching the first panel wave. The runs kept going to
their caps. In the resume session the human's fresh 08:21Z panels were read: they passed the
physics of every object but failed two packets on procedural defects (no sequence file, a copied
bar), found a second published table (Fefelova et al. 2021) that moves the S1-7 and S1-8 bars, and
surfaced an eight-move "triangular" table (Dubey, Balaji, Kini & Sathish Kumar 2018). The packets were rebuilt with
explicit bars, machine-checked sequence files and every published number for the cell listed,
and all four cells were re-panelled in fresh contexts before gating.

This cell was untouched since 2026-11-26 (our best -35). In the second wave of the night
(launched 04:42:58Z, a minute before the session was interrupted) a run seeded from the -35
reached -42 at 714 s, and a second run from a random start reached -42 at 292 s with a different
conformation (object/second_run_v4_s1_6_b.best.txt, corroboration only). The best published value
is -41: the E* column of the Bouroubi-Boumedine table and the CLONALG+DE best of Fefelova et al.
2021; GALSTS itself lists -40. The -42 conformation is a strict local optimum under the complete
v4 neighbourhood.