# Novelty Skeptic Report — `penney-permutations-rotation-conjecture`

context: independent novelty verifier (Elizalde-Lin arXiv:2404.06585 and V3R1T4S repo)
target_id: penney-permutations-rotation-conjecture
review_utc: 2026-12-29T00:00:00Z

## Novelty & Prior Art Audit

1. **Status Source and Literature Verification**:
   - Status URL: `https://arxiv.org/abs/2404.06585` (Sergi Elizalde and Yixin Lin, "Penney's Game for Permutations", DMTCS 28:1 (2026)).
   - In Section 6, the authors state Conjecture 6.1: for any $k \ge 3$ and any pattern $\sigma \in S_k$, Bob's right cyclic rotation $\tau = (\sigma_k, \sigma_1, \dots, \sigma_{k-1})$ (for example, `1234 -> 4123`) beats Alice's pattern with $\Pr(\sigma \prec \tau) < 1/2$.
   - In the paper, the $k = 3$ case was established analytically (Section 4), while for $k = 4$ and $k = 5$ the authors reported numerical truncations at $n = 11$ without certified remainder bounds.
   - Prior to this package, no finite-horizon integer certificate establishing $\Pr(\sigma \prec \tau) < 1/2$ across all 24 permutations of $S_4$ existed in the literature.

2. **Benchmarking Against Incumbent Records**:
   - Incumbent knowledge: analytical resolution for $S_3$; uncertified truncated series for $S_4$.
   - This submission provides exact big-integer horizon certificates $(A(H) + R(H))/H! < 1/2$ at $H \le 36$ for all 24 permutations of $S_4$, satisfying Partial Win `p1`, plus exact $H=16$ rational intervals only for $S_5$ (leaving `p2` open).

3. **Repository and PR Check**:
   - Inspected `TROPHY_CASE.md` and open pull requests on `elder-plinius/V3R1T4S`: zero competing claims for this target.

pass: true
