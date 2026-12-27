# Fresh replication receipt, 2026-12-27 (Finnis-Sinclair Fe_74, PR #1513)

Prospective preregistration: how-we-built-it/PREREG.md, frozen_utc 2026-12-27T17:29:43Z, sha256
ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a.
Original discovery and packaging date: 2026-12-19. Replication date: 2026-12-27.
Replication start 2026-12-27T17:30:00Z, end 2026-12-27T17:30:02Z, both after the freeze (17 s after).
Driver: replication/replicate.sh outside the package, sha256 b8a53884dc233f0360bb01dadad23a4c8e538db49fa960338c7370328d928b9c.
Raw output sha256 f04cfb6353d4684edf4784907ac431376fc232744e32631d6f85bf60fc4fdde6.

## Result against the frozen pass rule

- Runs A and B of the unchanged frozen checker: exit 0, last line PASS.
- Energy -266.726084348285669417 eV (40-digit Decimal), |E - claimed| = 4.175e-16 eV (< 1e-15); to 12 decimals -266.726084348286 eV.
- Gradient 2-norm 4.043e-23 (< 1e-10); 222x222 Hessian: 6 near-zero modes, 0 negative; smallest vibrational eigenvalue 5.7812e-01.
- Margin over the table (-266.6987191961): 0.027365152 eV. Margin over the polished posted structure (-266.698719196108373197): 0.027365152 eV.
- Calibration on 10 posted Fe point files: largest difference 5.26e-11 eV (< 1e-7). Posted Fe_74 polished by the checker: -266.698719196108, above the object by 0.027365152 eV.
- Negative controls N2, N3, N4: exit 1, last line FAIL, expected rejection strings present.
- Negative control N1 (preregistered: middle ASCII digit of object/Fe_74.txt, byte offset 3140, the last digit of a coordinate): exit 1, last line FAIL, rejected ONLY by "FAIL reason: object sha256 differs from the claimed object". The energy, gradient and Hessian were unchanged within the thresholds, so the preregistered requirement of at least one physics rejection was NOT met. N1 is recorded as failed on that requirement.
- N4 caveat: the altered table page was rewritten by Python text mode, which also converted its CRLF line endings to LF (26975 bytes instead of 27714). The Fe_74 row change was the intended one and the checker rejected it with "FAIL reason: supplied table page Fe_74 row differs from the recorded table value", but the control copy differed in more bytes than intended.
- A post-hoc diagnostic, not preregistered and not a replacement for N1 (run 2026-12-27T17:30:27Z): changing the first digit of the first coordinate, with SHA256SUMS regenerated, was rejected on physics (gradient norm too large, not a certified local minimum, energy does not match the claimed value, both margins), exit 1, last line FAIL.
- The package was unchanged by the replication: the 18 files listed in the original SHA256SUMS still verify OK.

The original receipt of 2026-12-19 is verify-it-yourself/RECEIPTS.md and is kept unchanged.

## Full output

