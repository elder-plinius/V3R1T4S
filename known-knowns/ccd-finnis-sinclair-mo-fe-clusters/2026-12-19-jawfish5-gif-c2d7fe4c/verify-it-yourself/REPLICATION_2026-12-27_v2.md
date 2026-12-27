# Fresh replication receipt v2, 2026-12-27 (Finnis-Sinclair Fe_74, PR #1513)

Prospective preregistration: how-we-built-it/PREREG.v2.md, frozen_utc 2026-12-27T17:33:26Z, sha256
1fadcea9a89ffe46ab4b34f9a62e9cf921f90d7241bbf4429d5aef7c4fae912f (read-only; identical to the frozen copy
replication/PREREG.v2.frozen-copy.md kept outside the package).
v2 supersedes only the negative-control definitions of v1 (how-we-built-it/PREREG.md, frozen_utc
2026-12-27T17:29:43Z, sha256 ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a). The v1
preregistration and the v1 receipt (verify-it-yourself/REPLICATION_2026-12-27.md, sha256
d9ca9f63a4b0eeaa7a2e11cc4469afb957ec4793d0c9bb3454ee7bdeff187b83) are kept unchanged as the v1 audit record.
Original discovery and packaging date: 2026-12-19. Replication date: 2026-12-27.
v2 replication start 2026-12-27T17:34:04Z, end 2026-12-27T17:34:06Z, both after the v2 freeze (start 38 s after).
Driver: replication/replicate_v2.sh outside the package, sha256 7c736dd92987f286e8a3025698b6c07a7aebc0429fab6423502013032acd18ab.
Raw output sha256 7a43e0d3ae727b0c4beab5dba65118d058a00de54513fcee5fb7e8f79b69c284.

## Result against the frozen pass rule (unchanged from v1)

- Frozen hashes at run time all match PREREG.v2.md: object c2d7fe4c...b74, run_checks.sh 6fa14e4e...e16,
  check_fe74.py 3853a3f3...dc9, fscore.py bf31122b...1d2, polished posted structure ff6e47f8...997,
  problem statement c49366b8...c92, points.tgz d95407e5...624, table page 0f1edac7...9e6.
- Runs A and B of the unchanged frozen checker: exit 0, last line PASS.
- Energy -266.726084348285669417 eV (40-digit Decimal), |E - claimed| = 4.175e-16 eV (< 1e-15); to 12 decimals -266.726084348286 eV.
- Gradient 2-norm 4.043e-23 (< 1e-10); 222x222 Hessian: 6 near-zero modes, 0 negative; smallest vibrational eigenvalue 5.7812e-01.
- Margin over the table (-266.6987191961): 0.027365152 eV. Margin over the polished posted structure (-266.698719196108373197): 0.027365152 eV.
- Calibration on 10 posted Fe point files: largest difference 5.26e-11 eV (< 1e-7). Posted Fe_74 polished by the checker: -266.698719196108, above the object by 0.027365152 eV.

## Negative controls

- N1 (v2): atom 1 x-coordinate 1.731033888493712550439042 -> 1.831033888493712550439042 (+0.1 A), SHA256SUMS
  regenerated in the copy. Byte diff: exactly 1 byte of object/Fe_74.txt changed (cmp -l offset 3, '7' -> '8'),
  only line 1 changed, size unchanged (6274 bytes); no other package file differs except SHA256SUMS. Result: exit 1,
  last line FAIL. Rejected by the physics checks themselves: "FAIL reason: object Fe_74 gradient norm too large"
  (gradient 8.326e-01), "FAIL reason: object Fe_74 is not a certified local minimum" (3 near-zero modes, 2 negative),
  "FAIL reason: energy does not match the claimed value" (|E - claimed| = 3.492e-02), plus both margin failures and
  "FAIL reason: object sha256 differs from the claimed object". PASS.
- N2 (v1 definition): object replaced by the bundled polished posted structure, SHA256SUMS regenerated; only
  object/Fe_74.txt differs (plus SHA256SUMS). exit 1, last line FAIL, "FAIL reason: object sha256 differs from the
  claimed object" and "FAIL reason: energy does not match the claimed value" present. PASS.
