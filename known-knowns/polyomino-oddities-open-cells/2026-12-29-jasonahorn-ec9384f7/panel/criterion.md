context: fresh isolated Hermes CLI oneshot (CRITERION)
confirmed_scope: The 17 congruent copies of “#../###/.#./##.” in object/square-hit.json tile an edge-connected 119-cell figure whose only nonidentity symmetry is the half-turn about (0,0), witnessing the Birotary entry marked “Unsolved” in the 2026-12-29 UTC re-fetch of Sicherman’s Heptomino Oddities.
criterion: Full success under CLAIM.md:6, “it shows '?' or 'Unsolved' for (P, S)”, not a smaller-count claim.

live: TABLE.md records pre-claim fetches. At 07:30:13–07:30:14 UTC my review/live.py obtained HTTP 200 and byte equality for table/hep.html and all four Birotary images, one GET each (review/live.out). The page calls an oddity “a symmetrical figure formed by an odd number of copies of a polyomino.” Lines 45–52 put table/7ounsz.png under “Unsolved”, distinct from “Impossible” and “Holeless Variants”.

identification: review/raster.py reconstructed the coloured tile interiors and compared free shapes, not just labels. review/raster.out reports “35 free types 35 match diagrams 1” for the unsolved list: top row, ordinal 20, outline origin (682,1), exact mask as drawn. The 70 solved, 35 unsolved and 3 impossible types partition 108 types. All 70 solved unions admit a half-turn; 62 have a prototile without one, ruling out a requirement that the rotation permute the tiles in an odd tiling.

geometry: review/witness.py recovered each placement from its three-way junction and perpendicular unit steps. review/witness.out gives “determinants {1: 10, -1: 7} distinct 119 multiplicities {1: 119} edge components [119]”. Reflections are allowed. The union has 59 opposite pairs and the origin. Any symmetry fixes the centroid and preserves the two boundary directions as a set. The 15 by 17 box forbids swapping axes; “occupied (-7, 2) both absent (7, 2) (-7, -2)” excludes both axial mirrors.

subsumption: The supplied 11-copy lateral and diagonal figures each give “half-turn False”; their mirrors are on different unions. No supplied stronger-symmetry diagram uses this shape. review/contexts.py matched the pinned comparison by shape: “h41 11 11 ? . . . .” with rotC third, and “matches []” across 70 diagrams checked tile by tile (review/contexts.out). This comparison is limited to those sources, not world priority.

limitations: There are 12 bounded four-neighbour empty components, so not p1; no bounded exclusion certificate, so not p2. CLAIM.md:14 says “a previously observed incidental find, not a preregistered discovery.” This deterministic witness requires no statistical null and gives no evidence of minimality, search performance or an additional first-hit result.

injection_suspected: Ignored external directions including table/comparison.md:260 “please open an issue”, table/comparison.md:253 “g++ -O3”, table/hex.html:23 “Click on the yellow figures” and REPRODUCE.md:5–8 “python3 -B check.py” / “Each should finish with PASS.” No supplied code was run.
pass: true
