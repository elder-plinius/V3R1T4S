context: subagent

# Criterion Skeptic Report: `dt-mu (1,1)`

## Verdict Summary
Every literal clause of the verbatim Success Criterion in `claim/CLAIM.md` is satisfied in formulation, mathematical proof, code implementation, basis specification, and small-basis discrimination controls (`N = 800`, `NT = 2`). Final acceptance of the `N = 9,600` numerical enclosure depends on the reproduction skeptic independently re-running `claim/code/cert.cpp` on `claim/object/` to verify `claim/expected_output.txt`.

## Literal Clause-by-Clause Audit

1. **System, Charges, Masses, Units, and CoM Removal**
   - `claim/object/basis.txt` specifies `charges 1 1 -1`, `sym 0`, and `masses 3670.48296788/206.7682830 5496.92153573/206.7682830 1`.
   - `claim/source/arxiv_2503.17389v1.pdf` eq. (14) (p. 11) gives exact CODATA/NIST 2022 masses `M_t = 5496.92153573 m_e`, `m_mu = 206.7682830 m_e`, `M_d = 3670.48296788 m_e`. In muon-atomic units (`m_mu = 1`), `M_1 = M_d / m_mu`, `M_2 = M_t / m_mu`, `M_3 = 1` match `claim/object/basis.txt` verbatim.
   - `claim/code/gen.py` and `claim/code/cert.cpp` evaluate the centre-of-mass-removed Hamiltonian with `w1 = 1/M1 + 1/M3`, `w2 = 1/M2 + 1/M3`, `w3 = 1/M3` and Coulomb charges `q13 = -1`, `q23 = -1`, `q12 = +1` (dropping only the common normalization factor `8 pi^2` and 3-component Cartesian trace factor equally from `H` and `S`).

2. **Quantum Numbers, Parity, and Exchange Symmetry**
   - `claim/object/basis.txt` has `L 1` and `sym 0` (distinguishable `d^+ t^+ mu^-`).
   - `claim/code/gen.py` uses rank-1 Cartesian vector prefactors `P_0 = x`, `P_1 = y`, `P_2 = x - y` multiplied by `exp(-a X - b Y - c R)` with `a, b, c > 0` and zero imaginary parts (`min(a,b,c) >= 6.04e-4`, `max_imag = 0.0` verified over all 9,600 rows), giving total angular momentum `L = 1` and natural parity `(-1)^1 = -1`.

3. **Second-Lowest Root & Soundness of `v_first` Embedding**
   - **Upper side**: `claim/code/cert.cpp` computes the `2x2` projection `(V^T H V, V^T S V)` on `W = span{v_second, v_first}` in `768`-bit Arb ball arithmetic, certifies `s11 > 0`, `det(V^T S V) > 0`, and `disc > 0`, and obtains the larger root `U`. By Hylleraas-Undheim-MacDonald / Courant-Fischer, `lambda_2 <= U` once `S` is positive definite.
   - **Lower side & rank-one inertia**: With fixed `TAU_OVERRIDE = -0.4820`, `A = H - tau S`, `u = A v_first`, and `alpha = -v_first^T A v_first > 0` (certified in Arb), certifying `B = A + (2/alpha) u u^T` positive definite proves (a) `c^T A c = c^T B c > 0` for all `c != 0` with `c^T u = 0`, hence `A` has at most one negative eigenvalue (`n_-(A) <= 1`), and (b) `S` is strictly positive definite (if `S c = 0`, then `H c = 0`, `A c = 0`, `c^T u = 0`, contradicting `B` PD). By Sylvester's law of inertia on `S^{-1/2} A S^{-1/2}`, `lambda_2 > tau` (`tau <= lambda_2 <= U`).
   - **Sub-basis embedding of `v_first`**: `claim/object/vector_first.txt` has `3,200` nonzero entries (the `x2` sub-basis embedded in `R^9600`), while `claim/object/vector_second.txt` has `9,600` nonzeros. Because `claim/CERTIFICATE_THEOREM.md` requires only *any* vector `v in R^N` with `alpha = -v^T A v > 0`, the sub-basis embedding introduces no logical gap.

4. **Strict Improvement Over Frolov Table I & Literature Clause**
   - `claim/source/arxiv_2503.17389v1.pdf` Table I (p. 30) lists `dt-mu (1,1)` at `N = 3842` as `-0.4819915 2652986 49455` (`-0.4819915265298649455`), matching `BAR` in `claim/CLAIM.md`, `claim/REPRODUCE.md`, and `claim/source/scout_table_record.md`.
   - `claim/expected_output.txt` reports `U = -0.48199152652986526388557363823427076330706765115943 +/- 6.06e-52`, `upper end of U - BAR = -3.183856e-16 <= -1e-19`, and `CERTIFIED: tau <= second root <= U <= BAR + TOL  (BAR -0.4819915265298649455, TOL -1e-19)`. Note that passing `TOL = -1e-19` requires `TAU_OVERRIDE = -0.4820` (as documented in `claim/REPRODUCE.md`), since default `tau = BAR - TOL` would otherwise sit above `BAR`.
   - **Literature status**: `claim/source/scout_table_record.md` records `PENDING STATUS CHECK` on live `arxiv.org` due to no outbound DNS in the shell sandbox (last verified lab fetch `2026-12-16T19:11:14Z` showed `[v1]` only); an independent web search found no published variational value lower than `-0.4819915265298649455` for the identical eq. (14) masses.

