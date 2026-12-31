# PREREG (frozen 2026-12-30T17:05:47Z, before any run attack output is scored)

target: frontier-open / muonic-molecular-ions-frolov2025-eq14-masses (bank `muonic-molecular-ions-weakly-bound-states-energies`), cell `dt-mu (1,1)`, main criterion only.

## Criterion (verbatim, bank main criterion)
"Success means an explicit variational wavefunction for the (1,1) state of dd-mu or of dt-mu. It is a three-body Coulomb system with charges (+1, +1, -1) and exactly the masses of arXiv:2503.17389 eq. (14), in muon-atomic units with the centre of mass removed. The state has total angular momentum L = 1, natural parity (-1)^L, and, for dd-mu, the exchange symmetry (-1)^L under d <-> d. The energy must be the SECOND-lowest root of the generalized eigenproblem in that symmetry block (Hylleraas-Undheim-MacDonald: the second root bounds the (1,1) level from above). The checker's certified root must be STRICTLY LOWER (direction: min) than Frolov's Table I value for that state (-0.47368672970969890623 for dd-mu, -0.4819915265298649455 for dt-mu) by at least 1e-19. It must also be lower than any other published variational value for the identical masses found by a literature search immediately before claiming."

Fixed parameters for `dt-mu (1,1)`:
- Masses: `m_mu = 206.7682830 m_e`, `M_d = 3670.48296788 m_e`, `M_t = 5496.92153573 m_e` (in muon-atomic units: `M1 = 3670.48296788/206.7682830`, `M2 = 5496.92153573/206.7682830`, `M3 = 1`).
- Charges: `[1, 1, -1]`. `L = 1`, `sym = 0`.
- `BAR = -0.4819915265298649455` (Frolov Table I, `N = 3842`).
- Required upper-bound margin: `MIN_MARGIN = 1e-19`, i.e., `upper(U) <= BAR - 1e-19 = -0.4819915265298649456` (`TOL = -1e-19`).

## Statistic / checker (two-sided, all of it must hold)
1. **Upper side**: `U = larger root of the 2x2 pencil projected on span{v_first, v_second}`, computed in Arb ball arithmetic (`arbprec >= 768` bits) from exact closed-form matrix elements (`elems_L1.h`). Require `S` positive definite on `span{v_first, v_second}` (`s11 > 0`, `det(S_2x2) > 0`, `disc > 0`) and `upper(U - BAR) <= lower(-1e-19)` (`lambda_2 <= U <= BAR - 1e-19` by min-max).
2. **State identity and lower side**: Fix `TAU_OVERRIDE = -0.4820` (strictly between the ground `(1,0)` level `~ -0.52319145` and `dt-mu (1,1)`). With `A = H - tau * S`, `u = A * v_first`, `alpha = -v_first^T A v_first` certified `> 0`, certify `B = A + (2 / alpha) u u^T` is positive definite using `cert.cpp` (Arb matrix elements -> outward interval `[lo, hi]` -> MPFR midpoint + radius exponent -> exact power-of-two diagonal scaling `D` -> MPFR round-to-nearest Cholesky at `cholprec >= 384` bits of `M = D B_mid D - c I` with `c` a power of two strictly exceeding the Higham Thm 10.3 backward-error + radius bound). Positive definiteness of `B` certifies `S` is positive definite and at most one generalized eigenvalue lies below `tau = -0.4820`, proving `U` bounds the SECOND-lowest root `lambda_2` (`-0.4820 <= lambda_2 <= U <= BAR - 1e-19`).
3. **Real-exponent vs complex-exponent scope**: `cert.cpp` handles real-exponent bases (`ai = bi = ci = 0`). If any lens develops a winning complex-exponent basis, scoring it requires a new timestamped `PREREG.v2.md` and a validated complex-exponent extension of `cert.cpp` before scoring.
4. **Precision**: `arbprec` and `cholprec` may be raised and the certificate re-run (a Cholesky failure at low precision is a precision failure, not a result), while `BAR`, `MIN_MARGIN = 1e-19`, and `TAU_OVERRIDE = -0.4820` remain frozen.

## Pre-attack checker validation (done 2026-12-30T17:05Z on `dt800.txt`)
- Known positive (`BAR = -0.4819915253`, `TOL = -1e-19`, `TAU_OVERRIDE = -0.4820`): `upper end of U - BAR = -1.442808e-11 <= TOL OK`, Cholesky completed -> `CERTIFIED` (`exit 0`).
- Known negative upper bound (`BAR = -0.4819915253144280781`, `TOL = -1e-19`, `TAU_OVERRIDE = -0.4820`): `upper end of U - BAR = -2.562400e-20 <= TOL FAIL` -> `NOT CERTIFIED` (`exit 1`).
- Known negative lower bound (`TAU_OVERRIDE = -0.4819915253`, above `lambda_2`, from `runs/2026-12-16-1907/attempts/extender/out/small/cert_neg_far.out`): Cholesky failed at pivot `799` -> `NOT CERTIFIED` (`exit 1`).

## Decision
- `solution_claim` for `dt-mu (1,1)` main criterion ONLY if items 1-2 certify with `upper(U) <= -0.4819915265298649456` on a reproducible basis + vector pair.
- Otherwise no win claim (`progress` or `negative` or `nothing`).

null_test: not needed because the claim is an explicit variational wavefunction (basis and coefficient vectors) checked by a deterministic two-sided ball-arithmetic certificate against a fixed table value; no search statistic or "beats chance" claim is made.

baseline (step 3c): not applicable (explicit variational wavefunction vs a fixed table value, not an empirical benchmark score).
