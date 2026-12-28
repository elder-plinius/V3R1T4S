# Hosted calibration baselines

Sources for the Cambridge Cluster Database Kob-Andersen crystal files, first fetched with single plain requests (User-Agent "V3R1T4S-verifier") on 2026-12-28. These files are not included in this package. `verify-it-yourself/fetch_baselines.py`, called by `verify-it-yourself/run_checks.sh`, downloads them into a cache outside the package (`${XDG_CACHE_HOME:-$HOME/.cache}/v3r1t4s-kob-andersen/`) and verifies every downloaded or cached file against the pinned SHA-256 values below. A mismatch fails the check.

| file | url | fetched (UTC) | HTTP | sha256 |
|---|---|---|---|---|
| BLJ_60_prim.ascii | https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_60_prim.ascii | 2026-12-28T22:58:43Z | 200 | 473197c6e1b56581433c816c569ec0bc39c72e29c84a51a1ff5ebcc6a2479650 |
| BLJ_256_prim.ascii | https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_256_prim.ascii | 2026-12-28T22:58:44Z | 200 | cedba77dfdf6627a882a42ede5935a87b2dddf77bd15ab644f2bc8777048064b |
| BLJ_320_prim.ascii | https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_320_prim.ascii | 2026-12-28T22:58:45Z | 200 | b9844df8e11f97565c0c95a33158ee00fcec57abd4b23d9b10032a7cbf7201c3 |

Credit: Maximilian Amsler and Stefan Goedecker, J. Chem. Phys. 133, 224104 (2010); hosted by the Cambridge Cluster Database (David J. Wales), https://www-wales.ch.cam.ac.uk/CCD.html.
