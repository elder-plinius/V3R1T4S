# Criterion Skeptic Report — `penney-permutations-rotation-conjecture`

context: independent criterion verifier (S_4 p1 certification and S_5 H=16 interval scope)
target_id: penney-permutations-rotation-conjecture
review_utc: 2026-12-29T00:00:00Z

## Criterion Compliance Audit

1. **Target Specification & Win Criterion**:
   - Partial win `p1`: `Pr(sigma precedes tau) < 1/2` for all `sigma in S_4`.
   - Partial win `p2`: `Pr(sigma precedes tau) < 1/2` for all `sigma in S_5` (remains open here).
   - Full win: A specific `k >= 4` and `sigma in S_k` whose right rotation `tau` satisfies `Pr(sigma precedes tau) >= 1/2`.

2. **Evaluation of Submitted Results for Claim `p1` and `S_5` Intervals**:
   - For all 24 permutations $\sigma \in S_4$, taking the right cyclic rotation $\tau = (\sigma_4, \sigma_1, \sigma_2, \sigma_3)$ (for example, `1234 -> 4123` and `2341 -> 1234`):
     - An exact finite horizon $H \le 36$ is exhibited.
     - Exact non-negative integer counts $A(H), B(H), R(H)$ are recomputed directly from $(\sigma, \tau, H)$ and satisfy $A(H) + B(H) + R(H) = H!$.
     - In every case, $2(A(H) + R(H)) < H!$, which implies $(A(H) + R(H))/H! < 1/2$ and $B(H)/H! > 1/2$, certifying $\Pr(\sigma \prec \tau) < 1/2$.
   - For $S_5$ (intervals only; `p2` open):
     - Exact integer DP counts $A(16), B(16), R(16)$ are recomputed for all 120 permutations under right cyclic rotation $\tau = (\sigma_5, \sigma_1, \sigma_2, \sigma_3, \sigma_4)$, satisfying $A + B + R = 16! = 20,922,789,888,000$.
     - All 120 two-sided rational intervals $[A/16!, (A+R)/16!]$ contain $1/2$, leaving `p2` open (intervals only, not a `p2` certification).
   - All conditions for Partial Win `p1` are satisfied.

3. **Status Declaration**:
   - Because `p2` for $S_5$ (all 120 $H=16$ intervals contain $1/2$) and the general-$k$ problem remain open, this claim is classified strictly as `CONFIRMED_PARTIAL` (`p1` only).

pass: true
