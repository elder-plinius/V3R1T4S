# Proof: |beta| <= 1/5 for every shell in class K

Every step is PROVED-HERE (each section heading below carries its label). Steps marked [CAS] are exact computer algebra
via genuine SymPy symbolic differentiation (`sp.diff`) of the full spherical metric tensor in `checker/ricci_sp.py`
(called by `checker/identities.py` alongside an independent 40-digit Cartesian `sp.diff` cross-check);
steps marked [ARB] are Arb ball arithmetic in `checker/bound.py`. Units: G = c = 1, lengths in metres.
A prime denotes d/dr.

## 0. Class K and what is assumed (definitions and hypotheses; no step to prove)
Metric (Fuchs et al., arXiv:2405.02709v1, Eqs. 16, 24-27, static g_01 = 0):
  ds^2 = -E(r)^2 dt^2 + dr^2/h(r) + r^2 dOmega^2 - 2 beta S(r) dt dx,
where x = r cos(theta), h(r) = 1 - 2 m(r)/r > 0, E(r) > 0, beta in R.
Parameters: R1 = 10, R2 = 20, M = 10/3 (compactness 2M/R2 = 1/3; matches the authors' W1_Warp_Shell.mlx input,
0.030% below the printed rounded 4.49e27 kg).
Boundary conditions:
- For r <= R1: flat interior (S = 1, S' = E' = 0, m = 0).
- For r >= R2: exact Schwarzschild exterior of mass M with time normalised at infinity (S = 0, m = M, E^2 = h = 1 - 2M/r).
Regularity: E > 0 and S are C^1 with absolutely continuous derivatives, and m is absolutely continuous with h > 0.
Hence E'', S'' and m' exist a.e. and are integrable, and there are no distributional surface layers (m' may jump).
Nothing is assumed about the sign or monotonicity of S, or about pressure, isotropy, or any equation of state.

Assumed energy conditions, holding for a.e. r in [R1, R2]:
  (W) WEC for the Eulerian observer n at theta = pi/2;
  (N) NEC for the two null directions in the span of d_t and d_theta at theta = pi/2;
  (A) NEC for the two radial null directions at theta = 0;
  (R) SEC for the static observer (along d_t) at theta = 0.
All four are used jointly. (N) and (A) follow from the NEC, (W) from the WEC, and (R) from the SEC; the DEC is not
used separately (so NEC, WEC and SEC jointly suffice, and in particular NEC, WEC, SEC and DEC together imply the bound).
theta = 0 is a regular point of the metric (expressed in Cartesian coordinates).

Notation: u = beta S, v = u/E = sinh(psi), t = tanh(psi) = u/N, N = sqrt(E^2 + u^2), q = sqrt(h),
T = sqrt(E^2 + h u^2), tau = T/E = sqrt(1 + h v^2), delta = q v (2 - h + h v^2), a = ln E,
sigma = m'/r^2 + m/r^3 (so r sigma = m'/r + m/r^2).
We have beta = E(R1) sinh(psi(R1)), psi is C^1, and psi(R2) = psi'(R2) = 0 (since u(R2) = u'(R2) = 0).

Symmetry: t -> -t maps the metric (E, h, beta S) to (E, h, -beta S) at the same (r, theta). It is an isometry
mapping null vectors to null vectors and timelike vectors to timelike vectors, and each condition in (W), (N), (A), (R)
is quadratic in its vector. Hence the conditions hold for beta at theta = 0 and pi/2 if and only if they hold for -beta
at the same angles, with E, h, m unchanged and psi -> -psi. Any upper bound proved for psi therefore also holds for
-psi, hence for |psi|, and so for |beta| = E(R1) sinh(|psi(R1)|). (No condition at theta = pi is used.)

