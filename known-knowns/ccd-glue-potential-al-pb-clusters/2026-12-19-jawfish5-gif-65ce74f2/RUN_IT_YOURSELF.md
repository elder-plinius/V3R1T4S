# Run it yourself

From this folder, in a fresh shell with Python 3 and numpy:

    sh verify-it-yourself/run_checks.sh

Expected output (about a minute on a laptop):

    integrity: all files match SHA256SUMS
    === Pb_120 (glue PB, N = 120) ===
    object Pb_120 sha256: 65ce74f2f5b2e0f591664c545a0e34984b0383bb8569d26464554d91970f0220 (matches the claimed object)
    object Pb_120: atoms 120
    object Pb_120: energy double -196.742914732040 ; energy 45-digit Decimal -196.7429147320396129634106 ; ...
    ...
    table row Pb_120: -196.361528; margin table - object = 0.381386732 eV (needs >= 1e-4)
    margin polished posted - object = 0.381386925 eV (needs >= 1e-4)
    largest difference of sorted pair-distance spectra, object vs polished posted: 0.9091 A (different basins)
    === Al_123 ... === Al_104 ... === Al_130 ...
    note: no CCD points directories given; calibration on posted point files and polishing of the posted
          structures were skipped (the bundled polished posted structures are checked above).
    PASS

Full output: verify-it-yourself/RECEIPTS.md.

Optional calibration and posted-file check: download and unpack
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/points/all.tar (sha256 1275b2f6...c336) and
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/lead/points/all.tar (sha256 dfb0e972...cbeb),
and the table pages
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/table.html (sha256 50029efb...ddddd4) and
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/lead/table.html (sha256 dce45e7b...68bef), then run

    V3R1T4S_GLUE_AL_POINTS=al/points V3R1T4S_GLUE_PB_POINTS=pb/points \
    V3R1T4S_GLUE_AL_TABLE=al/table.html V3R1T4S_GLUE_PB_TABLE=pb/table.html sh verify-it-yourself/run_checks.sh

It adds, for each metal, a calibration on 10 posted point files (Al_17, 36, 58, 77, 95, 112, 141, 156, 171, 186;
Pb_14, 29, 47, 63, 82, 97, 111, 128, 143, 157), a check of the posted point-file sha256 values, a polish of each
posted structure (numpy Newton), and a re-read of the four table rows.

Rebuild the objects: how-we-built-it/README.md (20 s hunts with glue_hunt.c, then polishing; the search is timing
dependent, so a rerun may stop at a different minimum).
