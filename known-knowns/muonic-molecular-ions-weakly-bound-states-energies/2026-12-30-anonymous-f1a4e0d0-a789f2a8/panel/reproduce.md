context: subagent

# Reproduce Skeptic Report: `dt-mu (1,1)` (`N = 9,600`)

## Verdict Summary
Independent derivation, symbolic/quadrature cross-checking, sub-basis controls, code audit, and full `N = 9,600` Arb/MPFR certification all **confirm** the claim in `claim/CLAIM.md`. The second-lowest generalized eigenvalue $\lambda_2$ of `(H, S)` for the `9,600`-function `L = 1` natural-parity basis in `claim/object/basis.txt` is rigorously certified to satisfy:
- `tau = -0.4820 <= lambda_2 <= U <= BAR + TOL`
- `U = -0.4819915265298652638855736382342707633070676511594293951 +/- 3.30e-57` m.a.u.
- `U - BAR <= -3.183856e-16` m.a.u. (`<= TOL = -1e-19`), with `BAR = -0.4819915265298649455` (`arXiv:2503.17389v1` Table I, `N = 3842`).

## 1. Physics & Basis Audit (Independent of Author Code)
1. **Source cross-check (`claim/source/arxiv_2503.17389v1.pdf`)**:
   - Verified Hamiltonian Eq. (2) (m.a.u., $\hbar = e = m_\mu = 1$, charges `(+1, +1, -1)`), CODATA/NIST 2022 masses Eq. (14) (`Md = 3670.48296788 m_e`, `Mt = 5496.92153573 m_e`, `m_mu = 206.7682830 m_e`), and Table I `dt-mu (1,1)` energy `-0.4819915265298649455` m.a.u. (`N = 3842`).
2. **Artifact integrity (`claim/object/`)**:
   - Verified SHA-256 checksums of `claim/object/basis.txt`, `claim/object/boxes.json`, `claim/object/vector_first.txt`, `claim/object/vector_second.txt`, and `claim/source/arxiv_2503.17389v1.pdf` match `claim/CLAIM.md`.
   - Verified `claim/object/basis.txt` has `N = 9,600` functions (`L 1`, `sym 0`, `charges 1 1 -1`), zero nonzero imaginary exponent parts, all real exponents strictly positive (`min = 0.0006045774360741678`), `9,600` pairwise distinct `(a, b, c)` triples even ignoring `type`, and exact alignment of box types, `6 * n` counts, and `[min, max]` parameter bounds with `claim/object/boxes.json`.
   - Regenerated `panel_work/reproduce/regen_basis.txt` from `claim/object/boxes.json` (with `prec = 448` and `n * 6`) via `claim/code/mkbasis.py` and verified bit-for-bit SHA-256 match (`a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9`) with `claim/object/basis.txt`.

## 2. Independent Derivation & Quadrature Cross-Check
- Starting from the 6D centre-of-mass-removed Hamiltonian Eq. (2) in relative vectors $\mathbf{d}_0 = \mathbf{r}_{23}$, $\mathbf{d}_1 = \mathbf{r}_{31}$, $\mathbf{d}_2 = \mathbf{r}_{12}$ ($\sum_e \mathbf{d}_e = 0$) and symmetric gradient kinetic form $\sum_{k=1}^3 \frac{1}{2m_k}(\nabla_k \psi_i)\cdot(\nabla_k \psi_j)$, derived the $SO(3)$-averaged matrix elements in perimetric coordinates $(u_1, u_2, u_3)$ with `sympy` (`panel_work/reproduce/gen_own.py`), producing `panel_work/reproduce/elems_own.h` (pure integer polynomial coefficients in $w_1 = 1/(B+C)$, $w_2 = 1/(A+C)$, $w_3 = 1/(A+B)$ multiplied by $6 / (8\pi^2)$).
- **3D quadrature cross-checks**:
  - `panel_work/reproduce/test_conventions.py`: 12-point 3D Gauss-Laguerre quadrature in $(u_1, u_2, u_3)$ matched the analytical `S`, `V`, `T` integrals on representative `(0,0)`, `(0,1)`, `(1,2)`, `(2,2)` pairs to `3.07e-15`–`3.37e-14` relative error.
  - `panel_work/reproduce/test_spherical_quad.py`: 24x24x48 spherical Jacobi quadrature `(r31, r23, cos_theta)` with 6D central finite-difference gradients (`h = 1e-5`, $C = 0$) matched `T` to `1.46e-11` relative error (and `S`, `V`, `T` to expected cusp quadrature accuracy for $C = 0.8$).