```
replication_start_utc: 2026-12-27T17:30:00Z
prereg: how-we-built-it/PREREG.md
frozen_utc: 2026-12-27T17:29:43Z
ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a  repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/PREREG.md
python: Python 3.13.5; numpy: 2.5.5

== frozen file hashes at run time ==
c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74  object/Fe_74.txt
ff6e47f81d184b50e58ddc2f618afb894e6042e5e457a936b5c3cbc165884997  the-record-we-beat/Fe_74_posted_polished_40digit.txt
6fa14e4efcd14bcbd421d90dd752dad1b0eb89d42ff5632225249958576dfe16  verify-it-yourself/run_checks.sh
3853a3f34fbd04cb77b069f2c130ba9ad4dc3c46b1100f89aaced1d2d1d8fdc9  verify-it-yourself/check_fe74.py
bf31122bf20cc55701ea39451e66425a577383453b7546514a2865e53c7c71d2  verify-it-yourself/fscore.py
c49366b8d58aad583e7d4b2acec42e2d61f03fbb40c318f87f4dcd6052d7fc92  repo/known-unknowns/packings-physics/ccd-finnis-sinclair-mo-fe-clusters.md
d95407e5ee2e55fc4149531f2e5a2d65c39c53f633c5fb839f0f3dc834665624  inputs/FS_Fe_points.tgz
0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6  inputs/FS_Fe_iron_fs.html

== package SHA256SUMS before run (PREREG.md is new and not yet listed) ==
HOW_WE_FOUND_IT.md: OK
INDEX.csv: OK
README.md: OK
RUN_IT_YOURSELF.md: OK
how-we-built-it/README.md: OK
how-we-built-it/fs.c: OK
object/Fe_74.txt: OK
panel/criterion.md: OK
panel/gate.md: OK
panel/novelty.md: OK
panel/reproduce.md: OK
the-record-we-beat/Fe_74_posted_polished_40digit.txt: OK
the-record-we-beat/PRIOR_ART.md: OK
the-record-we-beat/TABLE.md: OK
verify-it-yourself/RECEIPTS.md: OK
verify-it-yourself/check_fe74.py: OK
verify-it-yourself/fscore.py: OK
verify-it-yourself/run_checks.sh: OK
exit 0

== run A: sh verify-it-yourself/run_checks.sh (no optional inputs) ==
integrity: all files match SHA256SUMS
object sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (matches the claimed object)
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.726084348285669417
object Fe_74: gradient 2-norm (40-digit Decimal) 4.043e-23 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -9.8500e-15 2.8906e-15 7.2166e-15 8.1139e-15 1.0426e-14 1.2459e-14 5.7812e-01 6.0101e-01
object Fe_74: min interatomic distance 2.2644 A; connected (pairs closer than d): yes
|E - claimed| = 4.175e-16
table row FS_Fe N = 74: -266.6987191961; margin table - object = 0.027365152 eV (needs >= 1e-4)
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = 0.027365152 eV (needs >= 1e-4)
largest difference of sorted pair-distance spectra, object vs polished posted: 1.0831 A (different basins)
note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped
      (pass it as the second argument, or set V3R1T4S_FS_FE_POINTS; see RUN_IT_YOURSELF.md)
PASS
exit 0

== run B: with CCD FS_Fe points.tgz and table page ==
integrity: all files match SHA256SUMS
object sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (matches the claimed object)
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.726084348285669417
object Fe_74: gradient 2-norm (40-digit Decimal) 4.043e-23 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -9.8500e-15 2.8906e-15 7.2166e-15 8.1139e-15 1.0426e-14 1.2459e-14 5.7812e-01 6.0101e-01
object Fe_74: min interatomic distance 2.2644 A; connected (pairs closer than d): yes
|E - claimed| = 4.175e-16
supplied CCD FS_Fe table page sha256 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6: Fe_74 row -266.6987191961 (Cs)
table row FS_Fe N = 74: -266.6987191961; margin table - object = 0.027365152 eV (needs >= 1e-4)
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = 0.027365152 eV (needs >= 1e-4)
largest difference of sorted pair-distance spectra, object vs polished posted: 1.0831 A (different basins)
calibration Fe_23: table -76.0972258361, numpy -76.0972258361 (|diff| 1.73e-11), 40-digit -76.0972258361 (|diff| 1.73e-11)
calibration Fe_25: table -82.9401777754, numpy -82.9401777754 (|diff| 3.99e-12), 40-digit -82.9401777754 (|diff| 4.02e-12)
calibration Fe_29: table -97.9671258647, numpy -97.9671258647 (|diff| 2.71e-11), 40-digit -97.9671258647 (|diff| 2.71e-11)
calibration Fe_50: table -175.4720023772, numpy -175.4720023772 (|diff| 2.34e-11), 40-digit -175.4720023772 (|diff| 2.33e-11)
calibration Fe_61: table -218.1706708567, numpy -218.1706708567 (|diff| 4.55e-11), 40-digit -218.1706708567 (|diff| 4.55e-11)
calibration Fe_63: table -225.3540809484, numpy -225.3540809484 (|diff| 2.41e-11), 40-digit -225.3540809484 (|diff| 2.41e-11)
calibration Fe_66: table -236.2673351249, numpy -236.2673351249 (|diff| 4.11e-11), 40-digit -236.2673351249 (|diff| 4.11e-11)
calibration Fe_74: table -266.6987191961, numpy -266.6987191961 (|diff| 3.05e-11), 40-digit -266.6987191961 (|diff| 3.06e-11)
calibration Fe_80: table -290.2862867297, numpy -290.2862867296 (|diff| 5.26e-11), 40-digit -290.2862867296 (|diff| 5.26e-11)
calibration Fe_82: table -297.7575236300, numpy -297.7575236300 (|diff| 4.21e-11), 40-digit -297.7575236300 (|diff| 4.20e-11)
calibration: 10 posted Fe point files, largest |computed - table| = 5.26e-11 eV (needs < 1e-7)
posted CCD FS_Fe point file 74 sha256: f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521 (matches the 2026-12-19 fetch)
posted Fe_74 as published: E = -266.698719196069; polished (numpy Newton, 2 steps): E = -266.698719196108; gradient 2-norm 6.499e-14
posted Fe_74 polished is above the object by 0.027365152 eV (needs >= 1e-4)
PASS
exit 0

== N1: one-digit tamper of object, SHA256SUMS regenerated ==
changed byte offset 3140 from 7 to 1
files differing from untouched package (excluding SHA256SUMS):
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/work/N1/object/Fe_74.txt differ
bytes differing in object: 1
copy integrity: OK (regenerated)
integrity: all files match SHA256SUMS
object sha256: e2b9bd9e878fbfe29c05f529f06a034aa15978b50db5c51de490d2920b842662 (DOES NOT MATCH the claimed object)
FAIL reason: object sha256 differs from the claimed object
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.726084348285669417
object Fe_74: gradient 2-norm (40-digit Decimal) 5.740e-22 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -9.8500e-15 2.8906e-15 7.2166e-15 8.1139e-15 1.0426e-14 1.2459e-14 5.7812e-01 6.0101e-01
object Fe_74: min interatomic distance 2.2644 A; connected (pairs closer than d): yes
|E - claimed| = 4.175e-16
table row FS_Fe N = 74: -266.6987191961; margin table - object = 0.027365152 eV (needs >= 1e-4)
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = 0.027365152 eV (needs >= 1e-4)
largest difference of sorted pair-distance spectra, object vs polished posted: 1.0831 A (different basins)
note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped
      (pass it as the second argument, or set V3R1T4S_FS_FE_POINTS; see RUN_IT_YOURSELF.md)
object check failed
FAIL
exit 1

== N2: incumbent (bundled polished posted structure) substituted for object, SHA256SUMS regenerated ==
files differing from untouched package (excluding SHA256SUMS):
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/work/N2/object/Fe_74.txt differ
copy integrity: OK (regenerated)
integrity: all files match SHA256SUMS
object sha256: ff6e47f81d184b50e58ddc2f618afb894e6042e5e457a936b5c3cbc165884997 (DOES NOT MATCH the claimed object)
FAIL reason: object sha256 differs from the claimed object
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.698719196108373197
object Fe_74: gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
object Fe_74: min interatomic distance 2.2431 A; connected (pairs closer than d): yes
FAIL reason: energy does not match the claimed value
|E - claimed| = 2.737e-02
table row FS_Fe N = 74: -266.6987191961; margin table - object = 0.000000000 eV (needs >= 1e-4)
FAIL reason: margin below the table is less than 1e-4 eV
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = 0.000000000 eV (needs >= 1e-4)
FAIL reason: margin below the polished posted structure is less than 1e-4 eV
largest difference of sorted pair-distance spectra, object vs polished posted: 0.0000 A (different basins)
FAIL reason: object and posted structure have the same pair-distance spectrum
note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped
      (pass it as the second argument, or set V3R1T4S_FS_FE_POINTS; see RUN_IT_YOURSELF.md)
object check failed
FAIL
exit 1

== N3: one-digit tamper of object, SHA256SUMS NOT regenerated ==
changed byte offset 3140 from 7 to 1
files differing from untouched package:
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/work/N3/object/Fe_74.txt differ
SHA256SUMS mismatch
FAIL
exit 1

== N4: supplied CCD table page with the Fe_74 row changed ==
original Fe_74 row: -266.6987191961
changed Fe_74 row: -266.6987191962
cmp: EOF on replication/work/table_wrong.html after byte 26975
bytes differing in table page: 26082
files differing in N4 package copy:
integrity: all files match SHA256SUMS
object sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (matches the claimed object)
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.726084348285669417
object Fe_74: gradient 2-norm (40-digit Decimal) 4.043e-23 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -9.8500e-15 2.8906e-15 7.2166e-15 8.1139e-15 1.0426e-14 1.2459e-14 5.7812e-01 6.0101e-01
object Fe_74: min interatomic distance 2.2644 A; connected (pairs closer than d): yes
|E - claimed| = 4.175e-16
supplied CCD FS_Fe table page sha256 89bfa6ef480727e64072d7bcf2600e4baaabc7e8c209eb80d0b8255cde23e5f8: Fe_74 row -266.6987191962 (Cs)
FAIL reason: supplied table page Fe_74 row differs from the recorded table value
table row FS_Fe N = 74: -266.6987191961; margin table - object = 0.027365152 eV (needs >= 1e-4)
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = 0.027365152 eV (needs >= 1e-4)
largest difference of sorted pair-distance spectra, object vs polished posted: 1.0831 A (different basins)
calibration Fe_23: table -76.0972258361, numpy -76.0972258361 (|diff| 1.73e-11), 40-digit -76.0972258361 (|diff| 1.73e-11)
calibration Fe_25: table -82.9401777754, numpy -82.9401777754 (|diff| 3.99e-12), 40-digit -82.9401777754 (|diff| 4.02e-12)
calibration Fe_29: table -97.9671258647, numpy -97.9671258647 (|diff| 2.71e-11), 40-digit -97.9671258647 (|diff| 2.71e-11)
calibration Fe_50: table -175.4720023772, numpy -175.4720023772 (|diff| 2.34e-11), 40-digit -175.4720023772 (|diff| 2.33e-11)
calibration Fe_61: table -218.1706708567, numpy -218.1706708567 (|diff| 4.55e-11), 40-digit -218.1706708567 (|diff| 4.55e-11)
calibration Fe_63: table -225.3540809484, numpy -225.3540809484 (|diff| 2.41e-11), 40-digit -225.3540809484 (|diff| 2.41e-11)
calibration Fe_66: table -236.2673351249, numpy -236.2673351249 (|diff| 4.11e-11), 40-digit -236.2673351249 (|diff| 4.11e-11)
calibration Fe_74: table -266.6987191961, numpy -266.6987191961 (|diff| 3.05e-11), 40-digit -266.6987191961 (|diff| 3.06e-11)
calibration Fe_80: table -290.2862867297, numpy -290.2862867296 (|diff| 5.26e-11), 40-digit -290.2862867296 (|diff| 5.26e-11)
calibration Fe_82: table -297.7575236300, numpy -297.7575236300 (|diff| 4.21e-11), 40-digit -297.7575236300 (|diff| 4.20e-11)
calibration: 10 posted Fe point files, largest |computed - table| = 5.26e-11 eV (needs < 1e-7)
posted CCD FS_Fe point file 74 sha256: f4ba563383f32f5ba7872ae183f9358af0e44ad6e2b1bfa5d4982fb0a4506521 (matches the 2026-12-19 fetch)
posted Fe_74 as published: E = -266.698719196069; polished (numpy Newton, 2 steps): E = -266.698719196108; gradient 2-norm 6.499e-14
posted Fe_74 polished is above the object by 0.027365152 eV (needs >= 1e-4)
object check failed
FAIL
exit 1

== package unchanged after replication ==
18
?? known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/PREREG.md
replication_end_utc: 2026-12-27T17:30:02Z
```

