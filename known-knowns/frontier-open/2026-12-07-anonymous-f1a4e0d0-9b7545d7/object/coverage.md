# 1-to-1 Coverage Map: `PROOF.md` <-> `checker/controls.py`

Every printed line of `checker/controls.py` (`min <label> ... OK`) maps 1-to-1 to a specific hypothesis, identity, or inequality in `PROOF.md`, checked on the proved 9/100 control shell (`control_object_9_100.json`, sha256 `83d2ba8e95ed695deaad152a9a910070a77af5bca03202c2356a9ac650137c5f`) across its bin and all stored profiles in `chains.json`.

## Part 1: Pointwise hypotheses and shell-level checks (`run_pointwise`)

| `controls.py` label | `PROOF.md` location and meaning |
|---|---|
| `W  WEC equator` | Sec. 0 (W), Sec. 1 (I4): Eulerian WEC `G(n,n) >= 0` at `theta = pi/2` |
| `N  NEC alpha` | Sec. 0 (N), Sec. 1 (I1): tangential NEC for `alpha = a + psi` at `theta = pi/2` |
| `N  NEC b` | Sec. 0 (N), Sec. 1 (I2): tangential NEC for `b = a - psi` at `theta = pi/2` |
| `A  NEC axis +1` | Sec. 0 (A), Sec. 1 (I5): radial NEC (`s = +1`) at `theta = 0` |
| `A  NEC axis -1` | Sec. 0 (A), Sec. 1 (I5): radial NEC (`s = -1`) at `theta = 0` |
| `R  SEC axis` | Sec. 0 (R), Sec. 1 (I3): static observer SEC `Ric(d_t, d_t) >= 0` at `theta = 0` |
| `a' >= 0` | Sec. 2: `F >= 0` implies `a' = E'/E >= 0` everywhere |
| `(E/sqrt h) nondecreasing` | Sec. 3: `2 h a' >= h'`, i.e. `a' - h'/(2h) >= 0` |
| `E^2 <= h` | Sec. 3: `E/sqrt(h) <= 1` on `[R1, R2]` |
| `gamma nondecreasing (steps)` | Sec. 2: `F' >= 0` implies `gamma = F/M` nondecreasing |
| `1-gamma` | Sec. 2: `gamma(r) <= gamma(R2) = 1` |
| `gamma(R2) = 1 (1e-5 - \|gamma-1\|)` | Sec. 2: Schwarzschild boundary value `gamma(R2) = 1` |
| `A' bound + psi'` | Sec. 4 `(A')`: global-constant version of `-psi' <= D (Ybar + G)/r` |
| `B' bound + psi'` | Sec. 4 `(B')`: global-constant version of `-psi' <= D (Zbar - th G)/r` |
| `C' bound + psi'` | Sec. 4 `(C')`: global-constant version of axis bound on `-psi'` |
| `B - beta` | Sec. 0, Sec. 7: positive control obeys `beta = 9/100 < B = 1/5` |

## Part 2: Full section-by-section, per-cell, per-profile, and march checks (`full_checks`)

