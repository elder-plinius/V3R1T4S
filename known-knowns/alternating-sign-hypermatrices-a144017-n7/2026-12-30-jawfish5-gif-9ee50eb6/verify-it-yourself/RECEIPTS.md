# Receipts

Real output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-30. The checks run at `nice -n 10` with 3 threads. Wall time: 569.5 s (9 min 30 s).

Negative controls:
- NC1: one digit of the claimed value in object/witness.json changed, SHA256SUMS refreshed.
- NC2: method 2's recorded n = 7 result in object/witness.json changed, SHA256SUMS refreshed.
- NC3: a comment line appended to code/ashm_m2.cpp, SHA256SUMS refreshed.
- NC4: a byte appended to object/witness.json, SHA256SUMS not refreshed.
- NC5: the term checker given a method 1 log whose a(6) was changed by 1.

```
$ sh verify-it-yourself/run_checks.sh
== 1. Integrity: SHA256SUMS and pinned files
sha256sum -c SHA256SUMS: all 20 listed files OK
pinned object/witness.json sha256 9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c OK
pinned code/ashm_m1.cpp sha256 ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617 OK
pinned code/ashm_m2.cpp sha256 57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c OK
pinned how-we-built-it/PREREG.md sha256 67650dce16f51ebd64db302ffe414e6d1e54e97a84879588e2d047932a29b63f OK
== 2. Content of the object object/witness.json
witness target_id = 'alternating-sign-hypermatrices-a144017-n7' OK
witness tier = 'main' OK
witness sequence = 'OEIS A144017' OK
witness n = 7 OK
witness value = '57106401448859236' OK
witness calibration = {'0': '1', '1': '1', '2': '2', '3': '14', '4': '924', '5': '852960', '6': '27729279360'} OK
witness prereg_sha256 = '67650dce16f51ebd64db302ffe414e6d1e54e97a84879588e2d047932a29b63f' OK
witness run ashm_m1.cpp (method_1_forward_mitm) result_n7 = 57106401448859236 OK
code/ashm_m1.cpp sha256 ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617 matches the witness OK
witness run ashm_m2.cpp (method_2_backward_materialized_crt) result_n7 = 57106401448859236 OK
code/ashm_m2.cpp sha256 57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c matches the witness OK
witness method 2 CRT residues mod 2305843009213693951 and mod 1000000000000000003 are both 57106401448859236 OK
witness n7 layer invariants OK (L3: 8627003 D4 orbits, 68938800 states)
WITNESS: OK
== 3. Compile both counting programs and the independent brute-force checker
== 4. Calibration: a(0)..a(6) by both methods, and an independent brute force for n <= 5
A144017(0) = 1
A144017(1) = 1
  n=2 L1: orbits=1 time=0ms
  n=2 L1 total_states=2 max_F=1
  n=2 MITM combine time=0ms total_time=0ms
A144017(2) = 2
  n=3 L1: orbits=2 time=0ms
  n=3 L1 total_states=6 max_F=1
  n=3 MITM combine time=0ms total_time=0ms
A144017(3) = 14
  n=4 L1: orbits=7 time=0ms
  n=4 L2: orbits=20 time=0ms
  n=4 L2 total_states=90 max_F=5
  n=4 MITM combine time=0ms total_time=0ms
A144017(4) = 924
  n=5 L1: orbits=23 time=0ms
  n=5 L2: orbits=288 time=0ms
  n=5 L2 total_states=2040 max_F=10
  n=5 MITM combine time=0ms total_time=0ms
A144017(5) = 852960
  n=6 L1: orbits=115 time=0ms
  n=6 L2: orbits=8791 time=3ms
  n=6 L3: orbits=37738 time=112ms
  n=6 L3 total_states=297200 max_F=1882
  n=6 MITM combine time=1ms total_time=120ms
A144017(6) = 27729279360
m1 A144017(0) = 1 (expected 1) OK
m1 A144017(1) = 1 (expected 1) OK
m1 A144017(2) = 2 (expected 2) OK
m1 A144017(3) = 14 (expected 14) OK
m1 A144017(4) = 924 (expected 924) OK
m1 A144017(5) = 852960 (expected 852960) OK
m1 A144017(6) = 27729279360 (expected 27729279360) OK
TERMS: OK
CRT primes verified: p1=2305843009213693951 p2=1000000000000000003
A144017(0) = 1
A144017(1) = 1
  [M2] n=2 back-step 1 (L1): orbits=1 time=0ms
  [M2] n=2 mod p1=2 mod p2=2 combine=0ms total=0ms
A144017(2) = 2
  [M2] n=3 back-step 1 (L2): orbits=2 time=0ms
  [M2] n=3 max_F_back4=3
  [M2] n=3 mod p1=14 mod p2=14 combine=0ms total=0ms
A144017(3) = 14
  [M2] n=4 back-step 1 (L3): orbits=7 time=0ms
  [M2] n=4 back-step 2 (L2): orbits=20 time=0ms
  [M2] n=4 mod p1=924 mod p2=924 combine=0ms total=0ms
A144017(4) = 924
  [M2] n=5 back-step 1 (L4): orbits=23 time=0ms
  [M2] n=5 back-step 2 (L3): orbits=288 time=0ms
  [M2] n=5 max_F_back4=306
  [M2] n=5 mod p1=852960 mod p2=852960 combine=0ms total=0ms
A144017(5) = 852960
  [M2] n=6 back-step 1 (L5): orbits=115 time=0ms
  [M2] n=6 back-step 2 (L4): orbits=8791 time=2ms
  [M2] n=6 back-step 3 (L3): orbits=37738 time=88ms
  [M2] n=6 mod p1=27729279360 mod p2=27729279360 combine=1ms total=95ms
A144017(6) = 27729279360
m2 A144017(0) = 1 (expected 1) OK
m2 A144017(1) = 1 (expected 1) OK
m2 A144017(2) = 2 (expected 2) OK
m2 A144017(3) = 14 (expected 14) OK
m2 A144017(4) = 924 (expected 924) OK
m2 A144017(5) = 852960 (expected 852960) OK
m2 A144017(6) = 27729279360 (expected 27729279360) OK
TERMS: OK
exhaustive scan of all 3^(n^3) arrays:
  n=1: 1 (OEIS 1) match
  n=2: 2 (OEIS 2) match
ordered tuples of ASMs whose vertical partial sums stay in {0, 1}, each surviving array checked literally on all 3 n^2 lines:
  n=0: 1 (empty array convention) (OEIS 1) match
  n=1: ASMs=1 tuples=1 a(1) = 1 (OEIS 1) match
  n=2: ASMs=2 tuples=2 a(2) = 2 (OEIS 2) match
  n=3: ASMs=7 tuples=14 a(3) = 14 (OEIS 14) match
  n=4: ASMs=42 tuples=924 a(4) = 924 (OEIS 924) match
  n=5: ASMs=429 tuples=852960 a(5) = 852960 (OEIS 852960) match
BRUTE: OK
== 5. Negative controls (sections 1-4 on mutated copies)
CHECK FAILED: pinned object/witness.json sha256 433b99a3ab2baf9676f8fb282c2ec4170ed8171714c2dd920722a3f02af4060a differs from 9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c
CHECK FAILED: pinned file hash
CHECK FAILED: witness field value is '57106401448859237', expected '57106401448859236'
CHECK FAILED: witness check
nc1: REJECTED (as required)
CHECK FAILED: pinned object/witness.json sha256 31b17169b0bcf6cb400eeafaa956bfae31a71d743c213c3034373533857b4894 differs from 9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c
CHECK FAILED: pinned file hash
CHECK FAILED: run ashm_m2.cpp records result_n7 '57106401448859235', expected 57106401448859236
CHECK FAILED: witness check
nc2: REJECTED (as required)
CHECK FAILED: pinned code/ashm_m2.cpp sha256 6a9a685db0a831d992211379e3f451de551de8d077524b1e7db35cf643711043 differs from 57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c
CHECK FAILED: pinned file hash
CHECK FAILED: code/ashm_m2.cpp sha256 6a9a685db0a831d992211379e3f451de551de8d077524b1e7db35cf643711043 differs from 57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c
CHECK FAILED: witness check
nc3: REJECTED (as required)
CHECK FAILED: SHA256SUMS
CHECK FAILED: pinned object/witness.json sha256 75fd89ba7e6a08db89167dd597526e1d4ca4348d1da91535eeaa148cc5101ed9 differs from 9ee50eb6bef6e1322d6a37d5d43983b82e66aad55967e6e269cf2c3218f77f1c
CHECK FAILED: pinned file hash
nc4: REJECTED (as required)
NC5 (m1 log with a(6) changed) A144017(6) = 27729279361 (expected 27729279360) MISMATCH
TERMS: FAIL
NC5: REJECTED (as required)
== 6. Full recomputation of A144017(7) with method 1 (code/ashm_m1.cpp, 3 threads)
A144017(0) = 1
A144017(1) = 1
  n=2 L1: orbits=1 time=0ms
  n=2 L1 total_states=2 max_F=1
  n=2 MITM combine time=0ms total_time=0ms
A144017(2) = 2
  n=3 L1: orbits=2 time=0ms
  n=3 L1 total_states=6 max_F=1
  n=3 MITM combine time=0ms total_time=0ms
A144017(3) = 14
  n=4 L1: orbits=7 time=0ms
  n=4 L2: orbits=20 time=0ms
  n=4 L2 total_states=90 max_F=5
  n=4 MITM combine time=0ms total_time=0ms
A144017(4) = 924
  n=5 L1: orbits=23 time=0ms
  n=5 L2: orbits=288 time=0ms
  n=5 L2 total_states=2040 max_F=10
  n=5 MITM combine time=0ms total_time=0ms
A144017(5) = 852960
  n=6 L1: orbits=115 time=0ms
  n=6 L2: orbits=8791 time=2ms
  n=6 L3: orbits=37738 time=94ms
  n=6 L3 total_states=297200 max_F=1882
  n=6 MITM combine time=1ms total_time=101ms
A144017(6) = 27729279360
  n=7 L1: orbits=694 time=0ms
  n=7 L2: orbits=390816 time=262ms
  n=7 L3: orbits=8627003 time=78665ms
  n=7 L3 total_states=68938800 max_F=13027
  [n=7 MITM] 1000000 / 8627003 orbits (11.6%) elapsed=50.2s
  [n=7 MITM] 2000000 / 8627003 orbits (23.2%) elapsed=98.1s
  [n=7 MITM] 3000000 / 8627003 orbits (34.8%) elapsed=148.9s
  [n=7 MITM] 4000000 / 8627003 orbits (46.4%) elapsed=200.5s
  [n=7 MITM] 5000000 / 8627003 orbits (58.0%) elapsed=253.8s
  [n=7 MITM] 6000000 / 8627003 orbits (69.5%) elapsed=313.0s
  [n=7 MITM] 7000000 / 8627003 orbits (81.1%) elapsed=374.4s
  [n=7 MITM] 8000000 / 8627003 orbits (92.7%) elapsed=432.5s
  n=7 MITM combine time=478434ms total_time=557934ms
A144017(7) = 57106401448859236
m1 A144017(0) = 1 (expected 1) OK
m1 A144017(1) = 1 (expected 1) OK
m1 A144017(2) = 2 (expected 2) OK
m1 A144017(3) = 14 (expected 14) OK
m1 A144017(4) = 924 (expected 924) OK
m1 A144017(5) = 852960 (expected 852960) OK
m1 A144017(6) = 27729279360 (expected 27729279360) OK
m1 A144017(7) = 57106401448859236 (expected 57106401448859236) OK
TERMS: OK
m1 n=7 L3 orbits = 8627003 (witness 8627003) OK
m1 n=7 L3 states = 68938800 (witness 68938800) OK
m1 n=7 max_F3 = 13027 (witness 13027) OK
INVARIANTS: OK
== 7. Consistency of the recorded second-method result (method 2, code/ashm_m2.cpp)
witness: method 1 result_n7 = 57106401448859236, method 2 result_n7 = 57106401448859236, value = 57106401448859236
witness: method 2 CRT residues = ['57106401448859236', '57106401448859236']
RECORDED METHOD 2: OK
Method 2 is not rerun at n = 7 here (about 10 more minutes). The reproduce skeptic reran it at n = 7 and obtained 57106401448859236 (panel/reproduce.md).
== 8. Result
PASS
```
