# The record we beat

## Glue lead table
- Table: Cambridge Cluster Database, glue-potential lead clusters (J. P. K. Doye and S. C. Hendy, Eur. Phys. J. D 22, 99, 2003; Lim-Ong-Ercolessi 1992 potential)
- URL: https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/lead/table.html
- Fetched (UTC): 2026-12-19T17:50:47Z, 2026-12-19T18:02:05Z and 2026-12-19T18:15:51Z, plain curl; HTTP 200; 25545 bytes;
  sha256 dce45e7bfc9e7aa1887d2addfc710a6626b40a7c1684839da5186e1d08668bef (same bytes at all three fetches)
- Selected headers (2026-12-19): Last-Modified: Thu, 25 Jul 2024 14:43:07 GMT; ETag: "63c9-61e1369b5d4c0"; Content-Type: text/html
- Extracted cell: N = 120, point group C1, energy -196.361528 eV.
- Posted point file: https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/lead/points/120, HTTP 200, 7440 bytes,
  sha256 d0c755aebc2eba2842b96f217921d5fa7a9e7552f339ab5491915e0f1520d0ce (same at 18:02:05Z and 18:15:51Z; same bytes as
  member points/120 of lead/points/all.tar, sha256 dfb0e9720734e2943b34cf6bdce6971546b44071f9df87b021482cd8fb46cbeb).
  Energy as published -196.361527806736 eV; polished -196.361527806737593788 eV.
- Jon Doye's Oxford mirror: http://doye.chem.ox.ac.uk/jon/structures/lead/table.html, fetched 2026-12-19 during packaging,
  HTTP 200, same sha256 dce45e7b...68bef.

## Glue aluminium table
- Table: Cambridge Cluster Database, glue-potential aluminium clusters (J. P. K. Doye, J. Chem. Phys. 119, 1136, 2003; Ercolessi-Adams 1994 potential)
- URL: https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/table.html
- Fetched (UTC): 2026-12-19T17:50:47Z, 2026-12-19T18:02:05Z and 2026-12-19T18:15:51Z, plain curl; HTTP 200; 30223 bytes;
  sha256 50029efbfe52219a705e6ed89fa8a84f7504088714a808230de1eabd82ddddd4 (same bytes at all three fetches)
- Selected headers (2026-12-19): Last-Modified: Thu, 25 Jul 2024 14:43:39 GMT; ETag: "760f-61e136b9e1cc0"; Content-Type: text/html
- Extracted cells: N = 123, C1, -362.088084 eV; N = 104, C1, -303.576439 eV; N = 130, C1, -383.890586 eV.
- Posted point files (https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/points/<N>), same bytes at 18:02:05Z and
  18:15:51Z and as members of Al/points/all.tar (sha256 1275b2f6cbabe4d34a091a01a968597847aab310104730017953b6ef8b71c336):
  - points/123: 7626 bytes, sha256 cf040472dbeb58c7448ab1e86f31fedf79b417cde28d417758639e5316d2535d; as published -362.088084137565 eV; polished -362.088084137567361359 eV
  - points/104: 6448 bytes, sha256 448d61e35ba8d5d3740f67c794594ca66e272b30f9a428b24cfd68fb7df41ea2; as published -303.576438546015 eV; polished -303.576438546043009339 eV
  - points/130: 7931 bytes, sha256 4126d9b8924511213194fb60a2bee666ca3acb8d375dbb6aedea830356bf13e7; as published -383.890586142594 eV; polished -383.890586142595052478 eV
- Jon Doye's Oxford mirror: http://doye.chem.ox.ac.uk/jon/structures/Al/table.html, fetched 2026-12-19 during packaging,
  HTTP 200, same sha256 50029efb...ddddd4.

## Polished posted structures bundled here
Each file is the posted structure after polishing (our computation from the posted file). The checker evaluates them directly.
- Pb_120_posted_polished.txt: sha256 678825cb15fc90a8a0e99fbabd5da4301b4ac0b2549e524410831635e197c4a8
- Al_123_posted_polished.txt: sha256 97576332c5b43c4a74f988afa4da6fb177f537d1667beb8618fc280253c857cd
- Al_104_posted_polished.txt: sha256 91f2a5b7257a913e52bb1df4b810cc4b68bea2c74508f4990ee07f18428c9163
- Al_130_posted_polished.txt: sha256 eda04eef43ec5aee150cc750de26d98247352e753f43da4ec694479d0a54aabb

To recheck from the posted files, set V3R1T4S_GLUE_AL_POINTS and V3R1T4S_GLUE_PB_POINTS to the unpacked points
directories and run verify-it-yourself/run_checks.sh.

## Potential sources
- Alglue.f (Wales GMIN, Ercolessi-Adams Al glue): sha256 2a62f5bf1116d77ae10500c1f0c7aa9e321f0fd1606b38f1121445de95f00e3c
- Pbglue.f (Wales GMIN, Lim-Ong-Ercolessi Pb glue): sha256 f6ba3efa31b0aaef7593b39a394f3000cd6afaf8e6020062166a3afa4b533893
The spline constants in verify-it-yourself/glue_core.py are copied digit for digit from these files.
