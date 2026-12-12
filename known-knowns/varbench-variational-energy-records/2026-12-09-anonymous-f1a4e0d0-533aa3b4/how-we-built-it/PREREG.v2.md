# PREREG.v2 (written 2026-12-09T08:02:53Z, after the panel's NOVELTY verdict on the M 700 claim, before any M > 700 output)

Why a new prereg: the NOVELTY skeptic (panel/novelty.md) decoded arXiv:2505.20406v3 Fig. 14(a) (vector SVG) and found the
RNN (U_tri, L = 6n) open-boundary L = 12 energy E/N = -0.51748122 (spin-1/2), i.e. -298.0692 in Pauli units, with an
estimated sigma of about 0.054 (Pauli) from Fig. 14(b) Var/N = 0.0126 and 10^4 samples. The M 700 state
(-298.0675324926495) is above it: that claim is dead on novelty. PREREG.md stays as written; this file adds the bar.

Criterion: unchanged (verbatim in PREREG.md).
Statistic and checker: unchanged (exact <H> of the saved SU(2) MPS, checker/check_energy.py, A/C/D agree within 1e-8).

New bar: published central value -298.0692 (figure-decoded, rounded toward the stricter side: -298.06924),
sigma_pub 0.054 (panel estimate, not stated by the paper), sigma_new 0.
margin = max(3*sqrt(0 + 0.054^2), 1e-6*298.07) = 0.162. A win needs E < -298.06924 - 0.162 = -298.2313 (use -298.232).
If the paper's sigma cannot be confirmed, the gate treats the margin as unverified (PROMISING at most) and a human reads
the figure and the paper's sample counts.

Plan (repair round 1 of 1): continue the diag ladder from the M 700 copy at M 800, 4 sweeps, operator storage
fp_codec 1e-10 (disk), watchdog at 14.5e9 workspace bytes. Kill line: E above -298.232 at M 800 ends the repair; no M 900
(disk). null_test: not needed (same reason as PREREG.md).
