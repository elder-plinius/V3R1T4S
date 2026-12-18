# REPRODUCE Skeptic Review

context: subagent (fresh context, saw only claim/)

## 1. Quoted Definition (from `PROOF.md` Section 0 and `CLAIM.md`)

> Metric (Fuchs et al., arXiv:2405.02709v1, Eqs. 16, 24-27, static g_01 = 0):
> `ds^2 = -E(r)^2 dt^2 + dr^2/h(r) + r^2 dOmega^2 - 2 beta S(r) dt dx`,
> where `x = r cos(theta)`, `h(r) = 1 - 2 m(r)/r > 0`, `E(r) > 0`, `beta in R`.
> Parameters: `R1 = 10`, `R2 = 20`, `M = 10/3` (compactness `2M/R2 = 1/3`).
> Boundary conditions:
> - For `r <= R1`: flat interior (`S = 1`, `S' = E' = 0`, `m = 0`).
> - For `r >= R2`: exact Schwarzschild exterior of mass `M` with time normalised at infinity (`S = 0`, `m = M`, `E^2 = h = 1 - 2M/r`).
> Regularity: `E > 0` and `S` are `C^1` with absolutely continuous derivatives, and `m` is absolutely continuous with `h > 0`.
> Assumed energy conditions, holding for a.e. `r in [R1, R2]`:
> - `(W)` WEC for the Eulerian observer `n` at `theta = pi/2`;
> - `(N)` NEC for the two null directions in the span of `d_t` and `d_theta` at `theta = pi/2`;
> - `(A)` NEC for the two radial null directions at `theta = 0`;
> - `(R)` SEC for the static observer (along `d_t`) at `theta = 0`.

Primary source quotes in `CLAIM.md` were also verified verbatim against `source/fuchs.txt` (lines 766, 1087-1089, 1545-1547).

## 2. Independent Verification Written Before Reading Author Code

Before opening or reading any `.py` file inside `checker/`, two completely independent checkers were written from scratch directly from `PROOF.md` Sections 0-7 and executed against `chains.json`.

### 2.1 Independent Symbolic and 55-Digit Cartesian Verifier (`reproduce_work/my_identities.py`)

Built the 4x4 spherical metric tensor directly from `ds^2` with `E(r)`, `h(r)`, `u(r)` as SymPy `Function`s of `r`, differentiated genuinely with `sp.diff` (keeping `theta` symbolic through all Christoffel and Ricci derivatives before evaluating at `theta = pi/2` or taking `sp.limit(..., th, 0)`), and independently built a 4x4 Cartesian metric tensor differentiated with `sp.diff` and evaluated in 55-digit `mpmath`:

- Metric determinant verified identically: `det g = -r^4 sin^2(theta) (E^2 + u^2 (h cos^2(theta) + sin^2(theta))) / h`, confirming strict Lorentzian signature `(-+++)` everywhere for `E > 0, h > 0, u in R`.
- Exact algebraic cancellation of `h''` verified in ALL Ricci and Einstein components at both `theta = pi/2` and `theta -> 0`.
- Linearity in `h'` (zero `(h')^2` terms) verified in ALL Ricci and Einstein components, confirming that discontinuous `m' in L^1` produces genuine `L^1` curvature with no distributional surface layers.
- Exact Schwarzschild vacuum control (`u = 0, h = E^2 = 1 - 2M/r`): all Ricci and Einstein components vanish identically.
- Identities `(I1)`, `(I2)`, `(I3)`, `(I4)`, `(I5)` (both `s = +1` and `s = -1`), and `(I6)` all reduce identically to zero, along with all vector normalizations (`g(n, n) = -1` plus Eulerian orthogonality `g(n, d_r) = g(n, d_theta) = g(n, d_phi) = 0`; `g(k_+, k_+) = g(k_-, k_-) = 0`; `g(xi, xi) = -E^2`; `g(k_s^(I5), k_s^(I5)) = 0`; `g(k_s^(I6), k_s^(I6)) = 0` and `k_s^(I6) = E k_s^(I5)`).
- Section 2 integrating-factor identity verified in both logarithmic form `(ln F)' = a''/a' + P` and zero-safe product form `F' = (r^2 sqrt(h) E^2 X / T)(a'' + P a')`.
- Section 3 polynomial `T^6 - Delta^2 = E^6 p(y, h)` verified identically.
- Section 4 ODE identities yielding `(4.2a)` and `(4.3a)` from `(I1)` and `(I2)` verified identically.
- Independent 55-digit Cartesian `sp.diff` cross-check at 150 random points (including arbitrary nonzero `h'' in [-5, 5]` to stress-test `h''` cancellation): worst relative errors were `2.469e-54` (`I1`), `5.259e-54` (`I2`), `1.877e-55` (`I3`), `2.54e-54` (`I4`), `2.035e-53` (`I5+`), `3.682e-52` (`I5-`), `9.464e-54` (`I6`). Result: `INDEPENDENT IDENTITIES CHECK: PASS` (17.40 s).

