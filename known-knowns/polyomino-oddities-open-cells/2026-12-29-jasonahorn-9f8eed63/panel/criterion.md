context: isolated fresh CLI session (criterion)
confirmed_scope: For the heptomino #./##/#./##/.# listed as Birotary / Unsolved in Sicherman’s main Heptomino Oddities table at the documented re-fetch, object/tiling.json exhibits an edge-connected 469-cell figure tiled by 67 congruent copies whose union has exactly half-turn symmetry about (0,0).

Full success, main-table existence branch. One odd tiling suffices; no minimum, priority or holeless result is inferred.

Table check: I used the re-fetch recorded in TABLE.md (2026-12-29 04:25:38–39 UTC), not a separate live request. Both pages, all four images and the witness matched their recorded SHA-256 digests. sources/hep.html lines 45–52 place 7ounsz.png under Birotary / Unsolved. I separated connected regions of each fill colour and sampled cell centres at 8-pixel intervals. Up to translation, rotation and reflection, the three main lists partition all 108 shapes: 70 solved (1,274 drawn tiles), 35 Unsolved and 3 Impossible. The mask matches exactly once, in Unsolved, row 1 position 9. Neither of the 2 holeless variants matches.

Geometry check: check.py and raster.py both passed. Independent counts gave 39 direct and 28 reflected copies, with every listed cell covered exactly once and no others covered. All 469 cells lie in one edge-connected component spanning 11 by 79. The centre is fixed and 234 opposite pairs account for the rest. Of eight square-grid symmetries about the bounding-box centre, only identity and the half-turn preserve the figure. Symmetric differences contain 848 cells for either quarter-turn, 360 for either axial reflection and 816 for either diagonal reflection.

The definition concerns the union, not tile boundaries: zero tiles have a half-turned counterpart. The 34 enclosed empty components exclude a holeless claim. This is an exact witness, not a statistical inference.
pass: true
