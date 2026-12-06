# VERDICT — panel skeptic — hp-lattice-folding-benchmark-energies, partial win `fcc-or-tri-new-best`, cell S1-6 / 2D triangular / claimed -42

Judge-from-primary-text run in `criterion_ctx/` (2026-11-28). Everything below was re-done in this
session with my own code; the shipped checker was run but not trusted alone.

## 1. The object (object/exhibit_s1_6_v4.txt)
- sha256 recomputed: `185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c` — matches the claim.
- `python3 inputs/check_hp_tri.py object/exhibit_s1_6_v4.txt inputs/seqs/s1_6.txt` run twice:
  `VALID: n=50, lattice=2D-triangular, H-H contacts=42, energy=-42` (exit 0), deterministic.
- Independent re-implementation from the definition (not the shipped code): 50 coordinate lines,
  indices exactly 0..49, all z=0, 50 distinct sites, all 49 consecutive bonds in
  {(±1,0),(0,±1),(1,1),(-1,-1)}, 42 H-H pairs with |i-j|>1 at triangular adjacency → E = -42.
  The trailing `energy -42` line equals the recount. The conformation additionally has 13 H-H
  pairs at the (1,-1)/(-1,1) offsets that exist only on the 8-neighbour square+diagonals graph;
  these are correctly NOT counted (so -42 is a genuine 6-neighbour count, not an inflated one).
- Negative controls on the checker (all correctly INVALID): one-point mutation of the seq line
  (P2→H), swap H13/P14, a 3-mer step (1,-1) or (-1,1) [8-neighbour-only diagonals], overlap of
  two residues, a missing residue, a displaced residue. Note S1-6 is a palindrome, so "reversed
  sequence" is not a mutation and was not used as a control.
- Corroboration only (not the claimed object): `object/second_run_v4_s1_6_b.best.txt`
  (sha 4d9da7f4…) is a different conformation, checker VALID with 42 contacts, energy -42.

## 2. Hidden quantifier (i): "one of the SAME sequences" — character-for-character
- `inputs/thachuk_fullTextXML.xml` (PMC2071922, Europe PMC fullTextXML) **re-fetched live in this
  session: byte-identical** (sha `52a882759f6799e1f83b44b5325562d24f12077ceddb2a1b7d725d7e18159015`).
- Table 1 ("Standard benchmark sequences") row parsed from the XML: `S1-6 | 50 | -21 |
  H2(PH)3PH4PH(P3H)2P4H(P3H)2PH4(PH)4H`. My own run-length expander gives
  `HHPHPHPHPHHHHPHPPPHPPPHPPPPHPPPHPPPHPHHHHPHPHPHPHH` (50 chars, 24 H / 26 P), which equals
  `inputs/seqs/s1_6.txt` and the exhibit's `seq` line character-for-character.
- The comparison tables use the same string: Bouroubi-Boumedine Table 2 row 6
  (`H2(PH)3PH4PH(P3H)2P4(HP3)2HPH4(PH)3PH2`), Fefelova Table 2 row 6, and Thukral Table 5 B6
  all expand to exactly the Thachuk S1-6 string.

## 3. Hidden quantifier (ii): is the lattice REALLY the 6-neighbour triangular one?
- Exhibit: yes (Section 1) — only the six moves are used.
- Bouroubi & Boumedine 2021 (arXiv 1907.04190 / TJEES 29(2)); `inputs/bouroubi_full.html`
  **re-fetched live from ar5iv: byte-identical** (sha `3337c4b1fd4f5b3011da10ea9a615da0711990fb5a1a32996d4eab282bf945f3`).
  Primary text: "each vertex of the two dimensional triangular lattice has six neighbors"; moves
  1..6 = Right-Up, Up, Left-Up, Left-Down, Down, Right-Down; grid neighbours (i±1,j),(i,j±1),
  (i+1,j+1),(i-1,j-1). Energy `E(s) = -Σ_{i=1}^{n-2} Σ_{j=i+2}^{n} δ_ij x_ij` — non-consecutive
  H-H contacts, -1 each. Same lattice, same convention as the claim.
- Fefelova, Lytvynenko & Fefelov 2021 (UJIT 3(2), DOI 10.23939/ujit2021.02.027);
  `inputs/fefelova_2021/fefelova_2021_ujit_4027.pdf` **re-fetched live from science.lpnu.ua:
  byte-identical** (sha `b18550cd98d5cf666373121160e4a0e4846ec50f079006289e2b96f36f5fd057`).
  I rendered the pages myself (pdftoppm). Fig. 1 / Table 1 (p. 29) define six moves
  F(0,1), B(0,-1), RU(1,1), RD(1,0), LU(-1,0), LD(-1,-1) — exactly the 6-neighbour triangular
  lattice of the claim. Energy (p. 28) `E(S) = -Σ_{i=3}^{n} Σ_{j=1}^{i-2} I(N_i,N_j)·x_ij` —
  non-consecutive H-H contacts, -1 each. Same lattice, same convention.
