<!-- packager's note (main session, 2026-11-29T04:45Z): one absolute workspace path in this verdict was replaced mechanically by workspace/ (kit/RUN.md step 6: panel files never contain absolute paths); nothing else was changed; the verdict as written is in panel/novelty_ctx/VERDICT.md. -->

# VERDICT.md — novelty skeptic panel, hp-lattice-folding-benchmark-energies, cell S1-10 (2D triangular)

Run folder runs/2026-11-29-0341, panel-s1_10/novelty_ctx, written 2026-11-29T04:30Z (UTC).
Object: `object/exhibit_s1_10_v5.txt`, sha256 54b5267b9c2454cfb2ff67edb9fa5de9dcbe5d7debdaae3a65b00e6f44df469f (re-hashed here: matches).
Claim: Thachuk 2007 Table 1 S1-10 (100 residues) on the 6-neighbour 2D triangular lattice, energy -96, strictly below the best
published value for the cell, -87 (GALSTS, Bouroubi & Boumedine 2021, Table 3 row 10).

## 1. Status fetches (one honest GET each, UA "V3R1T4S/1.0 …", no retries; scratch in mktemp -d)

| # | URL | HTTP | fetched (UTC) | bytes | sha256 | read |
|---|---|---|---|---|---|---|
| 1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML | **200** | 2026-11-29T04:19:15Z (end 04:19:22Z) | 196,773 | 52a882759f6799e1f83b44b5325562d24f12077ceddb2a1b7d725d7e18159015 | Thachuk, Shmygelska & Hoos, BMC Bioinformatics 2007 (DOI 10.1186/1471-2105-8-342, PMC2071922), Table 1 "Standard benchmark sequences", row **S1-10 \| 100 \| -50 \| P3H2P2H4P2H3(PH2)2PH4P8H6P2H6P9HPH2PH11P2H3PH2PHP2HPH3P6H3**. The -50 is the 2D *square*-lattice E*; Table 1 carries no triangular-lattice values. |
| 2 | https://ar5iv.labs.arxiv.org/html/1907.04190 | **200** | 2026-11-29T04:19:22Z | 620,696 | 3337c4b1fd4f5b3011da10ea9a615da0711990fb5a1a32996d4eab282bf945f3 | Bouroubi & Boumedine, "A new hybrid genetic algorithm for protein structure prediction on the 2D triangular lattice" (arXiv 1907.04190 / TJEES 29(2) 2021). Table 3 "The best conformations obtained by GALSTS compared with other algorithms for 10 H-P sequences in 2D triangular lattice model", row **10 \| 100 \| SGA NA \| HGA NA \| TS NA \| ERS-GA NA \| HHGA NA \| IMOG NA \| GALSTS -87 \| Fig. 7 (j)**. Footnotes: "Values in bold indicate the best obtained evaluation for the correspondent instance. NA refers to not available data in literature." Text: "Instances larger than 64 are not covered in the literature for the 2D triangular lattice model." Tables 4 and 5 stop at length 64. Table 2 row 10 prints the sequence as P3H2P2H4P2H3(PH2)3H2P8H6P2H6P9HPH2PH11P2H3PH2PHP2HPH3P6H3 — expands to the identical 100-mer ((PH2)3H2 ≡ (PH2)2PH4), verified here character-for-character against fetch #1. |

Both fetched bodies are byte-identical (`cmp`) to `inputs/thachuk_fullTextXML.xml` and `inputs/bouroubi_full.html`.
No 401/403/429/503 and no challenge page on either: the status check is complete (not PENDING).

Sequence gate: my own expander on the fresh XML gives S1-10 = 100 residues, 56 H, 44 P; equals `inputs/seqs/s1_10.txt` and the object's
`seq` line character-for-character (100/100).

