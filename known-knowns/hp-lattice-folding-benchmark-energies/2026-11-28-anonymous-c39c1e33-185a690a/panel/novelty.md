# NOVELTY verdict — hp-lattice-folding-benchmark-energies, partial win `fcc-or-tri-new-best`, cell S1-6 on the 2D triangular lattice

Claim under review (CLAIM.md): `object/exhibit_s1_6_v4.txt` (sha256 185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c) is a valid
self-avoiding conformation of Thachuk 2007 Table 1 sequence S1-6 on the 6-neighbour 2D triangular lattice with 42 non-consecutive
H-H contacts (energy -42), strictly below the best published value for that cell, -41.

Verdict: **novelty: PASS** — -42 is strictly below every published value I could find for this sequence on the genuine
6-neighbour 2D triangular lattice (-41) and on every other lattice any paper has labelled "triangular" for it (-41, -41, -38,
-32, -32, -23). No tie, nothing lower anywhere. One unread source (Bockenhauer et al. 2008, paywalled) is recorded below.

## 1. Object (re-verified before any reading of the claimant's code)

sha256 of `object/exhibit_s1_6_v4.txt` = 185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c (matches the claim).

Own checker, written from the definition in INSTRUCTION.md (neighbours (x±1,y),(x,y±1),(x+1,y+1),(x-1,y-1); energy =
-(H-H pairs with |i-j|>1 on neighbouring sites)). Result on the exhibit: `n=50 H=24 contacts=42 energy=-42 claimed=-42`; on
`object/second_run_v4_s1_6_b.best.txt` (corroboration only): `n=50 H=24 contacts=42 energy=-42`. The shipped
`inputs/check_hp_tri.py` prints `VALID: n=50, lattice=2D-triangular, H-H contacts=42, energy=-42` for both. Extra facts: the exhibit
has 12 H(i)-H(i+2) lattice-neighbour pairs, which the definition excludes (all published tables for this cell use the same
non-consecutive convention, see §2), and 8 consecutive H-H chain bonds (never counted).

Sequence: expanded from the live-fetched Thachuk XML (Table 1 row `S1-6 | 50 | -21 | H2(PH)3PH4PH(P3H)2P4H(P3H)2PH4(PH)4H`, my own
run-length expansion, length asserted = 50): `HHPHPHPHPHHHHPHPPPHPPPHPPPPHPPPHPPPHPHHHHPHPHPHPHH` = the exhibit's `seq` line,
character for character (= `inputs/seqs/s1_6.txt`). The same expansion equals the Fefelova 2021 Table 2 row-6 notation
`h2(ph)3ph4p(hp3)2hp4(hp3)2hph4(ph)3ph2` and the Thukral 2018 / Bouroubi-Boumedine row-6 notation
`H2(PH)3PH4PH(P3H)2P4(HP3)2HPH4(PH)3PH2` (both expanded by me). Note: Thachuk's -21 in that row is the 2D SQUARE-lattice best
(Table 1 is the "2D HP" square-lattice table); it is not a triangular value.

## 2. Primary sources — fetched ONCE each, plain curl, UA naming V3R1T4S, no retries

| URL | HTTP | fetched (UTC) | bytes | sha256 | table values read |
|---|---|---|---|---|---|
| https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML | 200 | 2026-11-28T09:47:40Z (end 09:48:32Z) | 196,773 | 52a882759f6799e1f83b44b5325562d24f12077ceddb2a1b7d725d7e18159015 | Table 1: `S1-6 | 50 | -21 | H2(PH)3PH4PH(P3H)2P4H(P3H)2PH4(PH)4H` (2D square E*); S1-5 `-23`, S1-7 `-36` (square) |
| https://ar5iv.labs.arxiv.org/html/1907.04190 (Bouroubi & Boumedine, "A new hybrid genetic algorithm for protein structure prediction on the 2D triangular lattice") | 200 | 2026-11-28T09:49:10Z | 620,696 | 3337c4b1fd4f5b3011da10ea9a615da0711990fb5a1a32996d4eab282bf945f3 | Table 3 row 6: `6 50 -21 -23 NA -30 -38 -40 -40 Fig.7(f)` (SGA, HGA, TS, ERS-GA, HHGA, IMOG, GALSTS). Table 4 row 6: ERS-GA -30/-25.30, HHGA -38/-34.10, IMOG -38/-34.10, GALSTS -40/-37.6. Table 5 row 6: `6 50 -41 -40 (01) -36 -30 (11) -21 (20)` — E* = **-41**, GALSTS best -40 (deviation 01 from E*), worst -36, ERS-GA -30 (dev 11), SGA -21 (dev 20); deviations are consistent with E* = -41. |

