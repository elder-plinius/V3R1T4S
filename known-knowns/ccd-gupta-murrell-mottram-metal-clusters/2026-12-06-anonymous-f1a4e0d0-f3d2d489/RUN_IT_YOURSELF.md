# Run it yourself

From this folder, in a fresh shell with Python 3 and numpy (scipy only for the optional posted-file check):

    sh verify-it-yourself/run_checks.sh

Expected output (about 30-60 s on a laptop; most of it is the 40-digit Decimal energy and the 321 x 321 Hessian):

    integrity: all files match SHA256SUMS
    energy (40-digit Decimal): -143.291815546715869 eV
    |E - claimed| = 1.307e-13 eV
    gradient max-norm: 1.187e-12 (needs < 1e-10)
    table row N = 107: -143.279843; margin 0.011972547 eV (needs >= 1e-4)
    Hessian: 6 near-zero modes, 0 negative, 7th smallest |lambda| 0.0968
    note: V3R1T4S_POSTED_107 not set; the posted-file polish check was skipped (see the-record-we-beat/TABLE.md)
    PASS

Optional full check: extract member 107 of https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/points/all.tar
and run `V3R1T4S_POSTED_107=path/to/107 sh verify-it-yourself/run_checks.sh`; it adds
"polished posted 107: -143.279843019 eV; above the object by 0.011972528 eV".
Rebuild the object: how-we-built-it/README.md (basin hopping is stochastic; a rerun may find a different minimum).