### 2.2 Independent Full-Certificate Arb Verifier (`reproduce_work/my_bound.py`)

Implemented an independent exact-rational and Arb ball-arithmetic (`python-flint 0.9.0`, 80-bit precision) weak-duality verifier covering every section of `PROOF.md` Sections 5-7:

- Exact bin coverage of `(0, 2/3]` verified with 0 gaps across all 43 bins (`n = 90`, 221 total profiles, 178 refinement steps).
- Every profile verified strictly positive, nonincreasing, and satisfying `sinh(psibar_0)^2 < 2` strictly in Arb.
- Exact rational `Q_j = [0, V_j] x [H_j, 1]` box edges constructed from certified dyadic Arb endpoints (`V_j = (floor(100 * upper(vbar_j)) + 1)/100`, asserted `vbar_j < V_j` in Arb; `H_j = floor(100 * hlo_j)/100`, asserted `H_j <= hlo_j` in `Fraction`) and covered by adaptive Arb sub-boxes certifying `tau^3 - delta > 0` and exact rational upper bounds `P1_j, P2_j >= max(1, sup)`.
- Inward march (Section 6) verified on ALL 90 cells of profile 0 in ALL 43 bins (with `m_0` left free in `[0, M]` for `j = 0`, no `(A)` rows, no `eps_hi` row, and caps restricted to `i >= j`), passing strict inequality `ub < psibar_{0,j}` in Arb everywhere (worst march margin across all 43 bins: `1.53e-03`).
- Refinement (Section 7) verified on ALL `16,020` cells across all 178 refinement steps with ZERO cells skipped, passing `ub <= psibar_{k+1,j}` in Arb everywhere (worst refinement margin: `1.51e-04`).
- Bin `[0, 32/100]` certified `EMPTY` after profile 1 with Arb lower floor `0.322568 > 0.320000` (proving `E(R1)^2 > 32/100` for every member of Class K).
- Worst non-empty bin: `[107/200, 54/100]` (`p_0 = 268441/1000000`) with certified Arb value `[0.19964074148048806269 +/- 4.15e-21]`, strictly below `0.199641` and strictly below `1/5 = 0.200000`.
- All 43 bin verdicts (1 EMPTY + 42 6-digit upper bounds) matched `checker/bound.py` 100% identically (`INDEPENDENT BOUND CHECK: PASS`, 289.0 s on 3 workers).

## 3. Analytic Proof Re-Derivation (`PROOF.md` Sections 0-7)

Every analytic step in `PROOF.md` was re-derived independently and verified with no gaps:

