# Receipts (real output, 2026-12-19T16:41Z, Linux, Python 3.13.5, numpy 2.5.5)

```
$ sh verify-it-yourself/run_checks.sh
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
```
Exit code 0.

With V3R1T4S_FS_FE_POINTS set to the CCD FS_Fe points.tgz (sha256 d95407e5...5624) and V3R1T4S_FS_FE_TABLE set to the
CCD FS_Fe iron_fs.html fetched 2026-12-19T16:36:11Z (sha256 0f1edac7...79e6):

```
$ V3R1T4S_FS_FE_POINTS=points.tgz V3R1T4S_FS_FE_TABLE=iron_fs.html sh verify-it-yourself/run_checks.sh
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
```
Exit code 0.
