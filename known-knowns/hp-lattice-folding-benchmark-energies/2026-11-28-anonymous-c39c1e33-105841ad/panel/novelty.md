# VERDICT — novelty check (panel skeptic)

target: hp-lattice-folding-benchmark-energies (partial win `fcc-or-tri-new-best`)
claim: `object/exhibit_s1_9_v4.txt` (sha256 105841adc7e1de72d0cba9da0aae2de8079bf4684fec3ee639ca30a92a768d17, re-hashed here: match) is a self-avoiding conformation of Thachuk 2007 Table 1 sequence S1-9 on the 6-neighbour 2D triangular lattice with energy -101, strictly below the best published value for that cell (-98).
run folder: runs/2026-11-28-0341, skeptic session 2026-11-28 (UTC), headless `pi -p`.
skeptic artefacts: `panel_skeptic_check.py` (independent checker written from the definition), `panel_polish_probe.py` (local-polish probe), `fetch/` (every live fetch with `fetch/fetch_log.txt`).

## 0. Decision in one paragraph

**Novelty: PASS.** The exhibit is valid under the stated definition (two independent checkers agree: 101 non-consecutive H-H contacts, -101), its sequence is character-for-character the S1-9 row of the live-fetched Thachuk Table 1, and -101 is strictly below every published 6-neighbour 2D-triangular value for this cell — of which there is exactly one, -98 (GALSTS, Bouroubi & Boumedine 2021, Table 3 row 9; every other column NA). The only published number below -101 anywhere near this cell, Thukral et al. 2018 Table 5 "MA(EP+HC) = -115", is **not** a 6-neighbour 2D-triangular value: that paper's own lattice definition (read from the primary XML) has eight moves, its B9 row prints an 84-residue string that is not S1-9, and -115 exceeds the provable maximum (101 contacts) for 59 H on the 6-neighbour lattice. No 2D-triangular S1-9 result from the last 24 months exists in arXiv/OpenAlex-indexed literature or in GitHub/Zenodo code and release assets; the V3R1T4S repo (TROPHY_CASE.md, known-knowns/, all 1269 PR refs open+closed) has nothing for this target. The exhibit is not a trivial edit of the published Fig. 9(i) object (contact-map overlap 23/101, no symmetry relation, a 2 x 60 s local polish of the published object never leaves -98). Skeptic observation that strengthens the claim: -101 equals the Harary-Harborth-type upper bound for this sequence on this lattice, so it is the exact optimum (nothing can beat it; later work can only tie).

## 1. Primary tables, fetched ONCE, honestly (plain curl, default UA, no retries)

| # | URL | HTTP | fetched (UTC) | bytes | sha256 |
|---|---|---|---|---|---|
| 1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML | **200** (0 redirects) | 2026-11-28T10:38:46Z – 10:39:18Z (32.5 s) | 196,773 | 52a882759f6799e1f83b44b5325562d24f12077ceddb2a1b7d725d7e18159015 |
| 2 | https://ar5iv.labs.arxiv.org/html/1907.04190 | **200** (0 redirects) | 2026-11-28T10:39:18Z | 620,696 | 3337c4b1fd4f5b3011da10ea9a615da0711990fb5a1a32996d4eab282bf945f3 |

Both are byte-identical (`cmp`) to the claimant's cached copies `inputs/thachuk_fullTextXML.xml` and `inputs/bouroubi_full.html`.