- **Section 0 (Regularity, boundary values, symmetry):** Since `E > 0`, `S` are `C^1` with `E', S' in AC([10, 20])`, `v = u/E` and `psi = arsinh(v)` are `C^1` with `psi' in AC`, giving `psi(20) = psi'(20) = 0`, `a'(10) = psi'(10) = 0`, `m(10) = 0`, `m(20) = M`, `E(20) = q(20) = sqrt(2/3)`, `R2^2 q(R2) E'(R2) = M`, and `beta = E(R1) sinh(psi(R1))`. In Cartesian coordinates, `theta = 0` is the regular positive `x`-axis (`r in [10, 20]`). Because `g_00 = -E^2 < 0`, `xi = d_t` is strictly timelike everywhere. The isometry `t -> -t` maps `(E, h, u) -> (E, h, -u)` and preserves all four quadratic energy conditions `(W), (N), (A), (R)` at the same angles while flipping `psi -> -psi`, so any upper bound on `psi^+` bounds `|psi|`.
- **Section 1 (`(I1)-(I6)` and mass monotonicity):** From `(I4)` and `(W)`, `2 m'/r^2 >= h u'^2/(4 N^2) >= 0` a.e. Since `m in AC`, `m` is nondecreasing with `0 <= m(r) <= M`, hence `sigma >= 0` a.e. and `1/3 = 1 - 2M/R1 <= 1 - 2M/r <= h(r) <= 1`.
- **Section 2 (Gravity attractive and `gamma`-factorisation):** `P` is in `L^1([10, 20])` because `h >= 1/3`, `T >= E >= min E > 0`, `m, T in AC`, and `a', v in C^0`. Setting `F = r^2 q E' (E/T) X`, `F` is a product of `AC` functions hence `AC`, and by the product rule `F' = (r^2 q E^2 X / T)(a'' + P a') >= 0` a.e. even at zeros of `a'`. Since `F(10) = 0` and `F(20) = M`, `gamma = F/M` is continuous, nondecreasing, in `[0, 1]` with `gamma(20) = 1`, giving `a' >= 0` everywhere, `E(10) <= E(r) <= sqrt(2/3)`, and `(2.1)` with `1 <= c = tau/X <= sqrt(1 + v^2)/X`.
- **Section 3 (Monotonicity of `E/sqrt(h)` where `v^2 <= 2`):** Since `h in [1/3, 1]`, `(2 - h)^2 <= 25/9 < 3`, so `y(3 - (2-h)^2) >= 0`; for `h >= 1/2`, `p >= 1`; for `1/3 <= h < 1/2` and `v^2 <= 2`, `y = h v^2 <= 2h < 1` and `2h - 1 >= -1/3`, so `p >= 2/3 > 0`. Hence `T^3 > |Delta|`, both `(I6)` weights are strictly positive, and `T^2 - h u^2 = E^2 > 0` ensures `(T + s q u)^2 > 0`. Together with `a' >= 0` and `2h - 1 <= 1`, `(I6)` yields `2 h a' >= h'` a.e., so `E/sqrt(h) in AC` is nondecreasing on any `[r0, 20]` with `v^2 <= 2`. Since `E(20)/sqrt(h(20)) = 1`, we get `E^2 <= h` (`q >= E`), `(3.1)`, and `(3.2)`.
- **Section 4 (`(A'), (B'), (C')`, Gronwall on positive parts, Lemma A, `P >= 1`):** From `(I1)-(I2)`, `(4.2a)-(4.3a)` hold identically. Since `Y^+, Z^+ in AC` and `(Y^+)' = 0` a.e. on `{Y <= 0}` (Stampacchia), multiplying `(Y^+)' - |t| a' Y^+ <= kappa s sigma` by `exp(-int_{10}^r |t| a')` and `(Z^+)' + |t| a' Z^+ >= -kappa s sigma` by `exp(-int_s^{20} |t| a')` yields `(4.2)` and `(4.3)` validly even if `Y`, `Z`, or `t` change sign. Integration by parts for `m in AC` nondecreasing with `m(20) = M` and `r >= 10` rigorously proves Lemma A: `Zbar(r) >= K_Z M/r`, so `Zbar >= th G` whenever `0 <= th <= min(1, K_Z/c)`. The 5-step algebraic chain proves `P >= 1` for `v >= 0, h in (0, 1]`, yielding `P/q >= 1`, `(C')`, and nonnegativity of all three RHS pointwise a.e. (for `(C')`, via `q a' - h'/(2q) >= 0` from Section 3 even where `psi <= 0`), so `-(psi^+)' <= RHS` a.e. for all three bounds.
- **Section 5 (Cell LP, Lemma B, Lemma C, weak duality):** `h >= max(e_j, 1 - 2M/s_j)` (Lemma B) follows from Sections 1 and 3. For Lemma C, since `tbar_l >= 0` is nonincreasing and `0 <= Delta_l <= dbar_l`, Abel's identity holds unconditionally for every integer cutoff `m`, eliminating branching ambiguity in Arb (and holds on `[r*, 20]` as well since `int_{r*}^{s_{j+1}} a' <= dbar_j` and `a(20) - a(r*) <= A_j`). Cell integration by parts yields `T_l >= int s sigma` and rows `(A)`, `(B)`, `(C)` (using `c >= 1`, `gamma >= g_j` in `(B)` and `z_j = P2_j inv_q_j >= 1` in `(C)`). Weak LP duality holds for any nonnegative multipliers `y_i` and exact cell convex weights summing to 1 (including the row-`(B)` fallback when all hints are zero).
- **Section 6 (Inward march):** Because cells are half-open `(s_j, s_{j+1}]` (with `s_0` in cell 0) and `psibar_j` is nonincreasing, continuity of `psi` prevents a jump-boundary loophole at `r* = s_{j+1}` whenever `psibar_{j+1} < psibar_j` (such a point would satisfy `|psi(r*)| <= psibar_{j+1} < psibar_j`, contradicting infimum). Hence `|psi(r*)| = psibar_j` holds in every contradiction case. Extending `m(s) = m(r*) s/r*`, `gamma(s) = gamma(r*)`, `c(s) = 1` on `[s_j, r*]` preserves continuity, monotonicity, `1 <= c <= c_j`, Lemma A (`rB >= 0`), `m'/s = m/s^2` (`rC >= 0`), node caps at `s_j`, and leaves `m_0 in [0, M]` free when `j = 0`. Strict Arb inequality `ub < psibar_j` plus `t -> -t` symmetry yields the contradiction.
- **Section 7 (Refinement and conclusion):** Induction over profiles on all `n = 90` cells (0 skipped) is valid; `ein_eff = max(eps_hi, ein_q)` only relaxes the `E(R1)^2 <= eps_hi` constraint; in `[0, 32/100]`, `e_j` stays strictly positive via `(3.2)` while the cap uses `eps_lo = 0`; once profile 1 is certified on `[0, 32/100]`, `2/3 - 2M sum c_l D_l* > 32/100` closes the bin as EMPTY; on all 42 remaining bins, `|beta| <= sqrt(eps_hi) sinh(psibar_{final,0}) <= 0.199641 < 1/5`.

