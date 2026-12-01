# How we built it

The two local optimisers used at every step of the search (the same programs as in the earlier (4, 44) package of
this repository, `known-knowns/game-of-sloanes-complex-line-packings/2026-11-30-lefrager-01ebde4c/`):

- `gos_polish.cpp`: log-sum-exp smoothing of the coherence, then an augmented-Lagrangian minimax (mode `fine`,
  used for starts already close to a good basin; mode `full` adds coarser smoothing stages first).
- `slsqp_polish.py`: active-set SLSQP polish that equalises the near-maximal overlaps.

The step around them is short and is described rather than shipped: take the current best point B (an n x d
complex matrix), add complex Gaussian noise eps * (X + iY) / sqrt(2) with X, Y standard normal and eps between 0.03
and 0.1 (the amplitudes used varied over the run), run `gos_polish` (mode `fine`) then `slsqp_polish.py`, and keep the result as the new B
only if its coherence is lower. The first B was the starting file named in `../HOW_WE_FOUND_IT.md`.

This ran on a separate server, scheduled by a driver that is not included, over many rounds; the seeds and the
intermediate points are not included either. These files document the method; they do not rebuild the object,
and nothing in this package claims they do. The claim rests on the object file and `../verify-it-yourself/`.
