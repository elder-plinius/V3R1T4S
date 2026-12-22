# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 93` (`contributor text, unverified`). The claim itself rests solely on the explicit `93 x 93` `{+1, -1}` matrix in `object/M093.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 23`) + `[OS-1]` Border + `Schur-4` Alignment:** Four circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^23` with `PAF_A(s)+PAF_B(s)+PAF_C(s)+PAF_D(s) = 0` (`s != 0`) and asymmetric `A^T != A` build an order-92 Goethals-Seidel Hadamard core `H_92`. Pairing singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent yields `243 * 23^45`.
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 93` while preserving the exact matrix bytes (`sha256: cc421e742b8cbab33385f5a449fa77b6162eba44a4901457af757e3722461c1e`), original `2026-11-10` baseline snapshot dates, and all credits.
