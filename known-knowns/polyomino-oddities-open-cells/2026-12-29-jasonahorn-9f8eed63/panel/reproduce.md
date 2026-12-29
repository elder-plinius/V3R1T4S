context: isolated fresh CLI session (reproduce)

“A polyomino oddity is a symmetrical figure formed by an odd number of copies of a polyomino.” — George Sicherman, Heptomino Oddities, sources/hep.html:9–10.

I wrote and ran panel/independent.py before reading either supplied checker. The SHA-256 of object/tiling.json matched REPRODUCE.md. All six saved source lengths and hashes matched TABLE.md.

The link in sources/hex.html:32 leads to Heptomino Oddities. Lines 45–52 of sources/hep.html place 7ounsz.png under Birotary / Unsolved. In panel/inspect_table.py I decoded all four Birotary images, reconstructed every colored region pixel-for-pixel from seven cells and compared shapes modulo translations, rotations and reflections. The mask #./##/#./##/.# occurs once among 35 Unsolved shapes: first row, ninth of 20, centers at x=317,325 and y=5,13,21,29,37. It occurs in none of 3 Impossible shapes, 1,274 solved pieces (70 shapes) or 28 holeless-variant pieces (2 shapes). The main lists contain 108 distinct shapes.

The JSON has unique keys and integer cell pairs without repeats within any list. The declared and actual counts agree: 67, odd. Each tile and the mask has seven edge-connected cells. Subtracting each centroid and scaling by seven removes translation exactly. Counts for successive clockwise quarter-turns starting at zero were 14,8,9,8; after first negating x, 6,7,8,7. Tile multiplicities equal one on all 469 listed figure cells and zero elsewhere. A four-neighbor flood reached all 469.

The 11-by-79 figure has both coordinate sums zero. Every symmetry fixes its centroid (0,0) and preserves the horizontal and vertical boundary directions as a pair, leaving only eight signed axis permutations. In the same order as above, transformed cells outside the figure numbered 0,424,0,424 and 180,408,180,408. Thus only identity and half-turn preserve it: 234 opposite pairs and the occupied origin.

The independent geometry check, check.py and raster.py each gave identical results on two runs. Both supplied checks exited successfully with PASS. This verifies existence against the saved table, not live status, minimality or holelessness.

pass: true
