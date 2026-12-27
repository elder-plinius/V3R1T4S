# Fresh replication receipt: modified-Dzugutov N = 138 (replication date 2026-12-27)

Prospectively registered fresh replication of the fixed object object/mDzugutov_138.txt
(sha256 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1), discovered on 2026-12-18.
Preregistration: how-we-built-it/PREREG.md, frozen 2026-12-27T17:29:43Z,
sha256 9d35508cb70d0e83fb42a2a0ba26e4cc7a3c30a885ea713b9200e9dd910be07e.
The replication started at 2026-12-27T17:30:08Z, 25 s after the freeze. The original discovery date
(2026-12-18) and this replication date (2026-12-27) are distinct. The 2026-12-18 receipt is kept
unchanged in verify-it-yourself/RECEIPTS.md.

The driver copied the package to a clean working copy, regenerated SHA256SUMS there for the added
how-we-built-it/PREREG.md and the appended note in how-we-built-it/README.md, ran
verify-it-yourself/run_checks.sh, and ran the preregistered calibration, live-table and negative-control
checks. Negative controls ran on throwaway copies only.

```
replication_start_utc: 2026-12-27T17:30:08Z
prereg_freeze_utc: 2026-12-27T17:29:43Z
prereg_sha256: 9d35508cb70d0e83fb42a2a0ba26e4cc7a3c30a885ea713b9200e9dd910be07e
python: Python 3.13.5; numpy: 2.5.5

== frozen file hashes at run time
42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1  repo/known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c/object/mDzugutov_138.txt
dfd75611d74424dedca8bc118dd7f0cae86f0584debae3aaed24b2c8edf727b1  repo/known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c/verify-it-yourself/check_mdz138.py
85116e2d8ece2fefc3d7e198dcabdf9844d2406f1688c9474e2989b8b2b2184e  repo/known-knowns/ccd-dzugutov-zetterling-polytetrahedral-clusters/2026-12-18-jawfish5-gif-42d9442c/verify-it-yourself/run_checks.sh
81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29  inputs/138

== package SHA256SUMS as committed (expected: how-we-built-it/README.md FAILED, PREREG.md unlisted)
how-we-built-it/README.md: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
== regenerated SHA256SUMS (17 files)
17

== run 1: sh verify-it-yourself/run_checks.sh
integrity: all files match SHA256SUMS
object sha256: 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1 (matches the claimed object)
object atoms: 138
energy (40-digit Decimal): -353.652112900508000000
|E - claimed| = 0.000e+00
gradient 2-norm (40-digit Decimal): 1.0032e-24 ; max-norm 2.6198e-25 (needs < 1e-10)
Hessian 414x414 (step 1e-5): 6 near-zero modes (|lambda| < 1e-6), 0 negative; 7th eigenvalue 6.860908
Hessian step 1e-4: 6 near-zero modes, 0 negative
min interatomic distance 1.006270; connected components 1
table row mDzugutov N = 138: -353.530975; margin table - object = 0.121137901 (needs >= 1e-4)
note: no posted CCD point file given; the posted-file polish check was skipped
      (pass it as the second argument, or set V3R1T4S_POSTED_138; see the-record-we-beat/TABLE.md)
PASS
exit code: 0

== run 2: V3R1T4S_POSTED_138=<CCD posted 138> sh verify-it-yourself/run_checks.sh
integrity: all files match SHA256SUMS
object sha256: 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1 (matches the claimed object)
object atoms: 138
energy (40-digit Decimal): -353.652112900508000000
|E - claimed| = 0.000e+00
gradient 2-norm (40-digit Decimal): 1.0032e-24 ; max-norm 2.6198e-25 (needs < 1e-10)
Hessian 414x414 (step 1e-5): 6 near-zero modes (|lambda| < 1e-6), 0 negative; 7th eigenvalue 6.860908
Hessian step 1e-4: 6 near-zero modes, 0 negative
min interatomic distance 1.006270; connected components 1
table row mDzugutov N = 138: -353.530975; margin table - object = 0.121137901 (needs >= 1e-4)
posted CCD point file sha256: 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29 (matches the 2026-12-18 fetch)
posted 138 as published: E = -353.530975423400 (numpy)
posted 138 polished (numpy L-BFGS): E = -353.530975473714; gradient 2-norm 1.878e-09; above the object by 0.121137427 (needs >= 1e-4)
PASS
exit code: 0

== calibration: checker numpy energy vs header energy of ten posted CCD mDzugutov point files
N=134 atoms=134 header=-343.3860669009 computed=-343.386066900894 |diff|=6.253e-12 OK
N=135 atoms=135 header=-345.7254115256 computed=-345.725411525559 |diff|=4.053e-11 OK
N=136 atoms=136 header=-347.9975836326 computed=-347.997583632615 |diff|=1.478e-11 OK
N=137 atoms=137 header=-350.7664552889 computed=-350.766455288948 |diff|=4.758e-11 OK
N=138 atoms=138 header=-353.5309754234 computed=-353.530975423400 |diff|=2.842e-13 OK
N=139 atoms=139 header=-356.2861286341 computed=-356.286128634099 |diff|=1.478e-12 OK
N=140 atoms=140 header=-359.3147985241 computed=-359.314798524141 |diff|=4.064e-11 OK
N=141 atoms=141 header=-362.3617549139 computed=-362.361754913911 |diff|=1.057e-11 OK
N=142 atoms=142 header=-365.3791927446 computed=-365.379192744593 |diff|=7.049e-12 OK
N=147 atoms=147 header=-379.5635515744 computed=-379.563551574448 |diff|=4.843e-11 OK
calibration: largest |diff| = 4.843e-11 (needs <= 1e-6): OK

== live CCD table fetch (one attempt)
fetched_utc: 2026-12-27T17:30:14Z  HTTP 200
bytes: 43166  sha256: 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f
Last-Modified: Thu, 25 Jul 2024 14:43:56 GMT
row N = 138: 138

== NC1 tamper, integrity (line 1 x + 0.01; SHA256SUMS left as is)
line 1 x: -2.179840874277392026968902609 -> -2.169840874277392
object/mDzugutov_138.txt: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
SHA256SUMS mismatch
FAIL
exit code: 1

== NC2 tamper, physics (same perturbation; SHA256SUMS recomputed)
integrity OK files: 17
integrity: all files match SHA256SUMS
object sha256: 3c934d712af3d8226adabee7bcf8856adc51955b0886c50cb1815a20e84dc541 (differs from the claimed object; the checks below still decide)
object atoms: 138
energy (40-digit Decimal): -353.649006699201660000
|E - claimed| = 3.106e-03
FAIL reason: energy does not match the claimed value
gradient 2-norm (40-digit Decimal): 7.4923e-01 ; max-norm 6.2008e-01 (needs < 1e-10)
FAIL reason: gradient norm too large
Hessian 414x414 (step 1e-5): 3 near-zero modes (|lambda| < 1e-6), 3 negative; 7th eigenvalue 6.857839
Hessian step 1e-4: 3 near-zero modes, 3 negative
FAIL reason: not a certified local minimum (need exactly 6 near-zero modes and no negative mode)
min interatomic distance 1.006270; connected components 1
table row mDzugutov N = 138: -353.530975; margin table - object = 0.118031699 (needs >= 1e-4)
note: no posted CCD point file given; the posted-file polish check was skipped
      (pass it as the second argument, or set V3R1T4S_POSTED_138; see the-record-we-beat/TABLE.md)
object check failed
FAIL
exit code: 1

== NC3 wrong structure (object replaced by posted CCD point file 138; SHA256SUMS recomputed)
integrity OK files: 17
integrity: all files match SHA256SUMS
object sha256: 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29 (differs from the claimed object; the checks below still decide)
object atoms: 138
energy (40-digit Decimal): -353.530975423399750000
|E - claimed| = 1.211e-01
FAIL reason: energy does not match the claimed value
gradient 2-norm (40-digit Decimal): 1.2963e-03 ; max-norm 3.1185e-04 (needs < 1e-10)
FAIL reason: gradient norm too large
Hessian 414x414 (step 1e-5): 3 near-zero modes (|lambda| < 1e-6), 2 negative; 7th eigenvalue 3.637772
Hessian step 1e-4: 3 near-zero modes, 2 negative
FAIL reason: not a certified local minimum (need exactly 6 near-zero modes and no negative mode)
min interatomic distance 1.020057; connected components 1
table row mDzugutov N = 138: -353.530975; margin table - object = 0.000000423 (needs >= 1e-4)
FAIL reason: margin below 1e-4
note: no posted CCD point file given; the posted-file polish check was skipped
      (pass it as the second argument, or set V3R1T4S_POSTED_138; see the-record-we-beat/TABLE.md)
object check failed
FAIL
exit code: 1

== NC4 truncated object (last coordinate line deleted; SHA256SUMS recomputed)
lines before/after: 138 137
integrity OK files: 17
integrity: all files match SHA256SUMS
object sha256: df136f69e4b3df26cfeaf1accccda7f02212ca28850d01003378f7343f93a1a8 (differs from the claimed object; the checks below still decide)
object atoms: 137
FAIL reason: atom count is not 138
object check failed
FAIL
exit code: 1

== untouched clean copy after controls
integrity OK files: 17
PASS
exit code: 0

== repository package folder unchanged by the controls
42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1  object/mDzugutov_138.txt
9d35508cb70d0e83fb42a2a0ba26e4cc7a3c30a885ea713b9200e9dd910be07e  how-we-built-it/PREREG.md
replication_end_utc: 2026-12-27T17:30:23Z
```