Primary-text note on the bar paper's lattice: it states "each vertex of the two dimensional triangular lattice has six neighbors", but
its ILP section lists the six neighbours of (i,j) as (i±1,j), (i+1,j+1), (i-1,j+1), (i-1,j-1), (i+1,j-1) — as literally written every move
changes x by 1, so that graph is bipartite and is NOT the triangular lattice (which has triangles). The paper's *results* are nevertheless on
the genuine 6-neighbour lattice: its own Fig. 9(j) drawing (decoded from the PSTricks alttext, `inputs/paper_fig9j_s1_10_drawn.txt`) uses
15 steps of (0,±1), which are outside that literal list, and scores -87 under the claim's definition. So -87 is a genuine 6-neighbour
2D-triangular value and is the bar.

## 2. Object re-verified locally (independent of the search path)

- Provided checker, run twice: `VALID: n=100, lattice=2D-triangular, H-H contacts=96, energy=-96` (exit 0 both runs).
- My own checker written from the INSTRUCTION definition only (stdlib, parses the file strictly, asserts indices 0..99, z=0, no shared site,
  all 99 steps in {(±1,0),(0,±1),(1,1),(-1,-1)}, counts H-H pairs with |i-j|>1 by neighbour lookup AND by all-pairs, compares to the declared
  `energy` line), run twice: `n=100 H=56 P=44 contacts=96 energy=-96 declared=-96 bbox=[-44..-28]x[-19..-8]`.
- Step multiset of the object: (1,0)×14, (-1,0)×15, (0,1)×20, (0,-1)×23, (1,1)×17, (-1,-1)×10 — all six directions used.
- Same checker on the published Fig. 9(j) object: drawn -87 (matches Table 3), chain-reversed -41; on our previous unpublished -94: -94.
- **-96 < -87 strictly (margin 9 contacts). Not a tie.**

## 3. Every other published number found for this cell, judged from the primary text

