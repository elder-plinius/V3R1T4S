# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 105` (`contributor text, unverified`). The claim itself rests solely on the explicit `105 x 105` `{+1, -1}` matrix in `object/M105.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 26`) + `[OS-1]` Border + Unfrozen Sherman-Morrison Ascent:** Four asymmetric circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^26` with zero PAF sum build an order-104 Goethals-Seidel Hadamard core `H_104`. Singly 3-normalized `[OS-1]` bordering followed by unfrozen Sherman-Morrison cofactor ascent reaches `7413 * 26^50` (`+8.0164%` over Rokicki 2005 and `+2.9297%` over open `PR #539`).
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 105` while preserving the exact matrix bytes (`sha256: c6c7e3d360076fdccb389c5c77f4512d5035fbdbc6f4773178f4609370c69e4d`), original `2026-11-10` baseline snapshot dates, and all credits.