- N3 (v1 definition): middle ASCII digit of the object changed (byte offset 3140, '7' -> '1'), exactly 1 byte,
  SHA256SUMS not regenerated. exit 1, "SHA256SUMS mismatch", last line FAIL. PASS.
- N4 (v2): Fe_74 row of the table page changed from -266.6987191961 to -266.6987191962 by binary-safe byte
  replacement. Byte diff: exactly 1 byte differs (cmp -l offset 14157, '1' -> '2'); size 27714 bytes both; CRLF
  count 739 both (recounted with Python after the run, because the driver's grep -c line printed 0 for both files
  and is not a valid count); the N4 package copy is identical to the package. exit 1, last line FAIL,
  "FAIL reason: supplied table page Fe_74 row differs from the recorded table value". PASS.

All four negative controls exit 1 with last line FAIL and their expected rejection strings, and each differs from
the untouched original only in the intended bytes.

The package was unchanged by the replication: the 20 files listed in SHA256SUMS verify OK. The original receipt of
2026-12-19 is verify-it-yourself/RECEIPTS.md and is kept unchanged.

## Full output

```
replication_start_utc: 2026-12-27T17:34:04Z
prereg: how-we-built-it/PREREG.v2.md
frozen_utc: 2026-12-27T17:33:26Z
mode: -r--r--r--
1fadcea9a89ffe46ab4b34f9a62e9cf921f90d7241bbf4429d5aef7c4fae912f  repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/PREREG.v2.md
1fadcea9a89ffe46ab4b34f9a62e9cf921f90d7241bbf4429d5aef7c4fae912f  replication/PREREG.v2.frozen-copy.md
PREREG.v2.md identical to frozen copy
v1 audit record (must be unchanged):
ff2ea79a33758b66ce6e98256f743dc25de8e73b79a83b92203e2b071349be8a  repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/PREREG.md
d9ca9f63a4b0eeaa7a2e11cc4469afb957ec4793d0c9bb3454ee7bdeff187b83  repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/verify-it-yourself/REPLICATION_2026-12-27.md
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

== package SHA256SUMS before run (listed files; PREREG.v2.md is new and not yet listed) ==
HOW_WE_FOUND_IT.md: OK
INDEX.csv: OK
README.md: OK
RUN_IT_YOURSELF.md: OK
how-we-built-it/PREREG.md: OK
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
verify-it-yourself/REPLICATION_2026-12-27.md: OK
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

== N1 (v2): atom 1 x-coordinate +0.1 Angstrom, SHA256SUMS regenerated ==
atom 1 x: 1.731033888493712550439042 -> 1.831033888493712550439042 (token byte offsets 0..25)
files differing from untouched package (excluding SHA256SUMS):
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/work_v2/N1/object/Fe_74.txt differ
cmp -l byte differences in object (offset, old octal, new octal):
   3  67  70
bytes differing in object: 1
line diff of object:
1c1
< 1.731033888493712550439042  2.110882210917398082561528  1.165120203579621747329857
---
> 1.831033888493712550439042  2.110882210917398082561528  1.165120203579621747329857
sizes: 6274 vs 6274
copy integrity: OK (regenerated)
integrity: all files match SHA256SUMS
object sha256: 55507611fe76b203c31ed3e2dc8e6bb72e250b853d5e2ea026dae0b9f4004811 (DOES NOT MATCH the claimed object)
FAIL reason: object sha256 differs from the claimed object
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.691166403203324006
object Fe_74: gradient 2-norm (40-digit Decimal) 8.326e-01 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 3 near-zero modes (|lambda| < 1e-6), 2 negative; eigenvalues 1-8: -9.3855e-04 -4.5804e-04 -1.0881e-14 -1.7297e-15 2.4066e-15 1.9933e-04 5.7530e-01 5.9870e-01
object Fe_74: min interatomic distance 2.2644 A; connected (pairs closer than d): yes
FAIL reason: object Fe_74 gradient norm too large
FAIL reason: object Fe_74 is not a certified local minimum
FAIL reason: energy does not match the claimed value
|E - claimed| = 3.492e-02
table row FS_Fe N = 74: -266.6987191961; margin table - object = -0.007552793 eV (needs >= 1e-4)
FAIL reason: margin below the table is less than 1e-4 eV
posted Fe_74 polished (bundled): energy (40-digit Decimal) -266.698719196108373197
posted Fe_74 polished (bundled): gradient 2-norm (40-digit Decimal) 3.669e-23 (needs < 1e-10)
posted Fe_74 polished (bundled): analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -4.0000e-14 -1.8006e-14 -9.6685e-15 -6.0744e-15 -4.7550e-15 3.5052e-15 6.7644e-01 6.8325e-01
posted Fe_74 polished (bundled): min interatomic distance 2.2431 A; connected (pairs closer than d): yes
margin polished posted - object = -0.007552793 eV (needs >= 1e-4)
FAIL reason: margin below the polished posted structure is less than 1e-4 eV
largest difference of sorted pair-distance spectra, object vs polished posted: 1.0831 A (different basins)
note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped
      (pass it as the second argument, or set V3R1T4S_FS_FE_POINTS; see RUN_IT_YOURSELF.md)
object check failed
FAIL
exit 1

== N2: incumbent (bundled polished posted structure) substituted for object, SHA256SUMS regenerated ==
files differing from untouched package (excluding SHA256SUMS):
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/work_v2/N2/object/Fe_74.txt differ
N2 object is byte-identical to the bundled polished posted structure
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

== N3: one-digit tamper of object (middle ASCII digit, as in v1), SHA256SUMS NOT regenerated ==
changed byte offset 3140 from 7 to 1
files differing from untouched package:
Files repo/known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/object/Fe_74.txt and replication/work_v2/N3/object/Fe_74.txt differ
cmp -l byte differences in object:
3141  67  61
N3 SHA256SUMS identical to package SHA256SUMS (not regenerated)
SHA256SUMS mismatch
FAIL
exit 1

== N4 (v2): supplied CCD table page with the Fe_74 row changed by binary-safe byte replacement ==
original Fe_74 row: -266.6987191961 -> changed Fe_74 row: -266.6987191962 (value byte offsets 14142..14156)
cmp -l byte differences in table page (offset, old octal, new octal):
14157  61  62
bytes differing in table page: 1
sizes: original 27714, altered 27714
CRLF count: original 0, altered 0
sha256:
0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6  inputs/FS_Fe_iron_fs.html
c03ce310e7db7c623943e3d6863272789a01ffb1e9528744258728a7503de131  replication/work_v2/table_wrong_v2.html
files differing in N4 package copy:
(none)
integrity: all files match SHA256SUMS
object sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (matches the claimed object)
object atoms: 74
object Fe_74: energy (40-digit Decimal) -266.726084348285669417
object Fe_74: gradient 2-norm (40-digit Decimal) 4.043e-23 (needs < 1e-10)
object Fe_74: analytic Hessian 222x222 (double): 6 near-zero modes (|lambda| < 1e-6), 0 negative; eigenvalues 1-8: -9.8500e-15 2.8906e-15 7.2166e-15 8.1139e-15 1.0426e-14 1.2459e-14 5.7812e-01 6.0101e-01
object Fe_74: min interatomic distance 2.2644 A; connected (pairs closer than d): yes
|E - claimed| = 4.175e-16
supplied CCD FS_Fe table page sha256 c03ce310e7db7c623943e3d6863272789a01ffb1e9528744258728a7503de131: Fe_74 row -266.6987191962 (Cs)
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

== package unchanged by replication ==
listed files OK: 20
 M known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/SHA256SUMS
 M known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/README.md
?? known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/PREREG.md
?? known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/how-we-built-it/PREREG.v2.md
?? known-knowns/ccd-finnis-sinclair-mo-fe-clusters/2026-12-19-jawfish5-gif-c2d7fe4c/verify-it-yourself/REPLICATION_2026-12-27.md
replication_end_utc: 2026-12-27T17:34:06Z
```