- **Coordinate convention verification (`panel_work/reproduce/test_v1`)**:
  - Evaluated $v_1^T H v_1 / (v_1^T S v_1)$ on the `3,200` nonzero entries of `claim/object/vector_first.txt` in 768-bit Arb precision, uniquely identifying `raw_exp = (r31, r32, r21)` and `raw_type 0 -> +r31`, `1 -> r32`, `2 -> r21` with `S = [2.000000000000000000000000 +/- 3e-29]` (corresponding to unit norm in `1/(4*pi/3)` units) and `RQ = [-0.523191450839399562928922043779203747300715663 +/- 3.68e-46]`.

## 3. Independent Two-Sided Certificate & Checker (`panel_work/reproduce/cert_own.cpp`)
- **Overlap positivity ($S \succ 0$)**: Verified in `cert_own.cpp` that all `N` exponent triples `(a_i, b_i, c_i)` are strictly positive and pairwise non-overlapping in Arb (`!arb_overlaps`), which analytically proves linear independence of the basis in $L^2(\mathbb{R}^6)$ on the open triangle cone and hence $S \succ 0$.
- **Upper bound ($\lambda_2 \le U$)**: Computed $2 \times 2$ projections `(G, K)` on `span{v_first, v_second}` in 768-bit Arb, verified $G_{11} > 0$ and $\det(G) > 0$, $G$-orthonormalized to obtain $\mu_1 \le \mu_2 = U$, and checked `ubound(U - BAR) <= lbound(TOL)` in Arb.
- **Lower bound ($\tau \le \lambda_2$)**: Normalized $\hat{v}_1 = v_1/\sqrt{G_{11}}$, $w = S\hat{v}_1$ ($\hat{v}_1^T w = 1$), formed $B = H - \tau S + \rho w w^T$ with exact midpoint $\rho = \text{mid}(\max(2\alpha, 0.05))$, applied exact MPFR scaling $d_i = \text{fl}_{\text{cholprec}}(\text{mid}(B_{ii})^{-1/2})$ converted back to zero-radius Arb, computed the packed lower-triangular `512`-bit MPFR matrix $M_{\text{chol}} \approx D B D - c I$, rigorously bounded $\|D B D - c I - M_{\text{chol}}\|_F$ in Arb, applied Higham Theorem 10.3 backward-error bound $\frac{(N+1)u}{1 - 2(N+1)u} \operatorname{tr}(M_{\text{chol}})$ with $u = 2^{-512}$, verified $c > \text{need}$ in Arb, and ran deterministic blocked right-looking MPFR Cholesky (`BS = 32`, `NT = 8`) checking all pivots $> 0$ and zero MPFR exception flags (`mpfr_buildopt_tls_p() = 1`).

## 4. Sub-Basis Validation & Controls (`N = 250`, `panel_work/reproduce/sub250_*`)
- **Positive control (`NT = 8`, `tau = -0.4820`, `BAR = -0.48198`, `TOL = -1e-19`)**: `EXIT=0`, `CERTIFIED`, `U = [-0.4819901716534241436149102465960232064955431152039867090 +/- 6.20e-57]`, `shift c = 2^-491`, `need = 4.683057e-150`.
- **Thread determinism (`NT = 1` vs `NT = 8`)**: `EXIT=0`, bit-for-bit identical printed `U` interval and identical Cholesky pivots `L[0,0] = 1.000000000000e+00`, `L[N/2,N/2] = 3.785983135730e-03`, `L[N-1,N-1] = 1.981229819265e-04`.
- **Negative control 1 (`tau = -0.4819` above $\lambda_2$)**: `EXIT=1`, `NOT CERTIFIED: Cholesky failed at column 188 (non-positive pivot)`.
- **Negative control 2 (`BAR = U` and `BAR = U + 5e-20`, `TOL = -1e-19`)**: `EXIT=1`, `NOT CERTIFIED: upper bound U does not satisfy U <= BAR + TOL`.

