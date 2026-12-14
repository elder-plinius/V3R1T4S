# HOW WE FOUND IT

*Contributor text, unverified (the machine-verified statements are in README.md
and verify-it-yourself/).*

The target is the HP lattice-protein-folding benchmark set (Thachuk et al. 2007);
the quarry's open surface is the 2D-triangular lattice, where the published tables are small
and, for sequences longer than 64, single-source (Bouroubi & Boumedine 2021, GALSTS).

Earlier nights (2026-11-25..28, our own basin-hopping folders v1-v4) took S1-10 from -83
to -94 (packaged 2026-11-28, not submitted). The 2026-11-28 profile showed that every v4
quench ran to its 40,000-iteration cap: the "1,500 consecutive failures" stall rule never
fired because plateau moves reset the counter. v5 (hpfold_tri5.c) counts the stall on
ACCEPTED moves instead (stop a quench after 300 accepted moves without a strict
improvement) and confines the pivot kicks to short arms (a forced pivot of a long arm never
fits a compact core). Same move set, same hop, same accept/reheat rule. Gates G1-G6
(lattice symmetries, checker controls, an assert that after every accepted move the
incremental energy equals a full recount and every bond is a unit step, seeded-energy
reproduction, peak memory, a v4-vs-v5 quench profile showing ~8x more quenched basins per
hour) all passed before any scored run; PREREG.md was frozen at 03:49:55Z.

Two seeded runs on S1-10 (seeds 101 and 102, the second with 30% pivot kicks) were launched
at 03:58Z. The kick run reached -95 at 266 s and -96 at 598 s; the plain run reached -95 at
1649 s. The -96 checkpoint of 04:17Z is this exhibit (the runs continued to their caps;
nothing lower had appeared when the gate was written). Three fresh headless contexts
re-derived the sequence from the fetched XML, re-counted the contacts with their own
checkers, re-fetched both sources, swept 24 months of literature, code and this repository's
pull requests, and tried every trivial edit of the published object (panel/).