Both fetched copies are byte-identical (sha256) to `inputs/thachuk_fullTextXML.xml` and `inputs/bouroubi_full.html`. Lattice and
energy convention of the bar paper, read from the fetched HTML: "each vertex of the two dimensional triangular lattice has six
neighbors" and "This type of bonds occurs if two non-consecutive hydrophobic monomers occupy adjacent grid points in the lattice" —
the claim's definition. No 401/403/429/503, no challenge page. No instruction addressed to agents in any fetched text.

The bar paper's own Fig. 9(f) conformation, decoded from the PSTricks source embedded in that same fetched HTML with
`inputs/decode_figs.py` (regenerated in a scratch directory because `inputs/paper_fig9f_s1_6_drawn.txt`, named in INSTRUCTION.md,
is NOT present in this context — a packaging slip; the 9i files were copied instead): `S1-6 (Fig 9(f)): 50 residues, unit triangular
steps, self-avoiding -> energy as drawn -40, with the chain reversed -40 | table GALSTS -40 | MATCH`; my regenerated
`paper_fig9f_s1_6_drawn.txt` has sha256 fa350bb91f3c6ace2c63cbfae93276640aef39ec07604d486070cdd7a95de565 and scores -40 with both
checkers. Treated as a published object: -40, above -42.

## 3. Every other published number for this cell

- **Fefelova, Lytvynenko, Fefelov 2021**, UJIT 3(2) 27-32, DOI 10.23939/ujit2021.02.027. Local copy `inputs/fefelova_2021/
  fefelova_2021_ujit_4027.pdf` (sha256 b18550cd98d5cf666373121160e4a0e4846ec50f079006289e2b96f36f5fd057), rendered with pdftoppm and
  read by me from the page images (not from the transcription). Printed p. 28 (Section 2): N_i = (x_i, y_i) coordinates of a node of
  the two-dimensional triangular lattice; E(S) = -Σ_{1≤i≤j-2<n-2} I(N_i,N_j) h(s_i,s_j), I = 1 if N_j is adjacent to N_i, h = 1 if
  both hydrophobic — non-consecutive contacts, same convention. Printed p. 29, Fig. 1: node (0,0) joined to (1,0), (0,1), (0,-1),
  (1,1), (-1,-1) [and (-1,0) as the reverse of RU] — the six neighbours of the claim's lattice; moves LD (-1,-1), LU, F (0,1), RU
  (1,0), RD (1,1). Printed p. 30, Table 2 row 6: length 50, `h2(ph)3ph4p(hp3)2hp4(hp3)2hph4(ph)3ph2` (= Thachuk S1-6, expanded).
  Printed p. 31, Table 4 "Порівняльні результати тестування розробленого алгоритму" (columns кращий/середній = best/mean over 30
  runs), row 6: HHGA -38/-34.10, IMOG -38/-34.10, GALSTS -40/-37.6, **CLONALG+DE -41/-39.30**. A genuine 6-neighbour triangular
  table; -41 is a published value to beat (it is).
- **Thukral et al. 2018**, Advances in Bioinformatics, Article ID 7607384, DOI 10.1155/2018/7607384 (PMC6031167). Local copy
  `inputs/thukral_2018/thukral_2018_PMC6031167.xml` (sha256 9ef2114be3a5de5b1196e6c2ca707c73083bc99a7568ad53449ec2d7b63378a9), rows
  re-parsed by me. Table 5 caption: "Benchmark HP sequences [47] and their respective free energy E* value with the various methods
  on the 2D triangular lattice model." Row B6 (length 50, sequence = Thachuk S1-6 expanded): HGA [48] -23, ERS-GA [39] -32, HHGA
  [39] -32, TS [49] N/A, CMA [47] -41, OSSGA [40] -41, MA(EP+HC) -38. Judged from the primary text: its Section 3 defines the
  "triangular" lattice by EIGHT moves — "C ∈ {F, B, U, D, FU, BU, BD, FD} (n-1) for two-dimension square and triangular lattice …
  forward, backward, up, down, forward-up, backward-up, backward-down, and forward-down direction" — i.e. the square lattice plus
  all four diagonals, a different graph from the 6-neighbour lattice of this claim. Its energy definition (Section 2) is the
  non-consecutive-contact convention. So Table 5 is not a genuine 6-neighbour table by its own lattice definition; its CMA/OSSGA
  -41 entries come from Islam & Chetty 2013 (IEEE TEVC 17(4)) and Su & Tsay 2014 (IS3C), which I did not read. Either way, every
  number in that row is ≥ -41, so it neither ties nor beats -42 on any reading.
