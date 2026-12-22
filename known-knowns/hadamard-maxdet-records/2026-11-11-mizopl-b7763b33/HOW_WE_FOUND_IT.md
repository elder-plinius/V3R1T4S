# How we found it (contributor text, unverified)

This note summarizes the search workflow for order `n = 89` (`contributor text, unverified`). The claim itself rests solely on the explicit `89 x 89` `{+1, -1}` matrix in `object/M089.txt` and the exact integer verifier in `verify-it-yourself/verify.py`.

- **Closed-Four `4 x k` Hadamard Switching on `Paley(43) x H_2` + `[OS-1]` Triplet Border:** Starting from the order-88 Kronecker product core `Paley(43) x H_2`, switching closed-four `4 x k` subarrays preserves `H_88 H_88^T = 88 I_88` while unlocking higher `[OS-1]` triplet excess `||H_88 w||_1`. Zero-excess row alignment and 2-column `Schur-4` border ascent reach `226 * 22^43` and provide an explicit `89 x 89` witness where Orrick's archived catalog carried none.
- **Split provenance:** Originally discovered and packaged on `2026-11-11` as part of combined submission `PR #1053` (`2026-11-11-mizopl-ad8e212a`); repackaged here as a standalone single-order submission for `n = 89` while preserving the exact matrix bytes (`sha256: b7763b3336d5852105538221d915399dbefdec36b02b5c569bcd076af8a63ec6`), original `2026-11-10` baseline snapshot dates, and all credits.