| `controls.py` label | `PROOF.md` location and meaning |
|---|---|
| `Sec1 m' >= 0` | Sec. 1 (I4): WEC implies `m' >= 0` a.e. |
| `Sec1 m >= 0` | Sec. 1 (I4): `m(R1) = 0` and `m' >= 0` give `m(r) >= 0` |
| `Sec1 M - m` | Sec. 1 (I4): `m(R2) = M` and `m' >= 0` give `m(r) <= M` |
| `Sec1 h - (1-2M/r)` | Sec. 1 (I4): `h(r) = 1 - 2m/r >= 1 - 2M/r` |
| `Sec1 1-2M/r - 1/3` | Sec. 1 (I4): `1 - 2M/r >= 1 - 2M/R1 = 1/3` |
| `Sec1 1 - h` | Sec. 1 (I4): `m >= 0` gives `h(r) <= 1` |
| `Sec1 sigma >= 0` | Sec. 1 (I4): `sigma = m'/r^2 + m/r^3 >= 0` |
| `Sec2 gamma >= 0 (pointwise)` | Sec. 2: `0 <= gamma(r)` |
| `Sec2 1 - gamma (pointwise)` | Sec. 2: `gamma(r) <= 1` |
| `Sec2 E(r) - E(R1)` | Sec. 2: `a' >= 0` gives `E(r) >= E(R1)` |
| `Sec2 2/3 - E^2` | Sec. 2: `E(r) <= E(R2) = sqrt(2/3)` |
| `Sec2 c - 1` | Sec. 2 (2.1): `c = tau / X >= 1` |
| `(2.1) sqrt(1+v^2)/X - c` | Sec. 2 (2.1): `c <= sqrt(1 + v^2) / X` |
| `Sec3 2 - v^2` | Sec. 3: `v^2 <= 2` |
| `Sec3 p > 0` | Sec. 3: `p(y, h) = 1 + y(3 - (2-h)^2) + y^2(2h-1) > 0` |
| `Sec3 T^3-\|Delta\| > 0` | Sec. 3: `T^3 > \|Delta\|`, positivity of (I6) weights |
| `Sec3 T - q\|u\| > 0` | Sec. 1 (I6): `T > q \|u\|` ensures `T + s q u > 0` |
| `(I6) sum >= 0` | Sec. 3: `-h'(E^2+u^2) + 2 h a'(E^2+(2h-1)u^2) >= 0` |
| `Sec3 cap m <= r(1-E^2)/2` | Sec. 3 (3.1): `m(r) <= r (1 - E(r)^2) / 2` |
| `(3.2) 2M gamma c/r^2 - (E^2)'` | Sec. 3 (3.2): `(E^2)' <= 2 M gamma c / r^2` |
| `(3.2) E^2 floor` | Sec. 3 (3.2): `E(r)^2 >= 2/3 - 2 M int_r^{R2} (gamma c / s^2) ds` |
| `(4.1) max error (as -\|error\|)` | Sec. 4 (4.1): `-psi' = (Y+G)/(r q E) = (Z-G)/(r q E)` |
| `(4.2) Y' inequality` | Sec. 4 (4.2a): `Y' <= (1+t)(E/q) r sigma + t a' Y` |
| `(4.3) Z' inequality` | Sec. 4 (4.3a): `Z' >= -(1-t)(E/q) r sigma - t a' Z` |
| `Sec4 P>=1 step1: delta - q v tau^2` | Sec. 4 `(C')` P>=1 step 1: `delta >= q v tau^2` |
| `Sec4 P>=1 step2: -\|(tau-qv)(tau+qv)-1\|` | Sec. 4 `(C')` P>=1 step 2: `(tau - q v)(tau + q v) = 1` |
| `Sec4 P>=1 step3: tau^2/(tau+qv) - (tau^3-delta)` | Sec. 4 `(C')` P>=1 step 3: `tau^3 - delta <= tau^2 / (tau + q v)` |
| `Sec4 P>=1 step4: tau - tau^2/(tau+qv)` | Sec. 4 `(C')` P>=1 step 4: `tau^2 / (tau + q v) <= tau` |
| `Sec4 P>=1 step5: sqrt(1+v^2) - tau` | Sec. 4 `(C')` P>=1 step 5: `tau <= sqrt(1 + v^2)` |
| `Sec4 P - 1` | Sec. 4 `(C')`: `P >= 1` |
| `Sec4 P/q - 1` | Sec. 4 `(C')`: `P / q >= 1` |
| `Sec4 1/q - 1` | Sec. 4 `(C')`: `1/q >= 1` |
| `Sec4 1/E - 1/q` | Sec. 3 & 4: `E <= q` gives `1/E >= 1/q` |
| `Sec4 q a' - h'/(2q) >= 0` | Sec. 4 nonnegativity of `(C')`: `q a' - h'/(2q) >= 0` |
| `(C') M gamma c q/(r^2 E)+m'/r-m/r^2` | Sec. 4 nonnegativity of `(C')`: `M gamma c q/(r^2 E) + m'/r - m/r^2 >= 0` |
| `Sec4 LemmaA: (M/20 + int s sigma) - M/r` | Sec. 4 Lemma A: `M/20 + int_r^{20} s sigma ds >= M/r` |
| `Sec5 node 0 <= gamma` | Sec. 5: node box `0 <= g_i` |
| `Sec5 node gamma <= 1` | Sec. 5: node box `g_i <= 1` |
| `Sec5 node 0 <= m <= M` | Sec. 5: node box `0 <= m_i <= M` |
| `Sec5 profile - \|psi\|` | Sec. 5: `\|psi(r)\| <= psibar_j` on cell `j` |
| `Sec5 tbar_j - \|t\|` | Sec. 5: `\|t(r)\| <= tbar_j = tanh(psibar_j)` |
| `Sec5 c_j - c` | Sec. 5: `c(r) <= c_j` on cell `j` |
| `Sec5 E^2 - e_j` | Sec. 5: `E(r)^2 >= e_j` on cell `j` |
| `Sec5 h - hlo_j` | Sec. 5 Lemma B: `h(r) >= hlo_j = max(e_j, 1 - 2M/s_j)` |
| `Sec5 1/sqrt(hlo_j) - 1/q` | Sec. 5 Lemma B: `inv_q_j = 1/sqrt(hlo_j) >= 1/q(r)` |
| `Sec5 1/sqrt(e_j) - 1/E` | Sec. 5 Lemma B: `inv_E_j = 1/sqrt(e_j) >= 1/E(r)` |
| `Sec5 D_j - 1/(q E)` | Sec. 5 Lemma B: `D_j = 1/sqrt(hlo_j e_j) >= 1/(q(r) E(r))` |
| `Sec5 inv_E - q/E` | Sec. 4 & 5: `q/E <= 1/E <= inv_E_j` |
| `Sec5 da_cap_l - int_{cell l} a'` | Sec. 5 Lemma C: `Delta_l = int_{cell l} a' <= dbar_l = M c_l D_l D_l*` |
| `Sec5 A_0 - int a'` | Sec. 5 Lemma C: `a(20) - a(10) <= A_0 = (1/2) ln((2/3)/e_0)` |
| `Sec5 A_j - int_{s_j}^{20} a'` | Sec. 5 Lemma C: `a(20) - a(s_j) <= A_j = (1/2) ln((2/3)/e_j)` |
| `Sec5 KY_j - 1` | Sec. 5 Lemma C: `K_{Y,j} >= 1` |
| `Sec5 KZ_j - 1` | Sec. 5 Lemma C: `K_{Z,j} >= 1` |
| `Sec5 KY_j - exp(int_{R1}^r \|t\| a')` | Sec. 5 Lemma C: Abel-summation Gronwall bound `K_{Y,j} >= exp(int_{R1}^r \|t\| a')` |
| `Sec5 KZ_j - exp(int_r^{20} \|t\| a')` | Sec. 5 Lemma C: Abel-summation Gronwall bound `K_{Z,j} >= exp(int_r^{20} \|t\| a')` |
| `(4.2) Ybar - Y+` | Sec. 4 (4.2): `Y^+(r) <= Ybar(r)` |
| `(4.3) Zbar - Z+` | Sec. 4 (4.3): `Z^+(r) <= Zbar(r)` |
| `Sec4 LemmaA: Zbar_j - KZ_j M/r` | Sec. 4 Lemma A (4.4): `Zbar_j(r) >= K_{Z,j} M / r` |
| `Sec4 LemmaA: KZ_j M/r - th_j G` | Sec. 4 `(B')` & Sec. 5: `K_{Z,j} M / r >= th_j G(r)` |
| `(B') Zbar - th G` | Sec. 4 `(B')`: `Zbar >= th_j G` |
| `th_j >= 0` | Sec. 4 `(B')` & Sec. 5: `th_j >= 0` |
| `1 - th_j` | Sec. 4 `(B')` & Sec. 5: `th_j <= 1` |
| `Sec5 LemmaA: KZ_j/c_j - th_j` | Sec. 5: `th_j <= K_{Z,j} / c_j` |
| `Sec5 every cell has P1, P2 (1 = yes)` | Sec. 5: box `Q_j` passes `tau^3 - delta > 0` on every cell |
| `Q_j box V_j - v (psi > 0)` | Sec. 5: `v(r) < V_j` (exact rational `vk_j/100`) whenever `psi(r) > 0` |
| `Q_j box v (psi > 0)` | Sec. 5: `v(r) > 0` whenever `psi(r) > 0` |
| `Q_j box h - H_j (psi > 0)` | Sec. 5: `h(r) >= H_j` whenever `psi(r) > 0` |
| `Q_j box H_j <= hlo_j` | Sec. 5: `H_j = floor(100 hlo_j)/100 <= hlo_j` |
| `Q_j box 141/100 - V_j` | Sec. 5: `V_j <= 141/100` |
| `Sec5 z - 1` | Sec. 5 `(C)`: `z_j = P2_j inv_q_j >= 1` |
| `Sec4 P1 - 1` | Sec. 4 `(C')`: `P1_j >= 1` |
| `Sec4 P2 - 1` | Sec. 4 `(C')`: `P2_j >= 1` |
| `P2 - P` | Sec. 4 `(C')` & Sec. 5: `P2_j >= P` on `Q_j` |
| `P1 - P tau^2(..)` | Sec. 4 `(C')` & Sec. 5: `P1_j >= P tau^2 (1 - v tau/(q(1+v^2)))` on `Q_j` |
| `(C') right side - (M gamma c q/(r^2 E)+m'/r-m/r^2)` | Sec. 4 nonnegativity of `(C')`: `rC >= M gamma c q/(r^2 E) + m'/r - m/r^2 >= 0` |
| `A' right side >= 0` | Sec. 4: pointwise RHS `rA >= 0` |
| `A' right side + psi'` | Sec. 4 `(A')`: `-psi' <= rA` |
| `B' right side >= 0` | Sec. 4: pointwise RHS `rB >= 0` |
| `B' right side + psi'` | Sec. 4 `(B')`: `-psi' <= rB` |
| `C' right side >= 0` | Sec. 4: pointwise RHS `rC >= 0` |
| `C' right side + psi'` | Sec. 4 `(C')`: `-psi' <= rC` |
| `LP monotone` | Sec. 5: `m_i <= m_{i+1}`, `g_i <= g_{i+1}` |
| `LP node caps` | Sec. 5: `m_i <= s_i/6 + s_i M sum_{l>=i} c_l g_{l+1} D_l*` and `m_i <= s_i(1-eps_lo)/2` |
| `LP eps_hi row` | Sec. 5 & Sec. 7: `2M sum c_l g_{l+1} D_l* >= 2/3 - max(eps_hi, ein_q)` |
| `Sec5 Ybar_cell - Ybar` | Sec. 5 `(A)`: `Ybar(r) <= K_{Y,j} sum_{l<=j} kappa_l T_l` |
| `Sec5 rA_cell - rA` | Sec. 5 `(A)`: `rA(r) <= rA_cell(r)` using `Ybar_cell` and `c <= c_j` |
| `LP (A) row - int cell rA` | Sec. 5 `(A)`: LP row `(A)` upper-bounds `int_{s_j}^{s_{j+1}} rA(r) dr` |
| `LP (A) row - int cell rA_cell` | Sec. 5 `(A)`: LP row `(A)` upper-bounds `int_{s_j}^{s_{j+1}} rA_cell(r) dr` (tests `g_{j+1}` term tightly) |
| `LP cell bound (A) - drop in psi+` | Sec. 5 `(A)`: LP row `(A)` upper-bounds `psi^+(s_j) - psi^+(s_{j+1})` |
| `LP (B) row - int cell rB` | Sec. 5 `(B)`: LP row `(B)` upper-bounds `int_{s_j}^{s_{j+1}} rB(r) dr` |
| `LP cell bound (B) - drop in psi+` | Sec. 5 `(B)`: LP row `(B)` upper-bounds `psi^+(s_j) - psi^+(s_{j+1})` |
| `LP (C) row - int cell rC` | Sec. 5 `(C)`: LP row `(C)` upper-bounds `int_{s_j}^{s_{j+1}} rC(r) dr` |
| `LP cell bound (C) - drop in psi+` | Sec. 5 `(C)`: LP row `(C)` upper-bounds `psi^+(s_j) - psi^+(s_{j+1})` |
| `T_l - integral` | Sec. 5: `int_{s_l}^{s_{l+1}} s sigma ds <= T_l` |
| `Sec6 psibar_j > 0` | Sec. 6: profile 0 is strictly positive |
| `Sec6 rB >= 0 on the extension` | Sec. 6 Check 1: `rB(s) >= 0` on `[s_j, r*]` |
| `Sec6 rC >= 0 on the extension` | Sec. 6 Check 1: `rC(s) >= 0` on `[s_j, r*]` |
| `Sec6 LemmaA ext: Zbar_ext - KZ_j M/s` | Sec. 6 Check 1 (Lemma A): `Zbar_j^{ext}(s) >= K_{Z,j} M / s` on `[s_j, r*]` |
| `Sec6 LemmaA ext: KZ_j M/s - th_j M gamma/s` | Sec. 6 Check 1: `K_{Z,j} M/s >= th_j M gamma(s)/s` on `[s_j, r*]` |
| `Sec6 c_j - 1` | Sec. 6 Check 1 & 2: `1 <= c <= c_j` on both extension and actual part |
| `Sec6 march rows at extended nodes` | Sec. 6: extended node vector satisfies all march LP linear constraints |
| `Sec6 T_j - int s sigma on extended cell` | Sec. 6 Check 2: `T_j >= int_{s_j}^{s_{j+1}} s sigma ds` for the extended `m` |
| `Sec6 march (B) row - int rB incl ext` | Sec. 6 Check 2: march row `(B)` upper-bounds `int_{s_j}^{s_{j+1}} rB` (extension + actual) |
| `Sec6 march (B) row - int rB actual` | Sec. 6 Check 2: march row `(B)` upper-bounds `int_{r*}^{s_{j+1}} rB` (actual part alone) |
| `Sec6 march (C) row - int rC incl ext` | Sec. 6 Check 2: march row `(C)` upper-bounds `int_{s_j}^{s_{j+1}} rC` (extension + actual) |
| `Sec6 march (C) row - int rC actual` | Sec. 6 Check 2: march row `(C)` upper-bounds `int_{r*}^{s_{j+1}} rC` (actual part alone) |
| `Sec6 smallest cell bounds >= 0` | Sec. 6: every march cell bound is `>= 0` |
| `Sec6 sum of smallest cell bounds - psi+(r*)` | Sec. 6: sum of march cell bounds over `l >= j` upper-bounds `psi^+(r*)` |
| `Sec6 cell j bound - drop in psi+ on [r*, s_j+1]` | Sec. 6: cell `j` march bound upper-bounds `psi^+(r*) - psi^+(s_{j+1})` |
| `Sec7 sqrt(eps_hi) sinh(psibar_0) - beta` | Sec. 7: bin bound `sqrt(eps_hi) sinh(psibar_0) >= beta` for the control shell |

## Part 3: Negative controls (`controls.py`)

`controls.py` rescales `beta` on the control shell to `0.199741` (certified bound `0.199641` + `1e-4`), `0.2001` (`B + 1e-4`), `0.22`, `0.25`, and `0.30`, and verifies that every one violates at least one assumed energy condition (in fact `N  NEC alpha`, `N  NEC b`, and `A  NEC axis +1`).
