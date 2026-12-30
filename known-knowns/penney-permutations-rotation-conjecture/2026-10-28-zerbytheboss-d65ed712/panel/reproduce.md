# Reproduce Skeptic Report — `penney-permutations-rotation-conjecture`

context: independent reproduction verifier (exact consecutive-pattern DP across all 144 triples)
target_id: penney-permutations-rotation-conjecture
review_utc: 2026-12-29T00:00:00Z

## Reproduction Audit

1. **Independent Verification of Calibration Against Published Table 1 ($k = 3$ Right Cyclic Rotations $\tau = (\sigma_3, \sigma_1, \sigma_2)$)**:
   - Sergi Elizalde and Yixin Lin (*Penney's Game for Permutations*, DMTCS 28:1 (2026), arXiv:2404.06585), Table 1 / Corollaries 4.7, 4.9, 4.11 give winning probabilities for $k = 3$.
   - Independent exact consecutive-pattern DP recount for all six right-rotation pairs $(\sigma \to \tau)$:
     - $123 \to 312$: $B(3)=1, B(4)=8, B(5)=51, B(6)=358$; $\Pr(123 \prec 312) \approx 0.342$ (Elizalde-Lin Cor. 4.11; $B/(A+B)$ at $H=12$ is $0.6563$).
     - $132 \to 213$: $B(3)=1, B(4)=7, B(5)=45, B(6)=309$; $\Pr(132 \prec 213) \approx 0.461$ (Elizalde-Lin Cor. 4.9; $B/(A+B)$ at $H=12$ is $0.5389$).
     - $213 \to 321$: $B(3)=1, B(4)=7, B(5)=44, B(6)=305$; $\Pr(213 \prec 321) \approx 0.450$ (complement of $123 \to 231$ Cor. 4.7; $B/(A+B)$ at $H=12$ is $0.5499$).
     - $231 \to 123$: $B(3)=1, B(4)=7, B(5)=44, B(6)=305$; $\Pr(231 \prec 123) \approx 0.450$ ($B/(A+B)$ at $H=12$ is $0.5499$).
     - $312 \to 231$: $B(3)=1, B(4)=7, B(5)=45, B(6)=309$; $\Pr(312 \prec 231) \approx 0.461$ ($B/(A+B)$ at $H=12$ is $0.5389$).
     - $321 \to 132$: $B(3)=1, B(4)=8, B(5)=51, B(6)=358$; $\Pr(321 \prec 132) \approx 0.342$ ($B/(A+B)$ at $H=12$ is $0.6563$).

2. **Reproduction of $2341 \to 1234$ Benchmark**:
   - Replicated Elizalde-Lin Section 6 value: $\Pr(2341 \prec 1234) \approx 0.4430$.
   - At horizon $H=36$, exact 42-digit integer arithmetic yields:
     - $A(36) = 147886985383757458869209075733594161570220$
     - $B(36) = 186454247223712671395113700966835612829428$
     - $R(36) = 37652094182431087203676671450405425600352$
     - $36!   = 371993326789901217467999448150835200000000$
     - $(A(36) + R(36))/36! = 0.4987699 < 1/2$, $B(36)/36! = 0.5012301 > 1/2$.

3. **Reproduction of Full $S_4$ Certification (Partial Win `p1`)**:
   - Evaluated all 24 permutations in $S_4$ against their right cyclic rotations $\tau = (\sigma_4, \sigma_1, \sigma_2, \sigma_3)$ (for example, `1234 -> 4123`, `2341 -> 1234`).
   - Standalone checker `verify-it-yourself/check_penney.py` recomputes every $(A(H), B(H), R(H))$ triple directly from $(\sigma, \tau, H)$ via exact integer DP (`dp_recount.c` with pure-Python fallback) and rejects any count perturbation such as incrementing $A$ by 1 and decrementing $R$ by 1 on `1234` at $H=23$.
   - All 24 permutations satisfy $(A(H) + R(H))/H! < 1/2$ at or before $H=36$ (20 at $H \le 28$, 2 at $H=31$, 2 at $H=36$).

4. **Reproduction of $S_5$ Exact Rational Intervals at $H=16$ (Intervals Only; `p2` Open)**:
   - Recomputed all 120 triples directly from $(\sigma, \tau, H=16)$ with right cyclic rotation $\tau = (\sigma_5, \sigma_1, \sigma_2, \sigma_3, \sigma_4)$.
   - Exact counts satisfy $A(16) + B(16) + R(16) = 16! = 20,922,789,888,000$ and complement symmetry.
   - All 120 intervals $[A(16)/16!, (A(16)+R(16))/16!]$ contain $1/2$, so $S_5$ provides intervals only and leaves `p2` open.

pass: true