## 1. Pointwise curvature identities [CAS] (PROVED-HERE)
All six curvature identities below, their null/unit-timelike vector conditions, and exact algebraic cancellation of h''
are proved symbolically by genuine `sp.diff` of the full 4x4 spherical metric tensor in `checker/ricci_sp.py` (zero
hand-typed metric derivatives, zero float literals; includes exact Schwarzschild vacuum positive control and I4
sign-flip negative control) and cross-checked by `checker/identities.py` to `< 1e-36` relative against a second,
independently written 40-digit Cartesian `sp.diff` Einstein-tensor engine at 120 random points.
In spherical coordinates `(t, r, theta, phi)` (where `dx = cos(theta) dr - r sin(theta) dtheta`):
(I4) For the Eulerian unit normal at theta = pi/2, `n = (1/N) d_t - (u/(r N)) d_theta` (with `g(n, n) = -1`),
     `G(n, n) = 2 m'/r^2 - h u'^2/(4 N^2)`. By (W), `m' >= 0` a.e. Since m is absolutely continuous with `m(R1) = 0`
     and `m(R2) = M`, we have `0 <= m(r) <= M`, `sigma >= 0` a.e., and
     `h(r) = 1 - 2m(r)/r >= 1 - 2M/r >= 1 - 2M/R1 = 1/3`, and `h(r) <= 1`.
(I1) For the tangential null vector `k_+ = (1/E) d_t + ((-u - N)/(r E)) d_theta` at theta = pi/2 (`g(k_+, k_+) = 0`,
     t-component `k^0 = 1/E`), `G(k_+, k_+)` equals the positive multiple `N/(N - u)` times
     `h alpha'' + h' alpha'/2 + h alpha'/r + h (1 - t) alpha' a' + (1 + t) sigma`, where `alpha = a + psi`.
(I2) For the opposite tangential null vector `k_- = (1/E) d_t + ((-u + N)/(r E)) d_theta` at theta = pi/2
     (`g(k_-, k_-) = 0`, t-component `k^0 = 1/E`), `G(k_-, k_-)` equals the positive multiple `N/(N + u)` times
     `h b'' + h' b'/2 + h b'/r + h (1 + t) b' a' + (1 - t) sigma`, where `b = a - psi`.
(I3) For `xi = d_t` at theta = 0, `Ric(xi, xi)/E^2` equals `(E^2 h / T^2)` times
     `a'' + a' [ h'/(2h) - (ln T)' + 2 a' + (2/r)(1 + v^2) ]`.
(I5) For the two radial null vectors at theta = 0 normalised to t-component `k^0 = 1/E`, namely
     `k_s^{(I5)} = (1/E) d_t + q (q v + s tau) d_r` (`s = +1, -1`, `g(k_s^{(I5)}, k_s^{(I5)}) = 0`),
     `G(k_s^{(I5)}, k_s^{(I5)})` equals
     `c_s { s psi' (tau^3 - s delta)/sqrt(1 + v^2) + a' tau^2 (q - s v tau/(1 + v^2)) - h'/(2q) }`,
     where `c_s = 2 q (1 + v^2) (tau + s q v)^2 / (r tau^2) > 0`.
(I6) Since `T^2 - h u^2 = E^2 > 0`, we have `T > q |u|` and thus `T + s q u > 0` for both `s = +1, -1`, so division
     by `(T + s q u)^2` is valid everywhere. Scaling the two radial null vectors of (I5) by `E` to t-component
     `k^0 = 1`, i.e., `k_s^{(I6)} = E k_s^{(I5)} = d_t + (h u + s q T) d_r` (`g(k_s^{(I6)}, k_s^{(I6)}) = 0`, so
     `G(k_s^{(I6)}, k_s^{(I6)}) = E^2 G(k_s^{(I5)}, k_s^{(I5)})`), the weighted sum
     `sum_{s in {+1, -1}} (T^3 + s Delta) G(k_s^{(I6)}, k_s^{(I6)}) / (T + s q u)^2` (with `Delta = E^3 delta`)
     equals identically
     `(2T/r) [ -h' (E^2 + u^2) + 2 h a' (E^2 + (2h - 1) u^2) ]`.