## 4. Audit and Reproduction of Author Checkers and Digests

### 4.1 SHA-256 Digest Verification

All 10 file digests listed in `REPRODUCE.md` were recomputed with `shasum -a 256` and matched identically (10/10):
- `chains.json`: `9b7545d785fdb14558bcf4942f291fd8460010c9c5994c96cd2b63d0b4f516fc` (MATCH)
- `PROOF.md`: `36b6b94b865b92b89481a1e24bcdad3dc976e30ef7ca39b5de154449b5132491` (MATCH)
- `COVERAGE.md`: `e3d7560c45847db98224ad2f3d6e6ea6fcedeb24ae62649b4d5c632e7c3fab45` (MATCH)
- `control_object_9_100.json`: `83d2ba8e95ed695deaad152a9a910070a77af5bca03202c2356a9ac650137c5f` (MATCH; matches `PREREG.md`)
- `versions.txt`: `6df0d8fe15a8e6b4b227575108cd37d2001051bd9796117616803d82452bceb6` (MATCH)
- `checker/ricci_sp.py`: `bd937caaef7dc99f35c6471a77a3e672b7a24003587423127d61674531fc3e16` (MATCH)
- `checker/identities.py`: `407f429059d209a16008e77c84ee3c69ad91c86f9ee80472df5d1e9700f03e59` (MATCH)
- `checker/bound.py`: `e90579be8b0bf96cec939fbeb09f3083040b25c3c06d6c83fa4763f35ec74911` (MATCH)
- `checker/controls.py`: `a41d51674f2a5f35d6d01991ea7280e008f39e4705e33509466dcac7d7aabe8a` (MATCH)
- `checker/mutants.py`: `1ac4a013d48f967a70fb563376a4eb8b7900d0245948bde1edbc1c426ed15897` (MATCH)