Live-table row extraction from the page saved by the fetch above (the driver printed only the cell label
because each table cell is on its own HTML line): row N = 138, energy -353.530975, point group C1.
The page sha256 68d9e0fa...2c2f is identical to the 2026-12-18 snapshot in the-record-we-beat/TABLE.md.

## Result against the preregistered thresholds

| item | preregistered requirement | fresh result | met |
|---|---|---|---|
| energy | -353.652112900508, within 1e-9 | -353.652112900508000000, diff 0 | yes |
| gradient 2-norm | < 1e-10 | 1.0032e-24 | yes |
| Hessian modes | exactly 6 near-zero, 0 negative, steps 1e-5 and 1e-4 | 6 / 0 at both steps; 7th eigenvalue 6.860908 | yes |
| table margin | >= 1e-4 | 0.121137901 | yes |
| polished posted CCD margin | >= 1e-4 | 0.121137427 (polished -353.530975473714) | yes |
| calibration | ten posted files within 1e-6 | largest difference 4.843e-11 | yes |
| live table | N = 138 still -353.530975 | -353.530975, HTTP 200, 2026-12-27T17:30:14Z | yes |
| negative controls NC1-NC4 | each rejected, exit 1, FAIL | all four rejected | yes |
| run_checks.sh | PASS, exit 0 | PASS, exit 0 (both runs) | yes |

The fresh run reproduces -353.652112900508, six near-zero modes, and the 0.121137 improvement over the
polished CCD coordinates.
