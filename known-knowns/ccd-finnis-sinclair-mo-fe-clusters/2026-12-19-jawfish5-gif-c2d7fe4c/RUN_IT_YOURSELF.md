# Run it yourself

From this folder, in a fresh shell with Python 3 and numpy:

    sh verify-it-yourself/run_checks.sh

Expected output (a few seconds on a laptop):

    integrity: all files match SHA256SUMS
    object sha256: c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74 (matches the claimed object)
    object atoms: 74
    object Fe_74: energy (40-digit Decimal) -266.726084348285669417
    ...
    table row FS_Fe N = 74: -266.6987191961; margin table - object = 0.027365152 eV (needs >= 1e-4)
    ...
    margin polished posted - object = 0.027365152 eV (needs >= 1e-4)
    largest difference of sorted pair-distance spectra, object vs polished posted: 1.0831 A (different basins)
    note: no CCD FS_Fe points directory given; calibration and the posted-file polish were skipped
    PASS

Full output: verify-it-yourself/RECEIPTS.md.

Optional calibration and posted-file check: download
https://www-wales.ch.cam.ac.uk/~wales/CCD/FS_Fe/points.tgz (sha256 d95407e5...5624) and
https://www-wales.ch.cam.ac.uk/~wales/CCD/FS_Fe/iron_fs.html (sha256 0f1edac7...79e6) and run

    V3R1T4S_FS_FE_POINTS=points.tgz V3R1T4S_FS_FE_TABLE=iron_fs.html sh verify-it-yourself/run_checks.sh

It adds the 10-file calibration (Fe_23, 25, 29, 50, 61, 63, 66, 74, 80, 82; largest difference about 5.3e-11 eV), the
posted Fe_74 polish (above the object by 0.027365152 eV) and the table-row check.

Rebuild the object: how-we-built-it/README.md (shrink start from CCD Fe_75, seed 74013, 32 s of basin hopping, then
40-digit polishing; basin hopping is timing dependent, so a rerun may stop at a different minimum).