## 5. Full `N = 9,600` Independent Run (`panel_work/reproduce/cert_own_9600.log`)
Command: `cert_own` on `claim/object/basis.txt`, `claim/object/vector_second.txt`, `claim/object/vector_first.txt` with `BAR = -0.4819915265298649455`, `TOL = -1e-19`, `TAU = -0.4820`, `arbprec = 768`, `cholprec = 512`, `NT = 8`:
- **Basis check**: `9600` distinct positive exponent triples verified (`S > 0` analytically).
- **Pass 1 (`156.37 s`, RSS `61.2 MB`)**:
  - `lower`: `[-0.52319145083939956292892207699144141627185853488126 +/- 2.87e-51]`
  - `upper (U)`: `[-0.4819915265298652638855736382342707633070676511594293951 +/- 3.30e-57]`
  - `upper end of U - BAR = -3.183856e-16  (must be <= -1e-19) OK`
  - `alpha = -v1.A v1 = [0.04119145083939956292892204 +/- 3.78e-27]`
- **Pass 2 (`314.95 s` cumulative, `0` zero-radius entries, RSS `4282.7 MB`)**:
  - `scaled trace = 9.600000e+03`, `max diag = 1.000000e+00`, `log2 max rad = -683.2`
  - `need = 6.874437e-147`, `shift c = 2^-480` (`c > need` verified in Arb)
- **MPFR Cholesky (`1368.55 s`)**:
  - All `9,600` columns completed with strictly positive pivots (`L[0,0] = 1.000000000000e+00`, `L[N/2,N/2] = 5.275411340282e-17`, `L[N-1,N-1] = 9.913800565808e-21`) and zero MPFR exception flags.
- **Total wall time**: `1683.50 s` (`28m04s`), **peak RSS**: `4282.9 MB`, exit status `0` (`CERTIFIED`).

## 6. Audit of Author Code (`claim/code/*`, `claim/CERTIFICATE_THEOREM.md`)
- **Element cross-check (`panel_work/reproduce/test_cross_elems`)**: Cross-checked `panel_work/reproduce/elems_own.h` against `claim/code/elems_L1.h` (`el_L1`) at 768-bit Arb precision across all `9` type pairs `(ti, tj) in {0,1,2}^2`; all `9` pairs agreed identically (`arb_overlaps == 1` and `arb_contains_zero(diff) == 1`, up to the global factor `2`).
- **Proof & implementation audit**: `claim/CERTIFICATE_THEOREM.md` and `claim/code/cert.cpp` are mathematically sound: `cert.cpp` uses `B = A + (2/alpha) u u^T` with `u = A v_1` (which also enforces $S \succ 0$ via $S c = 0 \implies H c = 0 \implies c^T u = 0 \implies c^T B c = 0$), outward `arb_get_interval_mpfr` rounding, exact power-of-two diagonal scaling, and Higham Theorem 10.3 backward-error bound (`gamma = (N+1)u/(1-(N+1)u)`). Minor audit notes (non-fatal): `cert.cpp` relies on `TAU_OVERRIDE` (`argv[9]`) because the default `BAR - TOL` when `TOL < 0` lies above $\lambda_2$, and does not explicitly reject non-`[1,1,-1]` header charges (though `basis.txt` has `charges 1 1 -1`). All values in `claim/expected_output.txt` are consistent with our independent reproduction.

pass: true