## 2. Gravity is attractive: a' >= 0 and the gamma-factorisation (PROVED-HERE)
By (R) and (I3), a'' + P a' >= 0 a.e. with P = h'/(2h) - (ln T)' + 2 a' + (2/r)(1 + v^2) integrable on [R1, R2].
Define X(r) = exp(-int_r^{R2} (2 v(s)^2 / s) ds) in (0, 1]. Exact differentiation [CAS] (`checker/ricci_sp.py`, genuine
`sp.diff` of F with E, h, u, X as SymPy Functions of r) shows that
  d/dr ln[ r^2 q E' (E/T) X ] = a''/a' + P
wherever a' != 0; equivalently, F(r) := r^2 q E'(r) (E(r)/T(r)) X(r) is absolutely continuous (as a product of
absolutely continuous functions on [R1, R2] with h, E, T bounded below away from 0) and satisfies F'(r) >= 0 a.e.,
so F is nondecreasing on [R1, R2]. Since E'(R1) = 0, F(R1) = 0, so F >= 0 and hence a' = E'/E >= 0 everywhere
(thus E(R1) <= E(r) <= E(R2) = sqrt(2/3)). At R2, T = E, X = 1, and Schwarzschild gives r^2 q E' = M, so F(R2) = M.
Write gamma(r) := F(r) / M. Because E', m, X and T are continuous on [R1, R2], gamma is continuous, nondecreasing,
and satisfies 0 <= gamma(r) <= 1 with gamma(R2) = 1. Solving F = M gamma for r^2 q E' gives
  r^2 q E' = M gamma c,   1 <= c(r) := (T/E)/X = tau / X <= sqrt(1 + v^2) exp(int_r^{R2} (2 v(s)^2 / s) ds).   (2.1)
(Here c >= 1 because tau = sqrt(1 + h v^2) >= 1 and X <= 1; and tau <= sqrt(1 + v^2) because h <= 1.)

## 3. Monotonicity of E/sqrt(h) wherever v^2 <= 2 (PROVED-HERE)
Let y = h v^2. Exact expansion [CAS] gives T^6 - Delta^2 = E^6 p(y, h), where
  p(y, h) = (1 + y)^3 - y (2 - h + y)^2 = 1 + y (3 - (2 - h)^2) + y^2 (2h - 1).
By Section 1, h in [1/3, 1], so (2 - h)^2 <= 25/9 < 3 and thus y (3 - (2 - h)^2) >= 0.
- If h >= 1/2, then 2h - 1 >= 0, so p >= 1 > 0.
- If 1/3 <= h < 1/2 and v^2 <= 2, then y = h v^2 <= 2h < 1 and 2h - 1 >= -1/3, so p >= 1 - 1/3 = 2/3 > 0.
Hence wherever v^2 <= 2, T^3 > |Delta|, both weights T^3 + s Delta in (I6) are positive, and (A) + (I6) yield
  -h' (E^2 + u^2) + 2 h a' (E^2 + (2h - 1) u^2) >= 0.
Since a' >= 0 and 2h - 1 <= 1, we have E^2 + (2h - 1) u^2 <= E^2 + u^2, so 2 h a' >= h' a.e., i.e. (E/sqrt(h))' >= 0.
At R2, E/sqrt(h) = 1. Therefore, on any interval [r0, R2] on which v^2 <= 2, E(r)/sqrt(h(r)) <= 1, i.e. E^2 <= h (q >= E),
which gives
  m(r) <= r (1 - E(r)^2) / 2,                                                                                   (3.1)
  (E^2)' = 2 E E' = 2 M gamma c (E/q) / r^2 <= 2 M gamma c / r^2,  so  E(r)^2 >= 2/3 - 2 M int_r^{R2} (gamma c / s^2) ds. (3.2)

## 4. Three upper bounds on -psi' and the sharp Zbar floor (Lemma A) (PROVED-HERE)
Define Y = -r q E alpha', Z = r q E b', G = r q E a' = M gamma c / r >= 0. Then Z = Y + 2G and
  -psi' = (Y + G)/(r q E) = (Z - G)/(r q E).                                                                    (4.1)
Multiplying (I1) by r E / q and using q (q alpha')' = h alpha'' + h' alpha'/2 gives
  Y' <= (1 + t) (E/q) r sigma + t a' Y,                                                                         (4.2a)
and similarly (I2) gives
  Z' >= -(1 - t) (E/q) r sigma - t a' Z.                                                                        (4.3a)
On any interval where E <= q (so E/q <= 1), writing kappa(s) = 1 + |t(s)| and letting K_Y(r) >= exp(int_{R1}^r |t| a' ds)
(when the interval is all of [R1, R2]) and K_Z(r) >= exp(int_r^{R2} |t| a' ds) (on [r, R2]):
Since Y(R1) = 0 and Z(R2) = M/R2 = M/20, Gronwall's inequality on the positive parts gives
  Y^+(r) <= K_Y(r) int_{R1}^r kappa(s) s sigma(s) ds =: Ybar(r),                                                (4.2)
  Z^+(r) <= K_Z(r) (M/20 + int_r^{R2} kappa(s) s sigma(s) ds) =: Zbar(r).                                       (4.3)

**Lemma A (Sharp lower bound on Zbar, PROVED-HERE).** For ANY continuous, nondecreasing m: [r, 20] -> [0, M] with
m(20) = M and ANY r in [10, 20], since kappa(s) >= 1 and s sigma(s) = m'(s)/s + m(s)/s^2 >= 0, integration by parts
(m is absolutely continuous) gives:
  M/20 + int_r^{20} kappa(s) s sigma(s) ds >= M/20 + int_r^{20} (m'/s + m/s^2) ds
    = M/20 + [m/s]_r^{20} + 2 int_r^{20} (m(s)/s^2) ds
    = M/10 - m(r)/r + 2 int_r^{20} (m(s)/s^2) ds
    >= M/10 - m(r)/r + 2 m(r) (1/r - 1/20)          (since m(s) >= m(r) on [r, 20])
    = (M - m(r))/10 + m(r)/r
    >= (M - m(r))/r + m(r)/r = M/r                  (since M - m(r) >= 0 and 1/10 >= 1/r for r >= 10).
Hence, with any K_Z >= 1,
  Zbar(r) >= K_Z M / r.                                                                                         (4.4)

Now let D >= 1/(q E), inv_q >= 1/q, inv_E >= 1/E on a cell containing r. Wherever the numerator in (4.1) is bounded
by a nonnegative quantity:
  (A') -psi' <= D (Ybar + G) / r.
  (B') -psi' <= D (Zbar - th G) / r, for any th in [0, 1] with th G <= Zbar. Since Zbar >= K_Z M / r by (4.4) and
       G = M gamma c / r <= M c / r, every th in [0, 1] with th <= K_Z / c is valid!
  (C') Axis bound. By (A) and (I5) with s = +1, wherever v >= 0 and tau^3 - delta > 0,
       -psi' <= P { a' tau^2 (q - v tau/(1 + v^2)) - h'/(2q) },   P = sqrt(1 + v^2)/(tau^3 - delta).
       Proof that P >= 1 (for v >= 0, h in (0, 1]):
         1. delta = q v (2 - h + h v^2) = q v (1 - h + tau^2) >= q v tau^2 (since 1 - h >= 0 and q v >= 0).
         2. (tau - q v)(tau + q v) = tau^2 - h v^2 = 1, so tau - q v = 1/(tau + q v).
         3. Hence tau^3 - delta <= tau^3 - q v tau^2 = tau^2 (tau - q v) = tau^2 / (tau + q v).
         4. Since q v >= 0, tau^2 / (tau + q v) <= tau; and since h <= 1, tau = sqrt(1 + h v^2) <= sqrt(1 + v^2).
         5. Dividing sqrt(1 + v^2) by tau^3 - delta > 0 gives P >= 1.
       Let P2 >= max(1, sup P) and P1 >= max(1, sup P tau^2 (1 - v tau/(q(1 + v^2)))) over a box Q containing (v(r), h(r))
       whenever psi(r) > 0. Substituting q a' = M gamma c / (r^2 E) >= 0, -h'/(2q) = (m'/r - m/r^2)/q, 1/E <= inv_E,
       1/q <= inv_q, m' >= 0, and P/q >= 1 (since P >= 1 and q <= 1):
       -psi' <= P1 inv_E M gamma c / r^2 + P2 inv_q m'/r - m/r^2.

All three right-hand sides (A'), (B'), (C') are >= 0 at every r, including where psi <= 0:
- For (A') and (B'), Ybar >= 0, G >= 0, and Zbar >= th G by (4.4).
- For (C'), Section 3 gives q a' - h'/(2q) >= 0; multiplying by q in (0, 1] gives M gamma c q/(r^2 E) + m'/r - m/r^2 >= 0.
  The right-hand side of (C') is at least this because q/E <= 1/E <= inv_E, P1 >= 1, and P2 inv_q >= 1.
Therefore the positive part psi^+ obeys -(psi^+)' <= each of the three right-hand sides for a.e. r (where psi > 0 by the
above, and where psi <= 0 because -(psi^+)' = 0 <= RHS).

## 5. Cell-integrated linear program (with Lemma B and Lemma C) (PROVED-HERE)
Partition [10, 20] into n uniform cells (s_j, s_{j+1}] (with s_0 = 10 in cell 0, s_n = 20), s_j = 10 + 10 j / n,
D_j* = 1/s_j - 1/s_{j+1}, L_j = ln(s_{j+1}/s_j).
Given a nonincreasing rational profile psibar_0 >= ... >= psibar_{n-1} > 0 bounding |psi| on each cell j, let
vbar_j = sinh(psibar_j), tbar_j = tanh(psibar_j), kappa_j = 1 + tbar_j.
- By (2.1), c(r) <= c_j := sqrt(1 + vbar_j^2) exp(sum_{l>=j} 2 vbar_l^2 L_l) on cell j.
- By (3.2) and E >= E(R1) >= sqrt(eps_lo), E(r)^2 >= e_j := max(eps_lo, 2/3 - 2M sum_{l>=j} c_l D_l*) on cell j
  (with e_j rounded down to a safe rational below the Arb lower endpoint).
- **Lemma B (Sharp q lower bound, PROVED-HERE):** On cell j, h(r) >= E(r)^2 >= e_j (Section 3) and
  h(r) >= 1 - 2M/r >= 1 - 2M/s_j (Section 1). Therefore h(r) >= hlo_j := max(e_j, 1 - 2M/s_j), giving
  inv_q_j := 1/sqrt(hlo_j) >= 1/q(r), inv_E_j := 1/sqrt(e_j) >= 1/E(r), and D_j := 1/sqrt(hlo_j e_j) >= 1/(q(r) E(r)).
- **Lemma C (Abel-summation per-cell Gronwall bounds K_{Y,j} and K_{Z,j}, PROVED-HERE):**
  Let Delta_l := int_{s_l}^{s_{l+1}} a'(r) dr >= 0. By (2.1), a'(r) = M gamma c / (r^2 q E) <= M c_l D_l / r^2 on cell l,
  so 0 <= Delta_l <= dbar_l := M c_l D_l D_l*. Moreover, sum_{l=0}^{n-1} Delta_l = a(20) - a(10) <= A_0 := (1/2) ln((2/3)/e_0),
  and sum_{l=j}^{n-1} Delta_l = a(20) - a(s_j) <= A_j := (1/2) ln((2/3)/e_j).
  For any r in cell j and ANY integer m in {0, ..., j+1} (setting tbar_{j+1}^{cut} := 0), since tbar_0 >= ... >= tbar_j >= 0:
  - If m <= j: sum_{l=0}^j tbar_l Delta_l = tbar_m sum_{l=0}^j Delta_l + sum_{l=0}^{m-1} (tbar_l - tbar_m) Delta_l
    - sum_{l=m+1}^j (tbar_m - tbar_l) Delta_l <= tbar_m A_0 + sum_{l=0}^{m-1} (tbar_l - tbar_m) dbar_l =: S_Y(j, m).
  - If m = j + 1: sum_{l=0}^j tbar_l Delta_l <= sum_{l=0}^j tbar_l dbar_l =: S_Y(j, j+1).
  Hence K_{Y,j} := exp(S_Y(j, m_Y)) >= exp(int_{R1}^r |t| a' ds) for ANY chosen integer m_Y in {0, ..., j+1}.
  Identically, for ANY integer m_Z in {j, ..., n} (setting tbar_n := 0),
  S_Z(j, m_Z) := tbar_{m_Z} A_j + sum_{l=j}^{m_Z-1} (tbar_l - tbar_{m_Z}) dbar_l (or sum_{l=j}^{n-1} tbar_l dbar_l for m_Z = n)
  satisfies K_{Z,j} := exp(S_Z(j, m_Z)) >= exp(int_r^{R2} |t| a' ds) >= 1, with zero branching ambiguity in Arb.
  (The same bound holds on [r*, R2] in Section 6, since int_{r*}^{s_{j+1}} a' <= dbar_j and a(20) - a(r*) <= A_j.)
- **th_j:** Pick rational th_j <= min(1, K_{Z,j} / c_j) (computed strictly below the Arb lower endpoint of K_{Z,j}/c_j).
  By Lemma A (4.4), Zbar_j(r) >= K_{Z,j} M/r >= th_j G(r) on cell j.
- **Box Q_j for P1_j, P2_j (exact rational edges):** Q_j = [0, V_j] x [H_j, 1], where V_j = vk_j/100 with integer
  `vk_j = floor(100 * F(up(vbar_j))) + 1` (computed in exact `Fraction` arithmetic from the Arb-certified rational
  upper bound `F(up(vbar_j)) >= vbar_j`, and explicitly asserted in Arb to satisfy `vbar_j < V_j`) and
  `H_j = floor(100 * hlo_j)/100 <= hlo_j` (exact `Fraction` floor, explicitly asserted in exact `Fraction` arithmetic).
  Whenever psi(r) > 0 in cell j, (v(r), h(r)) in Q_j because 0 < v <= vbar_j < V_j and H_j <= hlo_j <= h(r) <= 1.
  `bound.py` covers Q_j with sub-boxes in Arb, checks tau^3 - delta > 0 on every sub-box, and computes exact rational
  Arb upper bounds P2_j >= max(1, sup_{Q_j} P) and P1_j >= max(1, sup_{Q_j} P tau^2 (1 - v tau/(q(1 + v^2)))).
  If any sub-box fails tau^3 - delta > 0 or V_j > 141/100, cell j omits row (C) (which only relaxes the LP).

Node unknowns: m_i = m(s_i), g_i = gamma(s_i) (i = 0..n), nondecreasing, 0 <= m_i <= M, m_n = M, 0 <= g_i <= 1
(in Section 7, m_0 = 0; in Section 6 march at j = 0, m_0 in [0, M] from the extension).
Over each cell l, integration by parts gives
  int_{s_l}^{s_{l+1}} s sigma ds = m_{l+1}/s_{l+1} - m_l/s_l + 2 int_{s_l}^{s_{l+1}} (m/s^2) ds
    <= T_l := m_{l+1}/s_{l+1} - m_l/s_l + 2 m_{l+1} D_l*,
and int_{s_l}^{s_{l+1}} (m'/s) ds = m_{l+1}/s_{l+1} - m_l/s_l + int_{s_l}^{s_{l+1}} (m/s^2) ds.
Integrating (A'), (B'), (C') over cell j gives the linear upper bounds on int_{s_j}^{s_{j+1}} -(psi^+)' dr:
  (A) D_j [ L_j K_{Y,j} sum_{l<=j} kappa_l T_l + M c_j g_{j+1} D_j* ],
  (B) D_j [ L_j K_{Z,j} (M/20 + sum_{l>=j} kappa_l T_l) - M th_j g_j D_j* ]   (using c >= 1 and gamma >= g_j),
  (C) P1_j inv_E_j M c_j g_{j+1} D_j* + z_j (m_{j+1}/s_{j+1} - m_j/s_j) + (z_j - 1) m_{j+1} D_j*,   z_j = P2_j inv_q_j >= 1.
Linear node constraints:
  m_i <= s_i/6 + s_i M sum_{l>=i} c_l g_{l+1} D_l*  (from (3.1)-(3.2));   m_i <= s_i (1 - eps_lo)/2;
  and, when E(R1)^2 <= eps_hi (Section 7), 2M sum_{l=0}^{n-1} c_l g_{l+1} D_l* >= 2/3 - eps_hi.

For any r in cell k, psi^+(r) <= sum_{j>=k} int_{s_j}^{s_{j+1}} (RHS_j) <= sum_{j>=k} (any convex combination of cell-j rows),
since every RHS_j >= 0 pointwise.
Weak LP duality (PROVED-HERE): if a_i . x <= b_i for all i and 0 <= x_v <= U_v (with fixed values m_n = M, and m_0 = 0
outside march j = 0), then for any multipliers y_i >= 0 and convex weights w_{j,type} >= 0 summing to 1 per cell j,
  C0 + w . x <= C0 + sum_i y_i b_i + sum_v (w_v - sum_i y_i a_{iv}) x_v
             <= C0 + sum_i y_i b_i + sum_{fixed v} (w_v - sum_i y_i a_{iv}) x_v + sum_{free v} U_v max(0, w_v - sum_i y_i a_{iv}).
Floating-point HiGHS multipliers are untrusted hints: `bound.py` clips y_i >= 0, normalises each cell's convex weights
exactly as rationals summing to 1, and evaluates the entire dual upper bound rigorously in Arb. [ARB]
If every multiplier hint for a cell is zero, `bound.py` puts weight 1 on that cell's row (B); this is one admissible
convex combination, so the bound above still applies unchanged.

## 6. First profile (march inward from R2) (PROVED-HERE)
Claim: |psi(r)| < psibar_j on cell j for all j = 0..n-1, where psibar is profile 0 of the bin (with all psibar_j > 0
and sinh(psibar_0)^2 < 2 checked by `bound.py`).
Let r* = inf { r in [R1, R2] : |psi| < psibar_l on (r, R2] for each cell l }. Since psi(R2) = 0 and psibar_{n-1} > 0,
r* < R2, and r* >= R1 by definition. If r* = R1 and |psi(R1)| < psibar_0, the claim holds on every cell and we are done.
Otherwise suppose, for contradiction, that r* (with R1 <= r* < R2) lies in cell j (half-open
(s_j, s_{j+1}], with s_0 in cell 0) and either r* > R1 or |psi(R1)| >= psibar_0.
By continuity of psi and nonincreasing psibar, |psi(r*)| = psibar_j (for r* > R1 by the definition of the infimum; for
r* = R1 because |psi(R1)| <= psibar_0 by continuity and |psi(R1)| >= psibar_0 by the case assumption) and
|psi| <= psibar_l on [r*, R2].
Since sinh(psibar_0)^2 < 2, Sections 3, 4 (except (4.2)), and Lemma A/B/C for K_{Z,j} hold on [r*, R2].
The march LP for cell j omits (A) rows, the E(R1)^2 <= eps_hi row, and caps at nodes i < j (for j > 0, `bound.py`
fixes m_0 = 0, which holds for every member of K since m(R1) = 0, and keeps nodes 0 < i < j and all g_i free in their
boxes [0, M] and [0, 1]; setting m_i = g_i = 0 for i < j is then feasible since m_j, g_j >= 0; for j = 0, m_0 is free in
[0, M]).
Extend data from r* down to s_j by m(s) = m(r*) s/r*, gamma(s) = gamma(r*), c(s) = 1 (empty if r* = s_0; all of cell j
if r* = s_{j+1}). On the extension, using cell j's fixed constants D_j, K_{Z,j}, kappa_j, th_j, P1_j, P2_j, inv_q_j,
inv_E_j, define
  rB(s) = D_j (Zbar_j^{ext}(s) - th_j M gamma(s) / s) / s,   Zbar_j^{ext}(s) = K_{Z,j} (M/20 + int_s^{20} kappa s' sigma ds'),
  rC(s) = P1_j inv_E_j M gamma(s) / s^2 + z_j m'(s)/s - m(s)/s^2.
Check 1 (nonnegativity on extension): extended m is continuous and nondecreasing on [s_j, 20] with m(20) = M and
s >= s_j >= 10, so Lemma A (4.4) gives Zbar_j^{ext}(s) >= K_{Z,j} M/s >= (K_{Z,j}/c_j) M gamma(s)/s >= th_j M gamma(s)/s
(using c_j >= 1 and gamma <= 1), hence rB(s) >= 0. Also m'(s)/s = m(s)/s^2 = m(r*)/(s r*) >= 0 and z_j >= 1, so
rC(s) = P1_j inv_E_j M gamma(s)/s^2 + (z_j - 1) m(s)/s^2 >= 0.
Check 2 (cell-integrated rows): extended m and gamma are continuous and nondecreasing across r*, and 1 <= c <= c_j
holds on both parts. Integrating by parts over all of [s_j, s_{j+1}] gives T_j >= int s sigma and shows rows (B) and (C)
bound the integrals of rB and rC over the whole cell (actual part plus extension), hence are >= the integrals over the
actual part [r*, s_{j+1}] alone since the extension adds >= 0.
Caps at s_j: m(s_j)/s_j = m(r*)/r* <= (1 - E(r*)^2)/2 <= min((1 - eps_lo)/2, 1/6 + M sum_{l>=j} c_l g_{l+1} D_l*).
Hence the extended node values satisfy all march LP constraints. The certified Arb LP bound on psi^+(r*) is STRICTLY
below psibar_j; by t -> -t symmetry so is the bound on (-psi)^+(r*), contradicting |psi(r*)| = psibar_j. [ARB]

## 7. Refinement and conclusion (PROVED-HERE)
With profile 0 valid on all of [R1, R2], (4.2) and all refinement constraints hold. Each subsequent profile k+1 is
checked against profile k: for EVERY cell j = 0..n-1 (with ZERO cells skipped), the Arb-certified LP bound on psi^+
over cell j using profile k is <= psibar_{k+1, j}. [ARB]
E(R1)^2 lies in (0, 2/3] because a' >= 0 and E(R2)^2 = 2/3. The bins [eps_lo, eps_hi] in `chains.json` cover (0, 2/3]
(checked by `bound.py`). In every bin, one of two cases holds:
  (i) the bin is EMPTY: after some valid profile k, 2/3 - 2M sum_l c_l D_l* > eps_hi, contradicting E(R1)^2 <= eps_hi
      via (3.2) (this closes the lowest bin [0, 32/100] with floor 0.32257 > 0.32 after profile 1, also proving
      E(R1)^2 > 32/100 for every member of K); or
  (ii) the final profile yields |beta| = E(R1) sinh(|psi(R1)|) <= sqrt(eps_hi) sinh(psibar_0) <= 1/5
      (worst bin [107/200, 54/100]: beta <= 0.199641 <= 1/5).
Every bin in `chains.json` stores `ein_q`; `bound.py` uses max(eps_hi, ein_q) in the E(R1)^2 <= eps_hi constraint
(which only relaxes the row when ein_q > eps_hi). For all bins with eps_lo >= 33/100, `ein_q = eps_hi`; the two lowest
bins `[0, 32/100]` and `[32/100, 33/100]` set `ein_q = 2/3`. In `[0, 32/100]`, eps_lo = 0 is replaced in e_j by the
floor from (3.2), while the cap m_i <= s_i (1 - eps_lo)/2 is kept with eps_lo = 0.
Since every bin covering (0, 2/3] passes, |beta| <= 1/5 for every shell in Class K. QED

## Scope
This is a certified upper bound, not the exact upper limit. The largest rigorously proved feasible shell in Class K
has beta = 9/100 (this lab, 2026-11-30). The bound applies to the Class K metric form, R1 = 10 m, R2 = 20 m, M = 10/3 m,
and the coordinate shift beta of that form (time normalised at infinity).

Note on the controls: `controls.py` is a SAMPLED check of the positive control at tolerance -1e-7; some sampled values
are slightly negative at discretization/trapezoid level (worst `-6.250e-10` on `B' bound + psi'`, well inside `-1e-7`). It is a sanity check of the inequalities on one shell, not part of the
proof; the proof is certified by `ricci_sp.py`/`identities.py` (exact `sp.diff` + 40-digit Cartesian cross-check) and
`bound.py` (Arb). Negative controls run at the certified bound + 1e-4 (`0.199741`) as well as at `B + 1e-4` (`0.2001`),
`0.22`, `0.25`, and `0.30`. The five PREREG wrong-row mutants are verified by `checker/mutants.py` (expected last line
`MUTANTS: PASS`).