## Post-hoc diagnostic (not preregistered)

```
post-hoc diagnostic, NOT preregistered, run_utc: 2026-12-27T17:30:27Z
purpose: see whether a one-digit change in a leading significant digit is rejected on physics; does not replace preregistered N1
changed byte offset 0 from 1 to 2
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/posthoc_N1_diagnostic/object/Fe_74.txt differ
integrity: all files match SHA256SUMS
object sha256: d99a79febcc2e8d03382038dd59af5a6c72af77739523b459a1e4e75ec4b51cc (DOES NOT MATCH the claimed object)
FAIL reason: object sha256 differs from the claimed object
object atoms: 74
object Fe_74: energy (40-digit Decimal) -263.438610901321075686
object Fe_74: gradient 2-norm (40-digit Decimal) 8.641e+00 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 3 near-zero modes (|lambda| < 1e-6), 3 negative; eigenvalues 1-8: -2.2885e+00 -1.3870e+00 -3.7306e-03 -4.6238e-15 -2.6007e-15 8.2006e-15 3.7376e-03 2.0969e-02
object Fe_74: min interatomic distance 1.6702 A; connected (pairs closer than d): yes
FAIL reason: object Fe_74 gradient norm too large
FAIL reason: object Fe_74 is not a certified local minimum
FAIL reason: energy does not match the claimed value
|E - claimed| = 3.287e+00
table row FS_Fe N = 74: -266.6987191961; margin table - object = -3.260108295 eV (needs >= 1e-4)
FAIL reason: margin below the table is less than 1e-4 eV
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = -3.260108295 eV (needs >= 1e-4)
FAIL reason: margin below the polished posted structure is less than 1e-4 eV
largest difference of sorted pair-distance spectra, object vs polished posted: 1.0472 A (different basins)
note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped
      (pass it as the second argument, or set V3R1T4S_FS_FE_POINTS; see RUN_IT_YOURSELF.md)
object check failed
FAIL
exit 1
```
