# CERTIFICATE THEOREM: Two-sided second-root certificate (`code/cert.cpp`)

Labels: every step below is `PROVED-HERE` from the cited standard results (`KNOWN`).

**Setting.** Basis functions `phi_1..phi_N` (`L = 1` natural-parity Cartesian-vector exponential functions `P_t(x, y) exp(-a X - b Y - c R)` with `x = r1 - r3`, `y = r2 - r3`, `X = |x|`, `Y = |y|`, `R = |x - y|`, `P_0 = x`, `P_1 = y`, `P_2 = x - y`, exact decimal exponents from `object/basis.txt`). `S_ij = <phi_i|phi_j>`, `H_ij = <phi_i|H|phi_j>` with `H` the non-relativistic three-body Coulomb Hamiltonian (`charges [1, 1, -1]`, centre of mass removed, exact masses of `arXiv:2503.17389` eq. (14) as exact decimal ratios). Matrix elements are evaluated by the closed-form expressions of `code/elems_L1.h` (generated symbolically by `code/gen.py`) in Arb ball arithmetic at `ARBPREC` bits, so every computed ball contains the exact value.

`S` is a Gram matrix (PSD) and `H` is the quadratic form of the closed energy operator on the same functions, so `S c = 0` implies `Sum c_i phi_i = 0` and therefore `H c = 0` (`KNOWN`).

## Upper side
For any two-dimensional subspace `W` of `span{phi_1..phi_N}`, the second generalized eigenvalue `lambda_2 <= max_{w in W, w != 0} (w^T H w) / (w^T S w)` (Courant-Fischer / Hylleraas-Undheim-MacDonald, `KNOWN`). Taking `W = span{v_second, v_first}`, the maximum is the larger root `U` of the `2x2` pencil `(V^T H V, V^T S V)`, provided `V^T S V` is positive definite (`s11 > 0` and `det(V^T S V) > 0`, both certified in Arb). `cert.cpp` computes `U` via the quadratic formula in Arb ball arithmetic (`arb_sqrt`) and verifies `upper(U - BAR) <= lower(TOL)` (with `TOL = -1e-19`, certifying `lambda_2 <= U <= BAR - 1e-19`).

## Lower side and state identity: reduction to positive definiteness
Let `tau` be fixed (`TAU_OVERRIDE = -0.4820`), `A = H - tau S`, `v = v_first`, `u = A v`, `alpha = -v^T A v`. If `alpha > 0` (certified in Arb) and `B = A + (2/alpha) u u^T` is positive definite, then:
1. For every `c` with `c^T u = 0`, `c^T A c = c^T B c > 0`.
2. Any two-dimensional subspace on which `A` is negative definite contains a nonzero `c` with `c^T u = 0`, contradicting (1); thus `A` has at most one negative eigenvalue (`KNOWN`).
3. `S` is positive definite: if `S c = 0` with `c != 0`, then `H c = 0`, `A c = 0`, `c^T u = (A c)^T v = 0`, and `c^T B c = 0`, contradicting `B` positive definite.
4. With `S` positive definite, the number of generalized eigenvalues of `(H, S)` below `tau` equals the number of negative eigenvalues of `A` (Sylvester's law of inertia applied to `S^{-1/2} A S^{-1/2}`, `KNOWN`). Hence at most one generalized eigenvalue lies below `tau`, i.e., `lambda_2 >= tau`.

## Positive definiteness of B in point arithmetic
Notation: `p = CHOLPREC`, `u_p = 2^-p`, `n = N`, `gamma = (n+1) u_p / (1 - (n+1) u_p)`.

1. **Enclosure.** For each `i >= j`, the Arb ball for `B_ij = H_ij - tau S_ij + (2/alpha) u_i u_j` is enclosed via `arb_get_interval_mpfr` into a `p`-bit MPFR interval `[l_ij, h_ij]` rounded outward. `m_ij = RN((l_ij + h_ij)/2)` and `r_ij >= max(h_ij - m_ij, m_ij - l_ij)` rounded upward, bounded by `2^rexp_ij >= r_ij`. Thus `B = m + Delta` with `|Delta_ij| <= 2^rexp_ij`.
2. **Diagonal scaling.** `D = diag(2^s_i)`. `D B D` is PD iff `B` is PD. `m'_ij = 2^(s_i+s_j) m_ij` is exact in binary floating point. `D B D = m' + Delta'` with `|Delta'_ij| <= 2^(rexp_ij + s_i + s_j) <= 2^maxr`, so `||Delta'||_2 <= ||Delta'||_F <= n 2^maxr`.
3. **Shift.** `c = 2^ec`. The stored matrix is `Mt = m' - c I + Ed` with `Ed` diagonal, `|Ed_ii| <= u_p |Mt_ii| <= 2 u_p max_i m'_ii`.
4. **Cholesky.** Floating-point right-looking Cholesky runs in MPFR round-to-nearest at `p` bits. By Higham (*Accuracy and Stability of Numerical Algorithms*, 2nd ed., 2002, Theorem 10.3 and Lemma 8.4; Rump, *BIT* 46 (2006) 433-452, `KNOWN`), completion with positive pivots implies `R^T R = Mt + E` with `|E| <= gamma |R^T| |R|` entrywise. Since `|R^T||R| <= w w^T` with `w_j = ||r_j||_2`, `||E||_2 <= gamma Sum_j ||r_j||^2 = gamma tr(R^T R) = gamma (tr(Mt) + tr(E))`, hence `||E||_2 <= gamma/(1-gamma) tr(Mt) <= gamma/(1-gamma) tr(m')`.
5. **Conclusion.** `D B D = R^T R - E + c I - Ed + Delta'`. Because `R^T R` is PSD,
   `lambda_min(D B D) >= c - [gamma/(1-gamma) tr(m') + 2 u_p max m'_ii + n 2^maxr] = c - need`.
   All terms in `need` are accumulated with upward rounding (`64`-bit MPFR), and `c = 2^(expo(need)+1) > 2 need > need`, certifying `lambda_min(D B D) > 0`, hence `B` PD and `tau <= lambda_2 <= U <= BAR + TOL`.
