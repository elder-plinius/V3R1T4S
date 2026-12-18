# PREREG (written 2026-12-09T07:18:34Z, before any attack output on triangular_144_O)

target: varbench-variational-energy-records, instance Heisenberg/triangular_144_O

## Criterion (verbatim, from the bank)
Success means a variational state for the Hamiltonian, lattice, boundary conditions and filling of a specific VarBench file (https://github.com/varbench/varbench, file re-fetched live immediately before claiming) whose energy expectation E, evaluated by the skeptic, is STRICTLY LOWER (direction: min) than every row's Energy in that file and than every published variational energy for the identical system found by an arXiv search (converted to VarBench's convention), by a margin of at least max(3 * sqrt(sigma_new^2 + sigma_best^2), 1e-6 * |E|), where sigma are the stated statistical errors (0 for exact MPS/PEPS contractions). The state must be a genuine variational state (E is an upper bound on the ground energy): an MPS/TTN whose <H> is contracted exactly, or a neural/projected state whose E is re-estimated by the skeptic with independent Monte Carlo samples (>= 10^5 effective samples, autocorrelation-corrected). Exact-diagonalisation rows cannot be beaten and such files are excluded.

## Statistic and checker
- E = <psi|H|psi>/<psi|psi> of the saved block2 SU(2) MPS (S = 0), H = sum over the 385 bonds of checker/lattice.py
  tri_edges(12, 12) of sigma_i . sigma_j (Pauli), contracted exactly in float64 by block2 (energy A, whole-H MPO) and
  as a sum of bond-group MPOs (energy C). A and C must agree within 1e-8; the reported E is A.
- sigma_new = 0 (exact contraction). sigma_best = 0 (the DMRG row has no sigma).

## Thresholds
- Bar: E < -296.677327164 - max(3*sqrt(0+0), 1e-6*296.677327164) = -296.6776238 (to 7 decimals, rounded toward the
  stricter side). Also below every row (all higher) and below any published variational value for the identical
  system. The arXiv:2505.20406 Fig. 14(a) L = 12 OBC point exists only as a plotted point; it is listed as a human
  figure check. The NOVELTY skeptic decides whether that unread point blocks a pass; the gate follows the panel.
- Kill line for the ladder lens: if exact E at SU(2) M = 2000 is above -296.6776238, the lens is dead for this run.
- partial win p1 is not pursued (V-score needs the variance; not computed for the claim).

null_test: not needed because the claim is an explicit object (an MPS) whose energy is an exact, deterministic
contraction compared against a table value; there is no search statistic or chance baseline.

## Plan
- Ordering screen at M 500 (contrarian-ordering), then the ladder on the best ordering: stages M 500, 1000, 1500,
  2000 (and more if disk and time allow), sweeps per stage 4-6, noise 1e-4/1e-5/0, nice 10, hard cap per job, 12 threads
  (no other heavy job running at 07:06 UTC), clean copy after every stage, watchdog at 14.5e9 workspace bytes.