**Values read from fetch #1** (Thachuk, Shmygelska, Hoos, "A replica exchange Monte Carlo algorithm for protein folding in the HP model", BMC Bioinformatics 2007, doi 10.1186/1471-2105-8-342; parsed with my own regex, `<sub>` flattening only). Table 1 (`<table-wrap id="T1">`, caption "Standard benchmark sequences"):
`S1-9 | 85 | -53 | H4P4H12P6(H12P3)3HP2(H2P2)2HPH`.
(The XML contains 0 occurrences of "triangular": Thachuk's -53 is the 2D square-lattice value; the sequence is what this cell borrows.)

**Values read from fetch #2** (Bouroubi & Boumedine, "A new hybrid genetic algorithm for protein structure prediction on the 2D triangular lattice", arXiv 1907.04190 / TJEES 29(2) 2021):
- Lattice/energy text (verbatim): "each vertex of the two dimensional triangular lattice has six neighbors"; "The symbols 1,2,3,4,5,6 are used to encode the following movement directions on the two dimensional triangular lattice: Right-Up, Up, Left-Up, Left-Down, Down and Right-Down"; "This type of bonds occurs if two non-consecutive hydrophobic monomers occupy adjacent grid points in the lattice."  -> same lattice and same energy convention as this claim's definition.
- Table 2 ("The used benchmark instances in the H-P model") row 9: `9 | 85 | H4P4H12P6(H12P3)3HP2(H2P2)2HPH` — identical run-length string to Thachuk S1-9.
- Table 3 ("The best conformations obtained by GALSTS compared with other algorithms for 10 H-P sequences in 2D triangular lattice model") row 9: `9 | 85 | NA | NA | NA | NA | NA | NA | -98 | Fig.7(i)` (columns Seq., Length, SGA, HGA, TS, ERS-GA, HHGA, IMOG, GALSTS, Conformation). Footnotes: "Values in bold indicate the best obtained evaluation for the correspondent instance. NA refers to not available data in literature."
- Text: "Instances larger than 64 are not covered in the literature for the 2D triangular lattice model." Tables 4 and 5 stop at length 64.

**Bar for the cell: -98.** -101 < -98 strictly (margin 3). Not a tie.

## 2. The object, verified independently

`python3 inputs/check_hp_tri.py object/exhibit_s1_9_v4.txt inputs/seqs/s1_9.txt` (run twice): `VALID: n=85, lattice=2D-triangular, H-H contacts=101, energy=-101`.
My own checker (`panel_skeptic_check.py`, written from the definition: neighbours (x+1,y), (x−1,y), (x,y+1), (x,y−1), (x+1,y+1), (x−1,y−1); energy = −(#H-H pairs with |i−j|>1 on neighbouring sites)):
- (a) `seq` line == my own run-length expansion of the **live-fetched** Thachuk S1-9 row, character for character (85 residues, H=59, P=26): `HHHHPPPPHHHHHHHHHHHHPPPPPPHHHHHHHHHHHHPPPHHHHHHHHHHHHPPPHHHHHHHHHHHHPPPHPPHHPPHHPPHPH`; also == `inputs/seqs/s1_9.txt`.
- (b) indices exactly 0..84, all z=0, all 84 steps are 6-neighbour unit steps (histogram {(1,0):22, (0,1):17, (−1,−1):15, (−1,0):12, (0,−1):9, (1,1):9}); bbox x∈[−5,7], y∈[−20,−10].
- (c) 85 distinct sites for 85 residues.
- (d) 101 non-consecutive H-H contacts -> **-101** (file says `energy -101`).
- 49 consecutive H-H chain bonds (not contacts), as the sequence forces (3+11+11+11+11+1+1).

## 3. Every published number found for this cell, and how I judge each

| value | source | lattice as defined by the source | genuine 6-neighbour 2D-triangular value for S1-9? |
|---|---|---|---|
| -98 | Bouroubi & Boumedine 2021, Table 3 row 9, GALSTS (live-fetched above) | "six neighbors", 6 move directions | **yes — the bar** |
| -98 | same paper, Fig. 9(i) conformation decoded from the PSTricks source (`inputs/paper_fig9i_s1_9_reversed.txt`) | same | yes (I re-scored the decoded object with my checker: valid, -98 with the chain reversed; -48 as drawn) |
| (none) | Fefelova, Lytvynenko & Fefelov 2021 (UJIT 3(2)) | 6-neighbour triangular | covers sequences 1–8 only (not in the 24-month window either) |
| (none / NA) | Bockenhauer, Ullah, Kapsokalivas, Steinhöfel, WABI 2008, LNBI 5251, doi 10.1007/978-3-540-87361-7_31 (TS) | 2D triangular grid (abstract) | **unreadable**: link.springer.com returns a subscription paywall ("This is a preview of subscription content, log in via an institution to check access", "Buy Chapter EUR 29.95", "Unable to display preview"). I did not work around it. Only the abstract was readable (verbatim: "we consider an HP-like model which uses a more appropriate grid structure, namely the 2D triangular grid and the face-centered cubic lattice in 3D"). Two independent later tables tabulate its TS column as N/A at length 85 (Bouroubi-Boumedine Table 3 "NA refers to not available data in literature"; Thukral 2018 Table 5 "TS [49] = N/A" for B9). |
| -115 | Thukral, Dhaka, Chhillar, Rana, Jalal, Adv. Bioinformatics 2018, Article ID 7607384, Table 5 row B9, column MA(EP+HC) | **eight** moves (see Section 4) | **no** |

## 4. Special duty: is Thukral et al. 2018 Table 5 a published 6-neighbour 2D-triangular table for this cell? — No.

Primary text read myself: `inputs/thukral_2018/thukral_2018_PMC6031167.xml`, and I re-fetched it once live to confirm integrity: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6031167/fullTextXML, HTTP 200, 2026-11-28T10:54:37Z–10:55:00Z, 140,807 bytes, sha256 9ef2114be3a5de5b1196e6c2ca707c73083bc99a7568ad53449ec2d7b63378a9 — byte-identical to the cached copy.

Reasons, in order of weight:

1. **The paper's own lattice definition has eight neighbours, not six.** Section 3, verbatim from the live XML: "A conformation C of n residues can be expressed in the form of movement direction such as C ∈ {F, B, U, D} (n-1) and C ∈ {F, B, U, D, FU, BU, BD, FD} (n-1) for two-dimension square and triangular lattice, respectively. F, B, U, D, FU, BU, BD, and FD are the movement direction to be followed on the Cartesian coordinate corresponding to forward, backward, up, down, forward-up, backward-up, backward-down, and forward-down direction. In the Cartesian coordinate these directional movements represent the single step move of (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (-1, -1), and (1, -1) respectively". And in the same section: "Similar is the case with the triangular lattice, where forward-up (FU), backward-up (BU), forward-down (FD), and backward-down (BD) were selected by random numbers 6, 7, 8, and 9, respectively." That graph is Z² plus all four diagonals (the king's graph, degree 8), not the 6-neighbour triangular lattice of this claim (which has only the (1,1)/(−1,−1) diagonal). The caption's words "on the 2D triangular lattice model" do not override the paper's own definition; judged from the primary text, the MA(EP+HC) column is computed on a different, denser lattice. (Energy definition itself matches: "two H amino acids contribute to one unit of free energy value if H residues are adjacent (at the least distance) on lattice but nonconsecutive in a protein sequence. The free energy value is negative of H-H contacts.") Note the table is internally mixed: its literature columns for B1–B8 are the 6-neighbour values (HGA column -15,-13,-10,-19,-32,-23,-46,-46 and TS column -15,-17,-12,-24,-40,N/A,-70,-50 are identical to Bouroubi-Boumedine's Table 3), while the MA(EP+HC) column is on the 8-move lattice. Consistently, B8's CMA value -75 also exceeds the 6-neighbour maximum for S1-8 (a(42)=103 induced edges − 29 consecutive bonds = 74), so the table's later columns are not 6-neighbour values throughout.
2. **The B9 sequence as printed is not S1-9.** Row B9 verbatim: `B9 | 85 | H4P4H12P6H12P3H12P3H12P3H(P2H2)2(PH)2 | N/A | N/A | N/A | N/A | N/A | N/A | -115`. Expanded with my expander (same logic as `inputs/expand_seqs.py`): 84 residues, H=59, P=25 — one P short of Thachuk S1-9 at index 81 (Thachuk tail `HP2(H2P2)2HPH` = H PP HH PP HH PP H P H; Thukral tail `H(P2H2)2(PH)2` = H PP HH PP HH PH). Printed length "85" but expands to 84.
3. **-115 is impossible on the 6-neighbour lattice for this sequence (independent of 1 and 2).** The maximum number of adjacencies among n cells of the 2D triangular lattice (Harary & Harborth 1976, "Extremal animals"; hexagonal clusters are extremal) is a(n) = 3n − ⌈√(12n−3)⌉, which reproduces the hexagon values 12, 42, 90, 156 at n = 7, 19, 37, 61 that I computed directly, and every value my exhaustive/randomized checks produced for n = 8,10,12,14,16,18,38,40,50,59. For n_H = 59: a(59) = 177 − 27 = **150** (I verified: hexagon of 61 cells minus any two cells ≤ 150; 40 randomized growth+swap searches of 59-cell sets never exceeded 149). Every conformation of S1-9 has 49 H-H chain bonds that are forced adjacencies but not contacts, so contacts = (induced H-H edges) − 49 ≤ 150 − 49 = **101**. Hence no 6-neighbour 2D-triangular conformation of S1-9 — or of Thukral's 84-residue B9, same H structure — can score below -101. -115 would need 164 induced edges among 59 cells. On the 8-move lattice, by contrast, the exhibit itself scores -142 and the published -98 object -143 (my checker, king's-graph adjacency), so -115 there is an ordinary result of a weaker method.

Conclusion for the duty: Thukral 2018 Table 5 is not a published table of 6-neighbour 2D-triangular-lattice values for this cell, and its -115 does not fail this claim.

## 5. Last 24 months of literature and code (2024-11-28 .. 2026-11-28)

arXiv API (export.arxiv.org, HTTPS, HTTP 200 each; `fetch/arxiv_q*.xml`):
- q1 `all:"triangular lattice" AND (hydrophobic OR "HP model" OR "protein folding")`, submittedDate window: 1 hit — 2511.06617 "Concatenative nonmonotonicity and optimal links in HP protein folding models" (theory; its full text, fetched, contains no "Thachuk", no "S1-9", no benchmark table).
- q2 `("lattice protein" OR "HP model" OR hydrophobic-polar OR "hydrophobic polar") AND (triangular OR FCC OR benchmark)`: 6 hits — 2502.20632 (2D square-lattice Istrail set ≤ 60 beads; full text fetched: no triangular), 2511.06617, 2510.01890 (48-mer confined on a minimal grid), 2504.15634 (3D RL; the paper the target names), 2509.09581 (photonic Ising machine), 2609.02113 (off-lattice).
- q3 `all:Thachuk`: 1 hit — 2506.19756 (nucleic-acid partition-function hardness; cites Thachuk, no folding values).
- q4 `"protein folding" AND lattice` (14 hits) and q5 `("HP model" OR hydrophobic) AND lattice` (11 hits): union of 21 unique papers scanned by title/abstract; the only possibly relevant ones were read (2611.19158: inverse sequence design on the standard 20/25/50/64-mer lattice set, full text fetched: no 85-mer, no triangular; 2412.20329, 2504.15634: 3D; 2510.15316: FCC with Miyazawa-Jernigan; 2508.02369, 2606.02104, 2604.26861, 2506.07866, 2508.10660: N ≤ 48 or design). None reports a 2D-triangular-lattice energy for an 85-mer or for Thachuk S1-9.
OpenAlex (api.openalex.org; `fetch/openalex_*.json`): `"triangular lattice" "HP model" protein`, window → 2 hits (2511.06617 again; "ACGA … 3D Protein Folding", Biomimetics 2025 — 3D); `"triangular lattice" protein folding hydrophobic` → 19 hits, none a 2D-triangular benchmark; `"HP model" lattice protein benchmark energy` → 42 hits, none for 2D-triangular S1-9 (one Zenodo deposit, see below). Two further OpenAlex calls returned 400 (my filter syntax) and 429; Semantic Scholar returned 429 — **not retried**.
Code: GitHub repository search (web JSON endpoint, `Accept: application/json`, sorted by updated desc): "triangular lattice protein folding" 0; "hydrophobic-hydrophilic triangular" 0; "hp-lattice-folding-benchmark-energies" 0; "HP protein triangular" 1 (6849-2020/hp_protein_folding — Hearn's exact hp_folder with a triangular-grid mode; README read: brute force on short chains, no benchmark table, no tags/releases); "HP model protein folding lattice" 18, "hydrophobic polar lattice protein" 8, "hp lattice protein" 34 (4 pages) — descriptions scanned; READMEs of the five plausible ones read: Brsanch/hp-folding (certified optimality on the **square** lattice Z², S9 = 53; releases: tag v1.0.0 only, no binary assets), souadyoujilabadi/remc-hp-protein-folding (REMC on Thachuk sequences, square lattice; no tags), gbelis/LatticeFold (2D square), JK-Quantum/hp-fold (2D square), none triangular. Zenodo record 18090119 ("HP Lattice Model Protein Folding Energy Minimizer", 2025-12-29): "Classic hydrophobic-polar (HP) model on 2D square lattice".
Nothing found for this cell on this lattice in the window.

## 6. This repo (elder-plinius/V3R1T4S)

- Live `origin/main` fetched by git at 2026-11-28T10:44:20Z: 0275a5cad67695986f880918b9dd80022d4402c2 (2026-11-27T16:16:49-08:00, "SHA256SUMS: regenerate after the 2026-11-27 hand merges").
- `TROPHY_CASE.md` at origin/main (31,306 bytes): grep for hp-lattice|HP lattice|triangular|thachuk|S1-9|fcc-or-tri → **no match**.
- `known-knowns/` at origin/main: 56 entries; none about HP lattice folding (the only "lattice"/"fold" hits are the unrelated square-grid lattice-gas and nucleotide fold-audit families).
- Pull requests, open and closed: `git ls-remote … 'refs/pull/*'` lists PR refs #1..#1269. The GitHub REST API (`/repos/elder-plinius/V3R1T4S/pulls?state=all`) returned **403 "API rate limit exceeded"** at 10:44:02Z — not retried; I completed the search through GitHub's own web search over all PRs (`/pulls?q=is%3Apr+<term>`, HTTP 200 each): `hp-lattice` 0, `thachuk` 0, `fcc-or-tri` 0, `HP lattice` 0; `triangular` 13 hits (peg solitaire, heptiamonds, lattice-gas counts, percolation, packomania, SAW constants — none HP); `folding` 7 hits (#360 is the off-lattice AB target, others unrelated); `S1-9` 9 hits (tokenised matches, none HP). **No prior or open claim PR for hp-lattice-folding-benchmark-energies.**
- Bank `targets.json` partial-win text matches the claim's quotation verbatim.

## 7. Comparison with the published objects for this cell and the neighbouring cells

- Published object for the cell: GALSTS Fig. 9(i) conformation (-98, chain reversed). Exhibit vs it: shared contacts 23 of 101/98 (Jaccard 0.13); occupied-site shapes not related by any of the 12 lattice point symmetries plus translation; H-site sets likewise; bbox differs (exhibit 13×11, published 13×12). The exhibit's 59 H induce 150 edges (= the extremal bound), the published object's 147. Not a relabelling, not a symmetry copy, not a deletion/restriction.
- "Local numerical polish" test (`panel_polish_probe.py`: greedy single-residue relocations to free neighbour sites — corner flips, end moves, pull-type — plus random pivots as kicks, return-to-best): from the published -98 object, 2 x 60 s (~23,000 rounds each) → best -98, no improvement; from the exhibit, 60 s → stays -101. Indicator only, but it points the same way as the claimant's own engine log (REPRODUCE.md: -99 → -100 at 619 s → -101 at 1932 s; a second run seeded from -101 never went lower).
- Seeding: the exhibit was seeded from the team's own unpublished -99 conformation (runs/2026-11-27-0354), not from any published object; the claim does not rest on a published object and beats what local edits of the published one give (-98).
- Neighbouring cells S1-8 (64) and S1-10 (100): different lengths, so no relabelling path; their published bars (-67, -87) are untouched by this claim, which is for S1-9 only.

## 8. Skeptic observations (not grounds for failure)

- **-101 is the exact optimum of S1-9 on the 6-neighbour triangular lattice**, by the Harary-Harborth bound (Section 4.3): 150 induced H-H edges is the maximum for 59 cells and the exhibit attains it. The claim only asserts a new best; it is in fact a terminal value for this cell on this lattice. Any future "lower" value would have to be on a different lattice or wrong. (If the team wants, this is a cheap upgrade of the claim to a certified optimum, in the style Brsanch/hp-folding uses on the square lattice.)
- Thachuk's Table 1 row -53 is the square-lattice value; the claim correctly does not use it as the bar.
- The ar5iv text labels the figure "Figure 7/8" in places and the table says "Fig.7(i)", the claim says "Fig. 9(i)"; purely a labelling difference, same object.
- `inputs/expand_seqs.py` refers to `data/…` paths that do not exist in this folder (its saved output is `inputs/seqs_expand_check.txt`); irrelevant to the verdict since I re-derived every expansion independently.

## 9. Honest disclosure of non-200 responses during the secondary searches

GitHub REST API 403 (rate limit) at 10:44:02Z — not retried; replaced by the web search endpoint and `git ls-remote`/`git fetch`. Semantic Scholar 429 and OpenAlex 400/429 — not retried. arXiv API over plain HTTP 301 (redirect to HTTPS; followed with `-L`, same resource, 200). Springer page for Bockenhauer 2008: 200 but paywalled — read only the abstract, no circumvention. The two primary tables (Section 1) were HTTP 200 on the single fetch each, so no status check is pending.

context: headless pi -p
pass: true
