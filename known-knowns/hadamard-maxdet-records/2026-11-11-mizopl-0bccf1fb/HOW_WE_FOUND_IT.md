# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 97` (`contributor text, unverified`). The claim itself rests solely on the explicit `97 x 97` `{+1, -1}` matrix in `object/M097.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 24`) + `[OS-1]` Border + `Schur-4` Alignment:** Four circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^24` satisfying zero periodic autocorrelation sum without restricting `A^T = A` build an order-96 Goethals-Seidel Hadamard core `H_96`. Singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent reaches `264 * 24^47`.
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 97` while preserving the exact matrix bytes (`sha256: 0bccf1fb933a82ae4e0ed717679d578e67556b7db88d19640826f6c3f4589c4d`), original `2026-11-10` baseline snapshot dates, and all credits.
