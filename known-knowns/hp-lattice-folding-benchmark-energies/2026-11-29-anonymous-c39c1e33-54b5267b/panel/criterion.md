# VERDICT — criterion skeptic, S1-10 2D-triangular -96 (panel-s1_10, run 2026-11-29-0341)

Panel role: skeptic for the full success criterion / the named partial win `fcc-or-tri-new-best`.
Judged from the primary texts in this packet (fetched copies hash-checked against
`inputs/fetch_record_2026-11-29.txt` and `inputs/thukral_2018/README.txt`), with every number below
recomputed independently in a scratch directory (`mktemp -d`, removed afterwards).

## Decision

**pass: true** — the claim meets the partial win `fcc-or-tri-new-best` literally on all four of its
conditions. Not a full-bank win (the full criterion speaks of square/cubic tables; this is a
triangular-lattice result and is judged as the partial win). It is not subsumed by any other
published number for this cell.

## What was independently verified

| Item | Evidence | Result |
|---|---|---|
| Object identity | `sha256sum object/exhibit_s1_10_v5.txt` | `54b5267b9c2454cfb2ff67edb9fa5de9dcbe5d7debdaae3a65b00e6f44df469f` — matches the claim |
| (i) "same sequence", character-for-character | S1-10 row extracted straight from `inputs/thachuk_fullTextXML.xml` (sha256 `52a88275…` = fetch record), `<sub>` flattened: `P3H2P2H4P2H3(PH2)2PH4P8H6P2H6P9HPH2PH11P2H3PH2PHP2HPH3P6H3`; expanded with my own run-length expander (100 residues, 56 H) | `==` the object's `seq` line, `==` `inputs/seqs/s1_10.txt` |
| (i) also vs the bar paper's own sequence | Bouroubi Table 2 row 10 is printed `…H3(PH2)3H2P8…` (differently notated from Thachuk's `…H3(PH2)2PH4P8…`) | expands to the identical 100-character string (`(PH2)3H2` ≡ `(PH2)2PH4`); the bar's -87 is for the same sequence |
| (ii) lattice of the object | 100 `i x y z` lines, indices exactly 0..99, all z = 0, all 99 steps ∈ {(±1,0),(0,±1),(1,1),(-1,−1)}; step histogram {(0,1):20,(0,−1):23,(1,0):14,(−1,0):15,(1,1):17,(−1,−1):10}; **zero** steps of (1,−1)/(−1,1) | valid self-avoiding walk on the 6-neighbour 2D triangular lattice (all sites distinct) |
| (iv) energy | recount of H-H pairs with \|i−j\|>1 at triangular adjacency: **96** (39 consecutive HH pairs correctly excluded) | E = −96 = the claimed `energy -96`; the packet's `inputs/check_hp_tri.py` (same lattice, same convention) also prints `VALID … energy=-96`, exit 0 |
| (iii) published table with URL | `inputs/bouroubi_full.html` (ar5iv arXiv 1907.04190, sha256 `3337c4b1…` = fetch record) | Table 3 row 10: length 100, SGA/HGA/TS/ERS-GA/HHGA/IMOG = NA, **GALSTS = −87**, "Fig.7(j)" |
| (iv) strictly below | −96 < −87 | yes, by 9 |
| Corroboration of the bar | Paper's own Fig. 9(j) decoded from the PSTricks source in the HTML (`inputs/paper_fig9j_s1_10_drawn.txt`) | 100 residues, only the 6 triangular steps, self-avoiding, 87 contacts, E = −87 — the published value is a realisable value on the claim's lattice for the claim's sequence |

## Hidden quantifiers hunted

1. **"Same sequence"** — satisfied against the primary XML, not just the packet's transcription. The bar
   paper's differently-notated formula expands to the same string, so -87 is a value for *this* sequence.
   Thukral/Dubey B11 is **not** the same sequence as printed (45 H vs 56 H; differs at positions ~63–78).