Package versions matched `versions.txt` (`python-flint 0.9.0`, `sympy 1.14.0`, `scipy 1.18.1`, `numpy 2.5.4`, `mpmath 1.3.0`).

### 4.2 Code Audit and Reproduction Runs

Code inspection of `checker/ricci_sp.py`, `checker/identities.py`, `checker/bound.py`, `checker/controls.py`, and `checker/mutants.py` found zero hidden skips, zero hand-typed metric derivatives, zero float rounding holes in box edges (`exact_vk` and `hk` use exact `Fraction` arithmetic and Arb assertions; `up`/`dn` certify exact `Fraction` bounds via Arb comparisons), and exact agreement with `PROOF.md` and `PREREG.md`.

- **AST check on `checker/ricci_sp.py`**: 0 floating-point literals in the entire AST. Standalone execution exited 0 with `RICCI_SP: PASS`.
- **`checker/identities.py`**: Exited 0, last line `IDENTITIES: PASS` (11.77 s); `RICCI_SP: PASS` (including Schwarzschild vacuum positive control and `I4` sign-flip negative control); Cartesian 40-digit engine Schwarzschild `max|G| = 7.47e-44`, 120 random points x 7 identities worst relative diff `1.09e-38` (exact match to `REPRODUCE.md`).
- **`checker/bound.py chains.json 1 5 3 80`**: Exited 0, `bins cover (0, 2/3]: True`, `total refinement cells certified (0 skipped): 16020`, `largest certified bin bound: 0.199641 ; B = 1/5 = 0.200000`, `E(R1)^2 in [0, 32/100] PASS EMPTY (floor 0.32257 > eps_hi) after profile 1`, `BOUND CHECK: PASS`.
- **`checker/bound.py chains.json 1 5 3 160`**: Exited 0, `BOUND CHECK: PASS`, `diff` of all 43 bin lines and final summary lines against the 80-bit run was completely empty (byte-for-byte identical, confirming determinism and precision stability).
- **`checker/bound.py chains.json 199 1000 3 80`** (negative control): Exited 1, failing the 4 bins exceeding `0.199` (`[109/200, 55/100]`, `[54/100, 109/200]`, `[107/200, 54/100]`, `[53/100, 107/200]`), last line `BOUND CHECK: FAIL`.
- **`checker/controls.py control_object_9_100.json chains.json 1 5`**: Exited 0, last line `CONTROLS: PASS`; 126/126 positive checks `OK` (worst `-6.250e-10` on `B' bound + psi'`, within `-1e-7`); exact 1-to-1 label and order bijection verified programmatically against `COVERAGE.md` (126/126 labels, 0 missing, 0 extra); boundary conditions of `control_object_9_100.json` independently verified at `R1 = 10` and `R2 = 20`; all 5 negative controls (`0.199741, 0.200100, 0.220000, 0.250000, 0.300000`) violated `N  NEC alpha`, `N  NEC b`, and `A  NEC axis +1`.
- **`checker/mutants.py`**: Exited 0, last line `MUTANTS: PASS`; unmutated exited 0 (`CONTROLS: PASS`), and all 5 PREREG wrong-row mutants (`M1`..`M5`) exited 1 with `CONTROLS: FAIL` and 3 `VIOLATED` rows each.

No mismatches, missing objects, hidden skips, or non-determinism were found.

pass: true