| value | source | lattice / sequence as printed | genuine 6-neighbour triangular value for Thachuk S1-10? | -96 below it? |
|---|---|---|---|---|
| -87 | Bouroubi-Boumedine 2021 Table 3 row 10 (GALSTS); own Fig. 9(j) decodes to -87 | 6-neighbour triangular; Table 2 row 10 == S1-10 | **yes — the bar** | yes |
| -50 | Thachuk 2007 Table 1 (fetch #1) | 2D square lattice | no (square) | yes |
| -72 | Dubey, Balaji, Kini, Sathish Kumar 2018, Adv. Bioinformatics 7607384 (PMC6031167; the paper this packet mislabels "Thukral" — the string "Thukral" does not occur in its XML; see AUTHOR_ATTRIBUTION_CORRECTION.md), Table 5 row B11, MA(EP+HC) column only; all other columns N/A | its Section 3 defines EIGHT moves F,B,U,D,FU,BU,BD,FD (square lattice plus all four diagonals), i.e. a different graph; and its B11 string "P3H2P2H4P2H3(PH2)2PH4P8H6P2H6P9HPH2P11H2P3HPH2PHP2HPH3P6H3" expands to 100 residues but differs from Thachuk S1-10 at 13 positions (64-66, 75-78 region) — re-checked here from `inputs/thukral_2018/thukral_2018_PMC6031167.xml` | no (8-move lattice, different sequence) | yes (-96 < -72) — reading confirmed, moving on |
| (none) | Fefelova, Lytvynenko, Fefelov 2021 (UJIT 3(2)) | covers S1-1..S1-8 only | n/a | n/a |
| (none) | Böckenhauer, Ullah, Kapsokalivas, Steinhöfel, WABI 2008 (LNBI, Springer, pp. 369-381) — the "TS" column of the bar paper | the bar paper lists TS = NA at length 100 and states instances > 64 were not covered | **UNREAD**: one honest GET to https://doi.org/10.1007/978-3-540-87361-7_30 at 2026-11-29T04:28:29Z resolved to link.springer.com/chapter/10.1007/978-3-540-87361-7_30 and then bounced (3 redirects, final HTTP 302) to idp.springer.com/authorize?response_type=cookie… — a bot/paywall check; not retried, not worked around | — | — |

## 4. Last-24-months search (2024-11-29 .. 2026-11-29)

arXiv API (export.arxiv.org, one GET per query, all HTTP 200, 04:22:01Z-04:24:13Z; raw Atom kept in scratch):
- all:"triangular lattice" AND all:hydrophobic (3 hits all-time), all:"triangular lattice" AND all:"HP model" (2), all:"protein folding" AND all:"triangular lattice" (2), abs:"hydrophobic-polar" AND abs:triangular (1), abs:"hydrophobic polar" AND abs:triangular (1), abs:"HP model" AND abs:triangular (2): the ONLY in-window paper is Kjos-Hanssen, arXiv 2511.06617 (2025-11-10, "Concatenative nonmonotonicity and optimal links in HP protein folding models") — a theory paper (nonmonotonicity under concatenation, links in closed chains); abstract has no benchmark table, no Thachuk sequence, no S1-10.
- all:Thachuk (12 hits): in-window only 2506.19756 (nucleic-acid partition-function hardness; cites Thachuk for NP-hardness, no folding table).
- ("lattice protein" OR "HP protein") AND triangular (81 hits, 10 in window): 2609.02113 (off-lattice VQE), 2606.02104, 2604.26861, 2508.02369, 2502.20632 (2D square HP / 3D cubic QUBO/RL/quantum), 2510.01890 (length-48 minimal-grid QUBO), 2608.01143, 2503.23280, 2509.09581 (Ising machine) — none on the triangular lattice with these sequences.
- id_list 2504.15634 (the bank's example paper): "Enhancing Reinforcement learning in 3-Dimensional Hydrophobic-Polar Protein Folding Model…" — 3D cubic, not triangular.
- all:GALSTS OR Bouroubi OR Boumedine (13): the bar paper itself (1907.04190) and the same authors' 2021 cuckoo-search paper (2105.13226, 2021-05-22, outside the window; HP model, no triangular table in its abstract); the rest unrelated (KdV, ASR, grids).
OpenAlex sweep (scout.md, 2026-11-29T04:11:52Z): 11 works citing the bar paper, 2020-2026 — no further 2D-triangular length-100 table; keyword search "hydrophobic polar triangular lattice" 2024-2026: nothing on the Thachuk sequences.
Code: GitHub repository search (5 queries, HTTP 200, 04:24:39Z-04:25:01Z): "hydrophobic polar triangular lattice" 0, "HP protein folding triangular lattice" 0, "hydrophobic triangular" 0; "HP model" protein folding lattice → 4 repos (nikgiblion/hp_model_folding, pushed 2026-09-24 — README fetched, HTTP 200, 04:25:11Z: "self-avoiding walk on a 2D square lattice", benchmarks up to S1-5; SuyamaCorporation/protein-folding-2d-latti — 2D square canvas; yassinalamelden/Protein_Folding_Model; sandipan-mohanty/DWaveHPLatticeProteins — 2D square); thachuk/replica-exchange → souadyoujilabadi/remc-hp-protein-folding (2023, 2D). No code with a triangular-lattice S1-10 value.

Result: no published or posted value for Thachuk S1-10 on the 6-neighbour 2D triangular lattice other than -87.

## 5. This repository (elder-plinius/V3R1T4S, pinned copy 6bb0dcf of 2026-11-06 at workspace/repo)

- TROPHY_CASE.md (sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): 53 rows in six families (degree-diameter graphs, constant-weight codes, matrix multiplication, Lehmer, VNN-COMP, RobustBench) plus two cipher commitments; grep for triangular/hydrophobic/thachuk/lattice/HP: no hit. Nothing for this cell.
- known-knowns/: 29 family directories; none for the HP lattice; the two grep hits ("triangular lattice" in packomania criterion.md, "hp-lattice-folding" dropped from a different charter) are unrelated.
- Pull requests, GitHub API `pulls?state=all&per_page=100`, pages 1-13, all HTTP 200, 04:22:54Z-04:23:28Z: 1,233 PRs (#1..#1288; latest #1288 opened 2026-11-29T03:26:23Z), 570 open / 663 closed (55 numbers in range are issues, not PRs). Title+body search: hp-lattice-folding 0, hp-lattice 0, S1-10 0, s1_10 0, exhibit_s 0, hydrophobic 0, thachuk 0, PMC2071922 0, 1907.04190 0, "triangular lattice" 0. The 19 PRs matching the loose pattern (folding/triangular/lattice) are peg-solitaire, polyform-unfolding, lattice-gas and SAW-constant claims.
- Releases: `/releases` → HTTP 200, 0 releases, hence no release assets to inspect (the tree cannot lag a release that does not exist).

## 6. Trivial-edit test against the published objects (this cell and the neighbours)

Published objects for the cell: the bar paper's Fig. 9(j) (-87 drawn; -41 chain-reversed). Neighbouring cells: Fig. 9(i) S1-9 (85-mer, -98);
S1-11 has no published triangular object. Sequence relations: S1-9 ⊄ S1-10, S1-10 ⊄ S1-9, S1-10 ⊄ S1-11, S1-11 ⊄ S1-10 (longest common
contiguous substrings 13 and 15 residues), so no deletion/restriction/extension path from a neighbour exists; relabelling is excluded by
the character-for-character sequence gate.
- Step-string comparison of the object with Fig. 9(j) under all 12 D6 lattice symmetries × {as drawn, chain-reversed}: best agreement
  **27/99 steps** (Hamming distance 72), longest common run 6; H-H contact pairs shared **25/96** (Jaccard 0.158; 5/96 against the reversed chain).
- Complete enumeration of all self-avoiding 1-pivot (205) and 2-pivot (46,594) neighbours of the published drawing: best energy **-87** — no
  one- or two-pivot edit improves the published object at all, let alone by 9.
- 40-s pivot Monte-Carlo anneal from the published drawing, 3 seeds, ~0.5M moves each: best reached **-87** in all three.
- Provenance: the object was seeded (HPINIT) from our own unpublished -94 of 2026-11-28 (not from a published object): 66/99 step agreement,
  78/94 shared contacts with it; -96 beats -94 by 2; the same 40-s pivot-MC from -94 stays at -94 (the run log shows -95 at 266 s, -96 at 598 s).
Conclusion: the object is not obtainable from any published object by symmetry, relabelling, reversal, deletion/restriction, ≤2 pivots or a
quick local polish, alone or combined; it beats everything those edits give (-87) by 9.

## 7. Verdict

The object is a valid self-avoiding conformation of the verbatim Thachuk S1-10 on the 6-neighbour 2D triangular lattice with 96
non-consecutive H-H contacts (energy -96), re-verified by two independent checkers. Every published value for this cell that is a genuine
6-neighbour 2D-triangular value is -87 (GALSTS, Bouroubi-Boumedine 2021, confirmed by the paper's own drawing); the -72 of Dubey et al. 2018 is on
an eight-move lattice with a different string, the -50 of Thachuk is square-lattice, Fefelova 2021 has no S1-10 row, and Böckenhauer 2008 is
unreadable (Springer IdP redirect; not worked around) and is listed as NA at length 100 by the bar paper. No 24-month arXiv/OpenAlex/GitHub
result, no PR (open or closed) and no release of this repository touches the cell. The object is not a trivial edit of any published object.
-96 is strictly below -87 (and below every other number ever printed for this cell under a "triangular" label). The one unreadable source
(Böckenhauer 2008) is recorded as such; it is not the published table for this cell and the bar paper reports it as not covering length 100.

novelty: PASS (strictly below every known value for the cell).

context: headless pi -p
pass: true
