# PREREG.v2 (frozen 2026-12-21T08:02:34Z). Replaces PREREG.md for the pick. Stricter only: bars are added, nothing is relaxed.
# Why: an extra beam (attempts/edit-bar/extra/un223_to221.log) showed that the 2-atom deletion of our own unpanelled 223 state is exactly
# the 221 state (-588.23314482), and growth from our unpanelled 212 state gives exactly our 214 and 216 states. A claim at such a cell
# would be a by-product of an unclaimed object of ours. States and bars seen before this change: attempts/edit-bar/code/rank3.py output
# at this time (221 margin 2.0906, 246 1.2281, 225 1.0676 under PREREG.md) and the extra beams un241_to246, un249_to246, un212_to221.

criterion (verbatim):
Success means coordinates for N particles such that E* under the exact pair potential of that table (Dzugutov 1992 form with the published constants, the modified form, or Z1/Z2; calibrated by reproducing ten posted point-file energies to 1e-6) is STRICTLY LOWER (direction: min) by at least 1e-4 than the live table energy for (potential, N) re-fetched immediately before claiming, AND than any value found by an arXiv/Google Scholar search for that potential's clusters; AND the structure is a certified local minimum: polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 in reduced units, then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted point file gives an energy at least 1e-4 higher.

partial wins (verbatim):
- p1: A certified improvement for the modified-Dzugutov potential at N in 101..250 (the largest, least-revisited range) counts as the primary realistic win; report it with the structural motif (icosahedral network type).
- p2: Audit: any posted point file whose energy is not reproduced to 1e-6 or that polishes lower by > 1e-4.

aim: the main criterion / p1 for one cell N. Eligible: N in 101..250, except cells equal to or within one atom of one of our
packaged objects (194..196, 211..213, 222..224, 230..232, 240..242, 248..250).

statistic / checker: E*(X) by lib/certify.py after a 30-digit polish to gradient 2-norm < 1e-10; double Hessian with
exactly 6 eigenvalues |lambda| < 1e-6 and none negative.

bars for a cell N:
1. public(N) = min over the live table row and every public object listed in scout.md (data/bar_public.json).
2. beam(N) = the lowest energy reached by width-20 growth and deletion beams (every deletion; >= 400 addition sites per
   state) started from (a) every public object, posted files included, at |N'-N| <= 3, (b) every public non-table object
   at |N'-N| <= 12, (c) every packaged object of ours (195, 212, 223, 231, 241, 249) at |N'-N| <= 25,
   (d) every CCD aluminium glue minimum, rescaled and relaxed here, at |N'-N| <= 3 (N' <= 190), and at N itself,
   (e) NEW: our own best unpanelled states at the packaged sizes, at |N'-N| <= 25: runs/2026-12-19-0706/attempts/sigma-deep/followup/212_s92
   (-562.39995117), runs/2026-12-20-0706/attempts/merge/states/223_m401 (-593.92414489), runs/2026-12-19-0706/attempts/sigma-deep/followup/241_s92
   (-643.26001043), runs/2026-12-19-0706/attempts/sigma-deep/followup/249_s91 (-666.59212115), and the growth beam of the packaged 195 object
   at any |N'-N| (its log runs/2026-12-20-0706/attempts/edit-bar/extra/own195_to233.log counts for N 196..233).

thresholds (all must hold): E*(N) <= min(public, beam) - 1e-4; polishing the posted file gives >= E*(N) + 1e-4;
certified as above. Cells without all bars are not eligible.

pick rule: among eligible cells that pass, the largest margin min(bars) - E*(N), from states found by 09:05 UTC. One N.
Packaged objects and their beams are never parents. Our own unpanelled states of 2026-12-19 and 2026-12-20 may be parents or be the
object; the provenance is stated. Seed agreement and the overlap with packaged objects are reported, not thresholds.

null_test: not needed because the claim is an explicit object checked by a deterministic energy checker against a
table value.
baseline: not applicable (no empirical benchmark score).
