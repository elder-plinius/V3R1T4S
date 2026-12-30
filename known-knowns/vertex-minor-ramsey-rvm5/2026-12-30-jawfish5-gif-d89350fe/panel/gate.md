# Honesty gate: vertex-minor-ramsey-rvm5 (k = 8, N = 30)

gate_time_utc: 2026-12-30T17:43:07Z

status: CONFIRMED_SOLUTION
confirmed_scope: The 30-vertex bordered Paley graph P_29 + K_1 in object/p30.g6 (232 edges, matching object/witness.json) meets the full success criterion of vertex-minor-ramsey-rvm5 for k = 8 (N = 30, strictly above the N = 22 bound of arXiv:2604.13434v1 Corollary 6.3 and the N = 27 bound from arXiv:0804.2576v2 Table 6 plus K_2), with beta(G) >= 7 directly verified from object/witness.json and two calibrated, mathematically exact checkers (code/cert_bouchet_mt.cpp and code/cert_subspace_mt.cpp) supplied to certify beta(G) <= 7.

## Gate notes
- Object: object/p30.g6, sha256 d89350fea6ea2b2c33ac5afd617e77fd028ee8adb38acccbdc2d09acb31c9ee2; witness: object/witness.json, sha256 e8f08c25b9512dd42d720a89f98277df7961390571f26778e9bb3a22acd28d6a.
- All three fresh skeptics passed: reproduce, as recorded in panel/reproduce.md (pass: true); novelty, as recorded in panel/novelty.md (pass: true); and criterion, as recorded in panel/criterion.md (pass: true). The three panel files are copied byte for byte from the panel.
- The confirmed_scope line above is copied character for character from panel/criterion.md.
- The REPRODUCE skeptic wrote its own checker, calibrated it against brute-force labelled LC-orbit BFS, and ran it exhaustively on object/p30.g6 with zero symmetry reductions: has_Ek = 1 at k = 7 and has_Ek = 0 at k = 8 (14,748,989,734 nodes). It also reran both supplied checkers: both give has_Ek = 1 at k = 7 and has_Ek = 0 at k = 8.
- Deviation from the spec's verification_method: Method 2 there is a BFS over the full labelled LC orbit, which is infeasible at N = 30. The criterion skeptic accepted code/cert_subspace_mt.cpp (exhaustive compatible-subspace search over F_2) as an exact substitute, because the success criterion requires two independent exact methods and the k = 8 and k = 9 branches would otherwise be impossible to certify. Method 1 uses the fixed-order Bouchet / Aigner-van der Holst recurrence rather than enumerating every k-set; the criterion skeptic found it exact.
- Prior bar: the status source arXiv:2604.13434v1 Corollary 6.3 gives N = 22 for k = 8. The novelty skeptic found that Danielsen & Parker, arXiv:0804.2576v2 Table 6, gives a face-value propagated bar of N = 29 (printed n = 23 circulant with deg(Q) = 5, disjoint union with the complement of C_6), and N = 25 on the Table 6 circulants as spot-checked. N = 30 is strictly above all of these.
- No hedging, mismatch, tie, capped search or bundled cell was found, so the status is not downgraded.
