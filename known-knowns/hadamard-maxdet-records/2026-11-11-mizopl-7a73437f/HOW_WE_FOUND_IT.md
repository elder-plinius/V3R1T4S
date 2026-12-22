# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 101` (`contributor text, unverified`). The claim itself rests solely on the explicit `101 x 101` `{+1, -1}` matrix in `object/M101.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Doubly 3-Normalized `[OS-2]` Core on Switched `H_100` + Coupled Rank-2 Unfreezing:** Simultaneously 3-normalizing a row triplet and a column triplet of a switched order-100 Hadamard core `H_100` into `4 x 97` and `97 x 4` borders, followed by coupled rank-2 Sherman-Morrison determinant updates, lifts `D_norm(101)` from `7110 * 25^48` to `7626 * 25^48` (`+7.2574%`, Barba ratio `0.860635`).
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 101` while preserving the exact matrix bytes (`sha256: 7a73437f328d439894c0371878c17a9e83e0a93b2c04e0fdf90d8fbb8effc8b4`), original `2026-11-10` baseline snapshot dates, and all credits.