2. **Lattice — is it really 6-neighbour triangular?**
   - *Object:* yes (table above). It would also be a legal embedding on an 8-move square+diagonals graph
     (the 6-move set is a subset), but the energy is counted under the 6-neighbour convention only; the
     extra diagonals are not counted (they would give 133). Nothing is stretched.
   - *Bar paper (Bouroubi–Boumedine):* its Section 2 prose is sloppy — Fig. 1's words ("Right-Up, Up,
     Left-Up, Left-Down, Down, Right-Down") and Fig. 3's list {(±1,0),(±1,±1)} each describe a
     **bipartite** 6-regular graph, which cannot be the triangular lattice (the triangular lattice has
     triangles). However its actual drawings are on the standard triangular lattice: the PSTricks
     axes are two equal-length vectors (14.226 pt) at 30° and 90°, i.e. 60° apart, and the decoded
     Fig. 9(j) and 9(i) walks use all of {(±1,0),(0,±1),(1,1),(−1,−1)} (15 and 23 axis steps
     respectively) and **no** (1,−1)/(−1,1) step. So -87 is a genuine value on the claim's lattice.
     In any reading, the published table is labelled "2D triangular lattice", has a URL, and reports
     -87; -96 on the 6-neighbour triangular lattice is strictly below it. Not a blocker; noted.
   - *Thukral/Dubey 2018 (PMC6031167):* the primary XML defines the "triangular" lattice with **eight**
     moves F,B,U,D,FU,BU,BD,FD = (1,0),(−1,0),(0,1),(0,−1),(1,1),(−1,1),(−1,−1),(1,−1) — the square
     lattice plus all four diagonals, a different graph. Its Table 5 caption nonetheless says "on the 2D
     triangular lattice model". Row B11 = -72 (MA(EP+HC) only; every other column N/A). Confirmed: -72
     is **above** -96 in any reading (as a triangular table or not, as the same sequence or not); it
     cannot be the bar and does not block the claim. (Author label "Thukral" is wrong — the XML's
     contrib-group is Dubey, Balaji, Kini, Sathish Kumar; `AUTHOR_ATTRIBUTION_CORRECTION.md` is right;
   immaterial to the verdict.)
3. **Energy convention** — identical in all three texts: Bouroubi "two non-consecutive hydrophobic
   monomers occupy adjacent grid points … reduces the value of global energy with one unit";
   Dubey "two H amino acids contribute to one unit … adjacent … but nonconsecutive … negative of H-H
   contacts"; claim E = −(#H-H pairs, |i−j|>1, neighbouring). The object excludes the 39 consecutive
   HH bonds. No H-P or P-P term anywhere.
4. **"Published value": paper's own best vs another paper's** — at length 100 every non-GALSTS column
   in Table 3 is NA, so the paper's own -87 is the only published value in that table; both readings
   give -87. Fefelova 2021 covers lengths ≤ 64 only; Bockenhauer 2008 (TS) is tabulated NA at 100 by
   Bouroubi (paywalled, not in packet).
5. **"New best-known"** — our own -94 (2026-11-28) and -83 are unpublished and are not bars; -96 is
   strictly below -94 anyway (and the v5 coordinates differ from both the v4 object and the decoded
   Fig. 9(j) object — it is not a relabelling). The packet's literature sweep (OpenAlex/arXiv) found no
   other 2D-triangular table at length 100; I could not repeat that sweep offline, so the
   `confirmed_scope` names only the values I verified from fetched primary texts.
6. **Non-subsumed** — the full criterion (per the instruction) concerns the square/cubic tables; a
   triangular-lattice new-best is therefore a distinct partial win, not a weakening of a full win.
   `CLAIM.md` itself is **not present** in this packet (searched the whole run folder); I judged the
   partial-win statement as quoted verbatim in `INSTRUCTION.md`, as instructed.
7. **Null model** — none needed for an explicit object; the relevant nulls (invalid walk, duplicate site,
   non-triangular step, miscounted energy, relabelled published/prior object) were each checked
   directly and fail to explain the result.

## confirmed_scope

The conformation object/exhibit_s1_10_v5.txt (sha256 54b5267b…) is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice of the Thachuk 2007 Table 1 sequence S1-10 (verbatim, 100 residues) with 96 non-consecutive H-H contacts, energy -96, strictly below the published -87 for the same sequence in Bouroubi & Boumedine, arXiv 1907.04190 (TJEES 29(2) 2021), Table 3 row 10 (GALSTS; all other columns NA), and also strictly below the -72 of Dubey et al. 2018 (Adv. Bioinformatics, PMC6031167) Table 5 row B11 under any reading of that table.

context: headless pi -p
pass: true