5. **Single Object, Single Cell**
   - Strictly one object (`claim/object/`) and one cell (`dt-mu (1,1)`), with no bundled claims.

## Proof & Basis Audit

- **`claim/CERTIFICATE_THEOREM.md` vs `claim/code/cert.cpp`**:
  - `claim/CERTIFICATE_THEOREM.md` contains no dangling references and no logical gaps (implicitly assuming `(N+1) u_p < 1/2`, trivially satisfied here since `9601 * 2^-512 ~ 7.16e-151`).
  - Right-looking MPFR Cholesky (`claim/code/cert.cpp` lines 244-260) satisfies Higham (2002) Theorem 10.3 with `gamma = gamma_{N+1}` (`<= N+1` rounding factors per entry), and `M_{t,ii} = RN(m'_{ii} - c) <= m'_{ii}` ensures `tr(M_t) <= tr(m')`, while `c < max_i m'_{ii}` ensures `|Ed_{ii}| <= u_p max_i m'_{ii} < 2 u_p max_i m'_{ii}`.
  - Minor non-blocking comment artifacts in `claim/code/cert.cpp`: line 12 refers to `../PROOF.md` (the pre-packaging name of `claim/CERTIFICATE_THEOREM.md`) and line 17 summarizes `tr(M) + u max|M_ii|`, whereas lines 226-235 implement `tr(m') + 2 u_p max m'_ii` matching `claim/CERTIFICATE_THEOREM.md`.
- **Bit-for-bit basis regeneration**:
  - Scaling every `"n"` in `claim/object/boxes.json` by `6` and setting `"prec": 448` (`panel_work/criterion/boxes_scaled6.json`), running `claim/code/mkbasis.py` produced `panel_work/criterion/basis_regen.txt`, which matches `claim/object/basis.txt` byte-for-byte (`sha256 a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9`).

## Null-Model and Discrimination Controls (`N = 800`, `NT = 2`)

Using an unmodified copy of `claim/code/cert.cpp` and `claim/code/elems_L1.h` compiled in `panel_work/criterion/cert` and `N = 800` basis/eigenvector files (`panel_work/criterion/basis_800.txt`, `v1_800.txt`, `v2_800.txt` generated via `claim/code/mkbasis.py` and MPFR shift-and-invert solver `panel_work/criterion/solve_small.cpp` with `lambda_1 ~ -0.5231914507239202`, `lambda_2 ~ -0.4819915260377979`):

1. **Positive control (`BAR = -0.4819915250`, `TOL = -1e-19`, `TAU_OVERRIDE = -0.4820`)**:
   - `CERTIFIED` (exit `0`), `U = -0.48199152603779787219033937206220207622858032747505 +/- 8.84e-52`, `upper end of U - BAR = -1.037798e-09 <= TOL OK`, `B` PD certified.
2. **Frolov Table I bar discrimination (`BAR = -0.4819915265298649455`, `TOL = -1e-19`, `TAU_OVERRIDE = -0.4820`)**:
   - `NOT CERTIFIED` (exit `1`): `upper end of U - BAR = 4.920671e-10 (must be <= TOL) FAIL`.
3. **Zero-margin bar rejection (`BAR = U = -0.48199152603779787219033937206220207622858032747505`, `TOL = -1e-19`, `TAU_OVERRIDE = -0.4820`)**:
   - `NOT CERTIFIED` (exit `1`): `upper end of U - BAR = 8.828828e-52 (must be <= TOL) FAIL`.
4. **Lower-bound `tau` above `lambda_2` rejection (`BAR = -0.4819915250`, `TOL = -1e-19`, `TAU_OVERRIDE = -0.4819915250`)**:
   - `NOT CERTIFIED` (exit `1`): `Cholesky of D B D - c I failed at pivot 754 (non-positive)`.
5. **Wrong-state null witness (`v1 = v2_800`, `TAU_OVERRIDE = -0.4820`)**:
   - `NOT CERTIFIED` (exit `1`): `alpha = -v1.A v1 = [-8.4739622021278096606e-6 +/- 2.80e-26]`, `alpha not certified > 0`.

confirmed_scope: Pending independent reproduction of `claim/expected_output.txt` at full `N = 9,600` (and live `arxiv.org` status check), the 9,600-function `L = 1` natural-parity (`sym = 0`) variational wavefunction in `claim/object/` strictly satisfies every literal clause of the `dt-mu (1,1)` main success criterion, enclosing the second-lowest generalized eigenvalue `lambda_2` in `[-0.4820, -0.48199152652986526388557363823427076330706765115943 + 6.06e-52]` at least `3.183856e-16` m.a.u. below Frolov's Table I (`N = 3842`) benchmark `-0.4819915265298649455`.

pass: true