- Thukral et al. 2018 (Adv. Bioinformatics, PMC6031167); `inputs/thukral_2018/thukral_2018_PMC6031167.xml`
  **re-fetched live: byte-identical** (sha `9ef2114b…`). Verbatim Section 3: "C ∈ {F, B, U, D, FU,
  BU, BD, FD}^(n-1) for two-dimension square and triangular lattice, respectively … single step
  move of (1, 0), (-1, 0), (0, 1), (0 -1), (1, 1), (-1, 1), (-1, -1), and (1, -1)". That is EIGHT
  moves — the square lattice plus all four diagonals — not the 6-neighbour triangular lattice of
  this claim's definition. Its Table 5 caption says "on the 2D triangular lattice model", but
  judged from the primary text the table is for a different graph. Its B6 values (CMA -41,
  OSSGA -41, MA(EP+HC) -38, HGA -23, ERS-GA -32, HHGA -32, TS N/A) are therefore NOT counted as
  published 6-neighbour-triangular values for this cell. This does not change the outcome: every
  one of them is ≥ -41, so -42 is strictly below them regardless.

## 4. Hidden quantifiers (iii)/(iv): published table with URL, and "strictly below the published value"
- Bouroubi-Boumedine Table 5 (parsed from the live-identical HTML, caption "E* is the best energy
  value"), row 6: `E* -41 | GALSTS Best -40 (01) | Worst -36 | ERS-GA Best -30 (11) | SGA Best -21 (20)`.
  Table 3 row 6: SGA -21, HGA -23, TS NA, ERS-GA -30, HHGA -38, IMOG -40, GALSTS -40.
  So the paper's E* (best-known) for sequence 6 is **-41**; its own algorithm reached -40.
- Fefelova et al. Table 4 (read by me from the rendered printed p. 31), row 6: HHGA -38/-34.10,
  IMOG -38/-34.10, GALSTS -40/-37.6, **CLONALG+DE best -41** / mean -39.30. Here -41 is the
  paper's own result, on the 6-neighbour triangular lattice.
- Strictly-below test under every reading: -42 < -41 (Bouroubi E*; Fefelova CLONALG+DE) and
  -42 < -40 (Bouroubi GALSTS/IMOG; Fefelova GALSTS). Holds.
- URLs exist and resolve: https://arxiv.org/abs/1907.04190 (ar5iv HTML fetched HTTP 200 today),
  https://science.lpnu.ua/sites/default/files/journal-paper/2021/dec/26116/4027.pdf (HTTP 200 today),
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML (HTTP 200 today).
- "Published value" = paper's own best or another's? Both readings give -41 (Bouroubi cites it as
  BKV, Fefelova attains it); both are strictly above -42.

## 5. Null model
Explicit-object claim: the null to exclude is "the checker passes an invalid or wrong-lattice
object". Excluded by independent recount and by the negative controls in Section 1 (8-neighbour
diagonal steps and sequence mutations are rejected; (±1,∓1) H-H pairs are not counted). No
statistical null model is applicable.

## 6. Other published numbers for this cell / novelty
- inputs/published_values.md lists every number found; I confirmed each against the fetched
  primary copies: -41 (Bouroubi E*), -41 (Fefelova CLONALG+DE), -40/-38/-30/-23/-21 (Bouroubi
  Table 3 columns), -41/-41/-38/-32/-32/-23 (Thukral B6, 8-neighbour lattice, excluded as above).
  None is below -42.
- Limited live probe (arXiv API metadata search for triangular-lattice HP papers; Semantic
  Scholar rate-limited): nothing found reporting an S1-6 2D-triangular value below -42;
  arXiv 2504.15634 (named in the full criterion) is a 3D-paper and does not bear on this cell.
  This is not an exhaustive NOVELTY search (which the full criterion, not this partial win,
  requires); the partial win is judged against the published table with URL, which is satisfied.
- No optimality proof for S1-6 on the 2D triangular lattice is known to me; a proof of -41 would
  in any case be refuted by the verified -42 object, so it cannot be a hidden bar.

## 7. Judgement
Partial win `fcc-or-tri-new-best`, read literally:
(i) SAME sequence — Thachuk Table 1 S1-6, verbatim character-for-character (live-refetched XML): **met**;
(ii) 6-neighbour 2D triangular lattice — object uses only the six moves; both bar tables define the
     same six-move lattice and the same non-consecutive-contact energy: **met**;
(iii) a published table with URL exists — Bouroubi-Boumedine 2021 Table 5 (arXiv 1907.04190) and
     Fefelova et al. 2021 Table 4 (DOI 10.23939/ujit2021.02.027), both re-fetched byte-identical: **met**;
(iv) strictly below the published value — -42 < -41 (and < -40 for Bouroubi's own GALSTS): **met**.
Not subsumed by any other win (the square/cubic tables have no bearing on this triangular cell).
This is a genuine, non-subsumed win.

confirmed_scope: The conformation object/exhibit_s1_6_v4.txt (sha256 185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c), carrying the Thachuk 2007 Table 1 sequence S1-6 verbatim (50 residues), is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice with 42 non-consecutive H-H contacts, energy -42, strictly below the published -41 (Bouroubi-Boumedine 2021 Table 5 E*, arXiv 1907.04190; Fefelova, Lytvynenko & Fefelov 2021 Table 4 CLONALG+DE best, DOI 10.23939/ujit2021.02.027) and below the -40 of Bouroubi-Boumedine's own GALSTS.

context: headless pi -p
pass: true
