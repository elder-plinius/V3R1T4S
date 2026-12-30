# Receipts

Real output of `sh verify-it-yourself/run_checks.sh`, run from the package folder with `nice -n 10` and 3 threads. Another unrelated job was using about 3 cores of the machine at the same time, so the wall time (9 min 39 s) is longer than on an idle machine.

Negative controls:
- NC1: one character of object/p30.g6 changed, SHA256SUMS refreshed.
- NC2: one edge removed from the edge list in object/witness.json, SHA256SUMS refreshed.
- NC3: the E_7 witness independent set in object/witness.json altered, SHA256SUMS refreshed.
- NC4: code/cert_subspace_mt.cpp changed, SHA256SUMS refreshed.
- NC5: a byte appended to object/p30.g6, SHA256SUMS not refreshed.
- NC6: vertex 0 of the graph isolated; both checkers must report has_Ek=1 at k = 8.

```
$ sh verify-it-yourself/run_checks.sh
== 1. Integrity: SHA256SUMS and pinned files
sha256sum -c SHA256SUMS: all 21 listed files OK
pinned object/p30.g6 sha256 d89350fea6ea2b2c33ac5afd617e77fd028ee8adb38acccbdc2d09acb31c9ee2 OK
pinned object/witness.json sha256 e8f08c25b9512dd42d720a89f98277df7961390571f26778e9bb3a22acd28d6a OK
pinned code/cert_bouchet_mt.cpp sha256 45493375460e43edfb598bfa7dd2f6e45138f6c99c5eb19644bb761b28e82295 OK
pinned code/cert_subspace_mt.cpp sha256 f59bb4a165bc5135d7224307b9aa817439e5e58dec26d7c4bdd848180e6d8a0e OK
pinned how-we-built-it/PREREG.md sha256 b6713c8e78defadc6f95be92dd769ea208ed0aab89f1123bc503b86be4da7a16 OK
== 2. Structure of the object and the E_7 witness (beta >= 7)
object/p30.g6: n=30 edges=232
witness edge list matches object/p30.g6 (232 edges)
structure: bordered Paley graph P_29 + K_1 (quadratic residues mod 29: [1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28]); degrees 29 x 15, 1 x 29
E_7 witness: 14 local complementations [10, 11, 7, 13, 12, 16, 19, 14, 21, 15, 17, 20, 23, 18] give independent set [22, 24, 25, 26, 27, 28, 29] (size 7), so beta(G) >= 7
WITNESS: OK
== 3. Compile the two checkers and calibrate them
complement_C6  g6=EUxo         bfs_beta=2 orbit=132 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
Bae10_0        g6=ICQ`fm}~w    bfs_beta=3 orbit=8712 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
Bae10_1        g6=ICQ`fn}no    bfs_beta=3 orbit=8712 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
Bae10_2        g6=ICQdbh{NO    bfs_beta=3 orbit=8712 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
Bae10_3        g6=ICQb`pzlw    bfs_beta=3 orbit=8712 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
Bae10_4        g6=ICQb`twlw    bfs_beta=3 orbit=8712 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
Bae10_5        g6=IUZ~vz}}o    bfs_beta=3 orbit=8712 M1(k=beta,k=beta+1)=(1, 0) M2=(1, 0) OK=True
random 7-vertex graphs: 30/30 agree (BFS beta; M1 and M2 give has_Ek=1 at beta and 0 at beta+1)
CALIBRATION SUMMARY: 37/37 cases agree
CALIBRATION: OK
== 4. Exhaustive certification of beta(G) = 7 on object/p30.g6 (3 threads)
METHOD1_BOUCHET g6=]hfNNdxnI{dxDxa{gnHDxcVdGnHGnGcVeHDxPGnLCa{yHDxyHDx|Ca{nPGnHyHDxfgcVf~~~~w n=30 target_k=7 has_Ek=1 jobs=27 nodes=7464298 time=0.20s
Method 1 Bouchet (code/cert_bouchet_mt.cpp): has_Ek=1 at k=7 (expected 1) OK
METHOD2_SUBSPACE g6=]hfNNdxnI{dxDxa{gnHDxcVdGnHGnGcVeHDxPGnLCa{yHDxyHDx|Ca{nPGnHyHDxfgcVf~~~~w n=30 target_k=7 has_Ek=1 jobs=27 nodes=1433155 time=0.01s
Method 2 subspace (code/cert_subspace_mt.cpp): has_Ek=1 at k=7 (expected 1) OK
METHOD1_BOUCHET g6=]hfNNdxnI{dxDxa{gnHDxcVdGnHGnGcVeHDxPGnLCa{yHDxyHDx|Ca{nPGnHyHDxfgcVf~~~~w n=30 target_k=8 has_Ek=0 jobs=27 nodes=15690529791 time=431.63s
Method 1 Bouchet (code/cert_bouchet_mt.cpp): has_Ek=0 at k=8 (expected 0) OK
METHOD2_SUBSPACE g6=]hfNNdxnI{dxDxa{gnHDxcVdGnHGnGcVeHDxPGnLCa{yHDxyHDx|Ca{nPGnHyHDxfgcVf~~~~w n=30 target_k=8 has_Ek=0 jobs=27 nodes=15690529791 time=122.52s
Method 2 subspace (code/cert_subspace_mt.cpp): has_Ek=0 at k=8 (expected 0) OK
== 5. Negative controls (each must be rejected)
    CHECK FAILED: pinned object/p30.g6 sha256 7d39b6ebaf4e0884e8a87510ee7a35c4fce4aa68a251045e2665d986a93d2536 differs from d89350fea6ea2b2c33ac5afd617e77fd028ee8adb38acccbdc2d09acb31c9ee2
    CHECK FAILED: pinned file hash
    WITNESS CHECK FAILED: witness graph6 differs from object/p30.g6
    WITNESS CHECK FAILED: witness edge list differs from object/p30.g6
    WITNESS CHECK FAILED: graph is not the bordered Paley graph P_29 + K_1
    CHECK FAILED: witness check
nc1: REJECTED (as required)
    CHECK FAILED: pinned object/witness.json sha256 12f961e845da047d4b84a1baf61de4c35deaca1231eb86186ea42dd2e0b81a37 differs from e8f08c25b9512dd42d720a89f98277df7961390571f26778e9bb3a22acd28d6a
    CHECK FAILED: pinned file hash
    WITNESS CHECK FAILED: witness edge list differs from object/p30.g6
    CHECK FAILED: witness check
nc2: REJECTED (as required)
    CHECK FAILED: pinned object/witness.json sha256 90d0993ea635d28dc2aaceb20fc789a053ac19c3efa3a760c02c4c1604299632 differs from e8f08c25b9512dd42d720a89f98277df7961390571f26778e9bb3a22acd28d6a
    CHECK FAILED: pinned file hash
    WITNESS CHECK FAILED: E_7 witness does not give an independent set of size >= 7 (internal edges [(0, 24), (0, 26), (0, 28)])
    CHECK FAILED: witness check
nc3: REJECTED (as required)
    CHECK FAILED: pinned code/cert_subspace_mt.cpp sha256 545dac5c346b760b6c1f4a4e7184a9120015458a15acc4b5e9a34afae9013467 differs from f59bb4a165bc5135d7224307b9aa817439e5e58dec26d7c4bdd848180e6d8a0e
    CHECK FAILED: pinned file hash
nc4: REJECTED (as required)
    CHECK FAILED: SHA256SUMS
    CHECK FAILED: pinned object/p30.g6 sha256 3325cf98bc72668f97911c5fd7212b740e919a9ac0e16a75048c631f772e2664 differs from d89350fea6ea2b2c33ac5afd617e77fd028ee8adb38acccbdc2d09acb31c9ee2
    CHECK FAILED: pinned file hash
    CHECK FAILED: witness check
nc5: REJECTED (as required)
NC6 mutated graph6: ]HDJJdxNI{dxDxA{gnHDxCVdGnHGnGcVcHDxPGnHCa{iHDxYHDx\Ca{nPGnHyHDxFgcVd~~~~w
METHOD1_BOUCHET g6=]HDJJdxNI{dxDxA{gnHDxCVdGnHGnGcVcHDxPGnHCa{iHDxYHDx\Ca{nPGnHyHDxFgcVd~~~~w n=30 target_k=8 has_Ek=1 jobs=27 nodes=3867127 time=0.11s
NC6 (m1, vertex 0 isolated): has_Ek=1, REJECTED (as required)
METHOD2_SUBSPACE g6=]HDJJdxNI{dxDxA{gnHDxCVdGnHGnGcVcHDxPGnHCa{iHDxYHDx\Ca{nPGnHyHDxFgcVd~~~~w n=30 target_k=8 has_Ek=1 jobs=27 nodes=15230754 time=0.13s
NC6 (m2, vertex 0 isolated): has_Ek=1, REJECTED (as required)
== 6. Result
PASS

real	9m39.436s
user	27m44.026s
sys	0m2.746s
```