- **Bockenhauer, Ullah, Kapsokalivas, Steinhöfel, WABI 2008** (LNBI 5251, 369-381, "A Local Move Set for Protein Folding in
  Triangular Lattice Models"): UNREAD. One honest fetch of the Springer landing page
  (https://link.springer.com/chapter/10.1007/978-3-540-87361-7_31, HTTP 200, 2026-11-28T10:17:44Z) shows the abstract only —
  "This is a preview of subscription content, log in via an institution to check access … Buy Chapter EUR 29.95". No workaround
  attempted. Both secondary tables that cite it (Bouroubi-Boumedine Table 3 "TS: NA"; Thukral 2018 Table 5 "TS [49]: N/A") report no
  value for this cell in it. Residual risk: a number for S1-6 hidden in its paywalled tables cannot be excluded by me.
- `inputs/published_values.md` lists exactly these sources; nothing in it is below -41.

## 4. Last 24 months (2024-11-28 → 2026-11-28): literature and code

- arXiv API (export.arxiv.org, 7 queries, 2026-11-28T09:53Z–10:10Z; e.g. `abs:"triangular lattice" AND (hydrophobic OR "HP model"
  OR "protein folding")`, `("HP model" OR hydrophobic-polar) AND lattice`, `all:Thachuk`, `id:2504.15634`, FCC/hydrophobic). Post-cutoff
  hits touching HP lattice folding, each read from its arXiv HTML: 2511.06617 (Kjos-Hanssen, nonmonotonicity under concatenation —
  theory on small constructed words, no benchmark energies), 2502.20632 (variational annealing, 2D SQUARE Istrail benchmark; its
  "50mer" is Thachuk S1-6 at -21 on the square lattice), 2412.20329 and 2504.15634 (3D cubic RL), 2606.02104 / 2604.26861 / 2510.15316
  / 2508.02369 (quantum / QUBO, 3D or square), 2611.19158 (sequence design). No 2D-triangular value for S1-6. The only arXiv paper with a
  2D-triangular benchmark table remains 1907.04190 (2019/2021).
- Crossref (from-pub-date:2024-11-28, 4 bibliographic queries, 2026-11-28T10:18Z): the 2D-HP hits are square-lattice studies
  (10.54254/2753-8818/2026.hz38370 "…on a square lattice", 30-mers; 10.54254/2753-8818/2026.hz37332, 20-mers), a metaheuristic review
  (10.61173/rrx24377), quantum/QUBO papers (10.1088/2058-9565/ada08e, 10.1109/reccap69368.2026.11723407), 3D (10.55041/ijcope.v2i4.535),
  the prospr order-parameter paper (10.1016/j.jocs.2026.103045, square/cubic). Nothing triangular for this sequence.
- Semantic Scholar API: HTTP 429 at 2026-11-28T10:21:43Z — stopped, not retried (a search index, not the primary source).
- GitHub repository search (6 queries, 2026-11-28T10:14–10:15Z): no repository on HP folding on the 2D triangular lattice updated
  in the window. Checked: Brsanch/hp-folding (created 2026-11-24, "certified global optimality proofs…", releases v1.0.0/v1.0.1,
  no assets) — 2D HP on Z^2 SQUARE lattice only (its "2D50" = Thachuk S1-6 with C* = 21 on the square lattice, i.e. the known
  square optimum; nothing triangular); okkevaneck/prospr — "only square lattices are supported"; Mohaimenul-Peyal/CMHA-HP-FCC — 3D
  FCC. The unauthenticated GitHub core rate limit (60/h) was exhausted at ~10:16Z; no retry.
- This repo (elder-plinius/V3R1T4S): `releases` → HTTP 200, 0 releases (no assets); `tags` → none; TROPHY_CASE.md: no entry for
  hp-lattice-folding-benchmark-energies (grep hp-lattice|Thachuk|hydrophobic|triangular: none); known-knowns/: no hp-lattice
  package (the only grep hits are a packomania criterion note and a charter line that names the target as dropped). Pull requests,
  `state=all`, all 13 pages fetched 2026-11-28T09:51:55Z–09:52:41Z: 1214 PRs (#1…#1269; 641 closed, 573 open). None mentions
  hp-lattice, Thachuk, hydrophobic, HP model, Bouroubi, Fefelov, Thukral or fcc-or-tri; the 13 "triangular" hits are other targets
  (heptiamonds #1243, peg solitaire #905/#906/#1003, lattice gas #960, percolation #239, packomania #234/#354, auctions #682/#811,
  Benzel #903, saw connective constant #534). No competing or prior claim for this cell.

## 5. Comparison with the published objects for the cell (and neighbours)

- Published objects for S1-6 on this lattice: the Fig. 9(f) drawing (-40; coordinates published) and the -41 conformations of
  Bouroubi's E*/Fefelova's CLONALG+DE (energies only, no coordinates published). Neighbouring cells: S1-5 (-43 GALSTS; Fig. 9(e)),
  S1-7 (-70; Fig. 9(g)); nothing there transfers to S1-6.
- The exhibit is NOT a lattice-symmetry image or chain-reversal image of the Fig. 9(f) walk (tested against all 12 lattice
  symmetries × reversal; also not of the second-run object). It shares 22 of the 40 published contacts and has 20 contacts the
  published drawing lacks (and 18 the published one has that it lacks); at most 41 of 50 residues can be superposed under any
  symmetry + translation. Relabelling, symmetry, restriction, deletion or a numerical polish of a published object cannot change
  its energy; -42 is a different conformation, not a trivial edit of -40 or -41.
- Seeding: per `object/exhibit_s1_6_v4.log` the run was seeded (HPINIT) from the claimant's own unpublished 2026-11-26 -35
  conformation (`tri2_s1_6_a.best loaded: energy -35`), not from any published object; improvements -38 (8 s), -39 (14 s), -40
  (19 s), -41 (295 s), -42 (714 s). A second, random-start run reached -42 at 292 s with a different conformation (18 shared
  contacts) — corroboration that -42 is reachable, nothing more. No optimality is claimed and none is needed for this partial win.
- Strict comparison: -42 < -41 (Bouroubi-Boumedine Table 5 E*; Fefelova Table 4 CLONALG+DE best; Thukral Table 5 CMA and OSSGA on
  their 8-move lattice) < -40 (GALSTS, Fig. 9(f), IMOG) < -38 < -36/-32/-30/-23/-21. No published value ≤ -42 found anywhere.

## 6. Caveats recorded honestly

1. Bockenhauer et al. 2008 full text unread (paywalled; see §3). Islam & Chetty 2013 and Su & Tsay 2014 (the sources of the -41 in
   Thukral's row) not read; their reported values are -41, above -42 regardless of lattice.
2. Semantic Scholar (429) and further GitHub API reads (rate limit) were not retried; the mandated PR-list sweep and the release/tag
   checks completed before the limit.
3. Non-indexed venues (regional journals) cannot be excluded by the API searches above.
4. The -41 in Bouroubi-Boumedine's Table 5 is labelled "best energy value" (BKV) without a cited source; the -41 in Fefelova 2021 is
   an algorithm's best over 30 runs on a verified 6-neighbour lattice. Taking -41 as the bar is the conservative reading (-42 also
   beats the -40 of the paper's own algorithm and drawing).
5. Packaging slips in this context (do not affect the result): `inputs/paper_fig9f_s1_6_drawn.txt` missing (regenerated, §2);
   `inputs/seqs/` holds only s1_6.txt so `inputs/decode_figs.py` and `inputs/expand_seqs.py` cannot run here as shipped (I expanded
   the sequences myself from the fetched XML); `inputs/bouroubi_tri_table.txt` has empty "full table" sections (I re-extracted the
   rows from the HTML).
6. Operational note: my first scratch directory under /tmp was overwritten by another concurrent process; I moved to a private
   mktemp directory and re-derived everything from the `inputs/` copies, which are byte-identical (sha256) to my live fetches
   recorded in §2 at fetch time. No primary source was fetched twice.

## 7. Result

The exhibit is a valid -42 conformation of Thachuk S1-6 on the 6-neighbour 2D triangular lattice; the best published value for that
cell on that lattice is -41 (Bouroubi-Boumedine 2021 Table 5 E*, fetched live HTTP 200 at 2026-11-28T09:49:10Z; Fefelova 2021
Table 4); every other number published for the sequence under a "triangular" label is ≥ -41; nothing in the last 24 months of arXiv,
Crossref or GitHub, in this repo's trophy case, known-knowns, releases or 1214 pull requests, ties or beats -42. -42 strictly beats
everything known. Novelty: PASS for the enumerated partial win `fcc-or-tri-new-best` (one cell: S1-6, 2D triangular).

context: headless pi -p
pass: true