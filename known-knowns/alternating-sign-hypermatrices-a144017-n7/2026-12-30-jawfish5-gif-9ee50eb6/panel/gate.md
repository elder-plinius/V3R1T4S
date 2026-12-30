# Honesty gate: alternating-sign-hypermatrices-a144017-n7 (full win, A144017(7))

gate_time_utc: 2026-12-30T18:23:09Z

status: CONFIRMED_SOLUTION
confirmed_scope: Two independent C++ implementations (forward row-major exact 128-bit meet-in-the-middle DP in claim/code/ashm_m1.cpp and backward column-major materialized 2-prime CRT DP in claim/code/ashm_m2.cpp) each reproduce A144017(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360 and report A144017(7) = 57106401448859236, which is absent from the live OEIS A144017 DATA as of 2026-12-30 and literally satisfies the full success criterion subject to REPRODUCE confirming the n = 7 value and NOVELTY confirming absence from the literature.

## Gate notes
- Object: object/witness.json, sha256 9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c.
- All three fresh skeptics passed: reproduce, as recorded in panel/reproduce.md (pass: true); novelty, as recorded in panel/novelty.md (pass: true); and criterion, as recorded in panel/criterion.md (pass: true). The three panel files are copied byte for byte from the panel.
- The confirmed_scope line above is copied character for character from panel/criterion.md.
- The confirmed_scope names paths relative to the reviewed claim folder (claim/code/ashm_m1.cpp, claim/code/ashm_m2.cpp). In this package those files are code/ashm_m1.cpp and code/ashm_m2.cpp, byte for byte the same (sha256 ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617 and 57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c).
- The two conditions in the confirmed_scope were met. REPRODUCE (panel/reproduce.md) wrote its own independent meet-in-the-middle DP modulo a fresh prime 999999999999999989 and obtained a(7) mod 999999999999999989 = 57106401448859236, and reran the author's code/ashm_m2.cpp at n = 7, which also gave A144017(7) = 57106401448859236. It also confirmed a(0)..a(5) by an independent brute force from the definition. NOVELTY (panel/novelty.md) found a(7) absent from live OEIS A144017 (DATA, revision history and drafts), from V3R1T4S (TROPHY_CASE.md, known-knowns/, releases, open and closed pull requests) and from the searched 2025-2026 literature and code.
- Caveat recorded by the criterion skeptic: both programs belong to the same algorithmic family (D_4-orbit partial-sum DP with vertical-reversal meet-in-the-middle) and were written by the same author. The success criterion explicitly lists "the same DP under a different layer order" as a valid example of different methods, and the two programs differ in layer direction, state orientation, transition operator, middle-layer execution, canonicalization, hashing and arithmetic.
- No hedging, mismatch, tie, capped search or bundled cell was found, so the status is not downgraded.
