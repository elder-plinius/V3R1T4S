# The record we beat

status_source: https://www-wales.ch.cam.ac.uk/CCD.html
index fetched: 2026-12-28T22:58:45Z (single curl GET, User-Agent "V3R1T4S-verifier"), HTTP 200
sha256 of index page: 9662d9a7fcf599815e22d6dae7fbdeac8b71cf7892f836284f2d0769383183c8
index links: BLJ60, BLJ256, BLJ320 under NEW_BINARY_LJ_MINIMA

Compared cell (partial win p1 uses the lowest value hosted for any size):
- url: https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_320_prim.ascii
- fetched: 2026-12-28T22:58:45Z (single curl GET), HTTP 200, Last-Modified: Mon, 28 Feb 2011 18:40:32 GMT, Content-Length: 3907
- sha256: b9844df8e11f97565c0c95a33158ee00fcec57abd4b23d9b10032a7cbf7201c3
- header line: "#  Energy (SF, cutoff=2.5): -7.5015"; lattice-sum re-evaluation -7.501545990872 (40-atom Bbmm primitive cell, tiles to 320 = 256 A + 64 B)
- p1 threshold: -7.501546 - 1e-3 = -7.502546

Other hosted files (calibration):
- https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_60_prim.ascii fetched 2026-12-28T22:58:43Z, HTTP 200, sha256 473197c6e1b56581433c816c569ec0bc39c72e29c84a51a1ff5ebcc6a2479650, header -7.4903, lattice sum -7.490329824909
- https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_256_prim.ascii fetched 2026-12-28T22:58:44Z, HTTP 200, sha256 cedba77dfdf6627a882a42ede5935a87b2dddf77bd15ab644f2bc8777048064b, header -7.4281, lattice sum -7.428094489521

Our value: object/BLJ_720_p1_record.ascii, E/N = -7.515428084743, margin 0.013882 below -7.501546.
The checks download these files into an external cache and verify them against the pinned SHA-256 values above, so they use data byte-identical to these fetches.
