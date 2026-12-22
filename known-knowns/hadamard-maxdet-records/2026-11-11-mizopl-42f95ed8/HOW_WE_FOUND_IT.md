# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 117` (`contributor text, unverified`). The claim itself rests solely on the explicit `117 x 117` `{+1, -1}` matrix in `object/M117.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 29`) + `[OS-1]` Border + `Schur-4` Alignment:** Four asymmetric circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^29` with zero PAF sum build an order-116 Goethals-Seidel Hadamard core `H_116`. Singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent yields `335 * 29^57` (`+5.3179%` over Rokicki 2005 and `+3.0769%` over open `PR #541`).
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 117` while preserving the exact matrix bytes (`sha256: 42f95ed8b8e5f4e621f80d9cf82e3b092a02ab210f6dc649ccc18f09e14e35f9`), original `2026-11-10` baseline snapshot dates, and all credits.
