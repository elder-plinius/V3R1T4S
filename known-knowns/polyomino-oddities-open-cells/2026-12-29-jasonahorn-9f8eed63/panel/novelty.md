context: isolated fresh CLI session (novelty)

Original disposition: false. The memory guard prevented the deletion comparison. This continuation completed it offline, matching the original witness and source hashes.

Original live checks, 2026-12-29 UTC (HTTP 200 each, one GET each, no cookies, browser identity or retries):

04:29:51 https://sicherman.net/7ominodd/index.html — “Birotary” → “Unsolved”.
04:29:52 https://sicherman.net/7ominodd/7ounsz.png — 35 shapes; first row, ninth: #./##/#./##/.# (h77), no count.
04:29:52 https://sicherman.net/7ominodd/7oddz.png — 70 solved; h77 absent.
04:29:52 https://sicherman.net/7ominodd/7oimpz.png — 3 impossible; h77 absent.
04:29:52 https://sicherman.net/7ominodd/7oddz-h.png — 2 holeless variants; h77 absent.
04:29:53 https://sicherman.net/6ominodd/index.html — links to “Heptomino Oddities”.
04:30:41 https://sicherman.net/7ominodd/7odda.png — h77 lateral 7.
04:30:43 https://sicherman.net/7ominodd/7oddq.png — h77 diagonal 21.

2024-12-29 through 2026-12-29: searches for polyomino/heptomino oddities and symmetric odd-copy figures covered 150 bibliographic results (118 distinct DOIs), repositories and three commit queries. No competing solution surfaced. Two supplementary index queries were rate-limited. V3R1T4S f74d96a76456: no relevant TROPHY_CASE.md entry, known-knowns/ path (14,212), or pull request (616 open, 953 closed; titles, bodies and branches). Comment searches for “heptomino” and “oddities” returned zero. Neither V3R1T4S nor Odd Figures had release assets.

Odd Figures b78ae431eecf, README row 77: half-turn “?”, no stronger symmetry listed. Of 70 diagrams, only figures-heptominoes.txt:358 uses h77: diagonal 19. Neighbour h78’s 11-tile half-turn uses a noncongruent tile.

Offline, I traced bordered pieces, checked congruence under eight grid isometries and tested every odd whole-piece subset, including disconnected ones, against its translated half-turn. For 7, 19 and 21 tiles respectively: 64, 262,144 and 1,048,576 subsets; zero hits in 1,310,784. Independently, odd area forces an occupied pivot. At all 329 possible pivots, repeatedly including tiles covering rotated cells ran outside the diagram.

Removing disjoint half-turn pairs preserves symmetry. More generally, for restrictions A and B of one diagram and half-turn R, if A and R(B) form a disjoint invariant union, then 1_A − 1_B is invariant. Odd total makes either A minus B or B minus A an odd invariant subset, already excluded. No intact diagram fit in 11,256 alignments. Pivot closure forced all 67 witness tiles; zero rotated tile pairs.

Both checkers confirmed 469 connected cells, 11 × 79, exact half-turn symmetry. This fills the open main-table cell, not a minimum or holeless record. The comparison covers deletion and symmetric extension, not arbitrary reassembly, retiling or unpublished work.

pass: true
