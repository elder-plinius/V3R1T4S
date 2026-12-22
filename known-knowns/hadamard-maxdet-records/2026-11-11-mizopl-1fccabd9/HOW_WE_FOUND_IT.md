# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 109` (`contributor text, unverified`). The claim itself rests solely on the explicit `109 x 109` `{+1, -1}` matrix in `object/M109.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 27`) + `[OS-1]` Border + `Schur-4` Alignment:** Four asymmetric circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^27` with zero PAF sum build an order-108 Goethals-Seidel Hadamard core `H_108`. Singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent yields `309 * 27^53` (`+19.8565%` over Rokicki 2005, `+6.1856%` over merged `PR #155`, and `+4.0404%` over open `PR #540`).
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 109` while preserving the exact matrix bytes (`sha256: 1fccabd94b96c84918d52a1b7d1f19073c5e9a096fc63bf93d7896d683926e7a`), original `2026-11-10` baseline snapshot dates, and all credits.
