# PREREG — small-symmetric-function-circuit-size, partial win p1, cell MAJ_13 (B2 / XAIG) (frozen 2026-12-02T19:12:49Z)
Disclosure: one exploratory restriction run (attempts/restrict, MAJ_15 48 with one input fixed 0 and one fixed 1, constant/functional propagation) was executed ~5 min before this freeze; it gave 42 gates. Because the target's NOVELTY rule treats restriction/propagation of a published object as not new, 42 is the trivial-edit floor and does not count as a result.
Object: straight-line program of two-input gates (4-bit truth tables, circuit_improvement .ckt format) on x1..x13, one output.
Statistic: G = number of two-input gates. Function: MAJ_13(x) = [x1+...+x13 >= 7], checked on all 2^13 inputs.
Threshold: G <= 41, i.e. strictly below min(bar, trivial-edit floor), bar = min(Cirbo 45, circuit_improvement maj13_size46, any value in arXiv:2509.13966 / IWLS 2023-2026 / later sources found in the pre-check).
Checker: tools/ckt.py exhaustive evaluation + an independent checker written in the pre-check.
Lens L2 (satwin): SAT-based exact resynthesis of small windows (circuit_improvement style), seeded from attempts/restrict/maj13_A.ckt and from MAJ_15 48 then restricted; budget <= 40 min.
null_test: not needed because the claim is an explicit circuit checked exhaustively against a table value.
One object per claim: only MAJ_13; no neighbour cells claimed.
