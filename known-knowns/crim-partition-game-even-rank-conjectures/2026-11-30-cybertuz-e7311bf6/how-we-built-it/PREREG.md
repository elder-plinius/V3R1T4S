# PREREG — CRIM n ≤ 75 sweep (frozen 2026-11-30T20:40Z, before any attack output)

date -u at freeze: 2026-11-30T20:40Z

## Criterion verbatim

The claim is partial win p1 as worded in the live target state (PR #1095 proposed wording, which subsumes the
stale bank-main p1): "Extend exhaustive verification of Conjecture 9 (characterization of parity
self-conjugate N-positions), Conjecture 7 (melds of losing thick hooks), and Conjecture 8 (losing hook stacks
Gamma_{r,c} <| lambda) beyond n <= 65 to all 61,537,395 partitions of size 0 <= n <= 75 (p(75) = 8,118,264),
by two independent bottom-up dynamic programming solvers that reproduce all n <= 65 results (4,035,765
P-positions, 15,586 PSC partitions, 136 PSC in N) and agree on the exact count of P-positions and Dyson-rank
distributions for every n <= 75." Criterion branch B (counterexample at size > 50 per bank main / > 65 per PR
#1095 baseline) remains live: any odd-rank P-position or Conjecture 7/8/9 violation found and confirmed by
both solvers is a full win instead.

## Exact statistic / checker that will judge it

Two independent bottom-up DP solvers (distinct code, distinct representations), each computing for every
n ∈ 0..75 and every partition λ ⊢ n its normal-play Grundy value G(λ) (P ⟺ G = 0), then:
1. C1: count of partitions with G = 0 and odd Dyson rank |r − λ1| — must be 0 over all 0 ≤ n ≤ 75.
2. C7: all distinct melds of ≥ 2 losing thick hooks (meld size ≤ 75) must have G = 0; report distinct-meld
   count and with-multiplicity count.
3. C8: all distinct defined stacks Γ_{r,c} ⊲ λ with G(Γ_{r,c}) = 0, G(λ) = 0 (stack size ≤ 75) must have
   G = 0; report distinct-stack count and with-multiplicity count.
4. C9: for every PSC partition λ (0 ≤ n ≤ 75): G(λ) > 0 ⟺ λ decomposes as a stack of odd hooks
   (Γ_{r,c}, r and c odd, per Observation 2) ending with [1]. Report PSC count and PSC-in-N count.
5. Per-n agreement between the two solvers: p(n), P-count, PSC count, PSC-in-N count, odd-rank-P count,
   meld/stack counts, Dyson-rank distribution of P-positions, and the hash
   H(n) = Σ_{λ⊢n} (FNV1a64(λ as decimal part tuple, comma-separated) mod 2^64) · (G(λ) + 1) mod 2^64.
6. Calibration (both solvers, exact): printed Grundy values G(R^1_{3,2}) = 3, G(R^3_{5,4}) = 3,
   G(R^2_{4,3}) = 2, G(R^4_{6,5}) = 5, G(PS_6) = 1, G(PS_7) = 3; Prop 10 on all 2-part; Theorem 11 (λ1 ≥ 3
   guard) on all 3-part; p(n) = A000041(n) for n ≤ 75; OAE partitions all in P (Theorem 1).
7. Baseline reproduction: n ≤ 65 totals equal the PR-#1095 recorded numbers (14,320,697 partitions,
   4,035,765 P-positions, 15,586 PSC, 136 PSC in N; melds 7,709 and stacks 2,074,930 under the matching
   interpretation, else both interpretations reported).

## Thresholds

Every quantity in 1-7 must match exactly (counts are integers; hashes must be bit-equal across solvers for
every n). A single mismatch in 1-4 confirmed by both solvers = counterexample (branch B). A mismatch only in
solver agreement (5) = bug: fix, rerun, never tune to hide. A mismatch in 6-7 with both solvers agreeing on
the new value = transcription/interpretation error in the source: report, do not silently accept.

## Null design

null_test: not needed because the claim is an explicit exhaustive deterministic computation (every partition
of every size 0..75 visited; no sampling, no search over random objects, no statistical signal), checked by
two independently written deterministic solvers against fixed published/recorded baseline numbers.
