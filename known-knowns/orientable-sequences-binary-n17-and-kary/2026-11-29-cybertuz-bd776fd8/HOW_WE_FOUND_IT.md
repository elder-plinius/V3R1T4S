# How we found it

Contributor text, unverified: this file is the contributor's narrative of the run and is
NOT part of the verified claim. The verified content is object/, claim/ and panel/; start
from README.md and RUN_IT_YOURSELF.md.

## The lane

The target's full-win branch (binary orientable sequences, n = 17..20) needs certified
periods in a range where an outside group has claimed values with LP certificates we
could not review; the scout ruled it out of reach for this run. The partial-win branch
p2 asks for k-ary records in cells 3 <= k <= 8, 4 <= n <= 8 whose best known period is
still below the Table 7 upper bound of arXiv:2507.02526. The scout noticed those cells
are small: k^n <= 65536 everywhere, so each cell is a modest ILP.

## The model

Orientable sequences of order n over k symbols correspond to cycles in the directed
graph on the non-palindromic length-(n-1) words (vertices), with an arc from u to v
whenever the last n-2 symbols of u equal the first n-2 symbols of v and the concatenated
length-n window is non-palindromic. A maximum-period orientable sequence is a maximum
set of length-n windows with in-degree = out-degree = 1 per chosen window, no window
paired with its reversal, and the chosen windows forming a single closed walk; the
period is the number of chosen windows (windows that wrap the cycle boundary included).

We solved it as an ILP on that graph with HiGHS 1.16.0: binary variable y per arc,
x_w = in-degree = out-degree per window, the pair constraint x_w + x_rev(w) <= 1 once
per window pair, objective maximize the sum, and lazy subtour cuts triggered only when a
discovered closed-walk component leaves a window with degree 0 elsewhere (conditional
cut, so the known unconditional-cut pitfall does not apply). Early stopping: each cell
stops as soon as the primal value beats the best known value, or when the dual bound
proves the cell unreachable, or at a wall-clock budget. Cells where the dual bound rose
to equal the primal value are marked proven_optimal.

Two independent verifiers were written: claim/orientable_checker.py implements the
bank's verification method verbatim (cyclic windows as strings, distinctness + reversal
check), claim/verify2.py uses a different formulation (windows of s and of reverse(s)
must be disjoint, computed on integer tuples); they are equivalent but share no code
path. Every accepted sequence passed both, plus the reproduce panel's third checker.

## What the panels changed

The novelty skeptic re-fetched and re-extracted both published tables itself and found
5 transcription errors in our first comparison table; the worst made cell (3,7) look
like a record when 954 was already the published best. We withdrew (3,7), corrected the
table (claim/kary_state.csv now matches the skeptic's extraction row for row), and fixed
a stale best_known metadata field on (4,5). The model skeptic attacked the formulation
with 11,771 single-letter mutations, de Bruijn sequences, duplications and an
independent MTZ/DFS re-implementation of two calibrations; the three defects it found in
our code were all fixed in the shipped copies: a latent splice-condition bug in cycle
merging (solver.py), silent window truncation in verify2.py for short periods, and —
the only one that touched a claim — the conditional subtour cut, whose naive form could
in principle have hidden a higher optimum behind an "Optimal" status. With the
reviewer's corrected cut we re-solved all four proven-optimal cells from scratch; all
four re-proved Optimal with dual bound equal to the period, unchanged periods and
VALID sequences (how-we-built-it/optimality_rerun_d2.log; (5,5) alone took 8.6 hours —
the corrected cut is weaker, hence slower, but sound).

## Honest bookkeeping

Six cells were not closed by the deadline: four of them have only weak deadline-bound
dual values which we do NOT claim; two genuine byproducts ((5,6) at most 7533, (4,7)
at most 7800) are recorded in the run results but not claimed as records. The binary
branch was scouted, not attacked.
