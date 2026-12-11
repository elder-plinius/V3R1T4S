<!-- packager's note: absolute workspace paths and temporary-folder paths in this verdict were replaced mechanically by run-folder/, workspace/ and tmp/ (kit/SUBMIT.md: panel files never contain absolute paths); nothing else was changed. The verdict as written is in the run folder. -->

# VERDICT — hp-lattice-folding-benchmark-energies / partial win `fcc-or-tri-new-best` / S1-9, 2D triangular, -101

Skeptic panel, run folder `runs/2026-11-28-0341/panel/criterion_ctx`, judged literally against the
partial-win statement: "A new best-known energy for one of the same sequences on the 3D FCC or 2D
triangular lattice where a published table (with URL) exists, strictly below the published value."

## Decision

The partial win is met. Every element was re-established independently from the definition, not from
the claimant's scripts alone.

## Evidence (what I ran and found)

1. **Object identity.** `object/exhibit_s1_9_v4.txt` sha256 `105841ad…a768d17` — equals the claimed hash.
2. **Provided checker, twice (deterministic):** `python3 inputs/check_hp_tri.py object/exhibit_s1_9_v4.txt inputs/seqs/s1_9.txt`
   → `VALID: n=85, lattice=2D-triangular, H-H contacts=101, energy=-101` both runs, exit 0.
3. **My own checker, written from the definition only** (occupancy-dict adjacency, z ignored but all z=0):
   seq 85 chars, indices 0..84, every step in {(±1,0),(0,±1),(1,1),(-1,-1)}, self-avoiding, H=59, P=26,
   non-consecutive (j>i+1) H-H contacts = 101, energy -101 = the file's `energy` line. The exhibit's
   H-sites are a compact hexagonal core (side-5 hexagon of 61 sites minus two corners: 150 internal edges).
4. **Sequence, from the primary XML.** Parsed `inputs/thachuk_fullTextXML.xml` (PMC2071922, BMC Bioinformatics
   2007, Table 1 "Standard benchmark sequences") myself: row `S1-9 | 85 | -53 | H4P4H12P6(H12P3)3HP2(H2P2)2HPH`
   (raw `<sub>` tags), expanded with a from-scratch recursive expander → 85 residues
   `HHHHPPPPHHHHHHHHHHHHPPPPPPHHHHHHHHHHHHPPPHHHHHHHHHHHHPPPHHHHHHHHHHHHPPPHPPHHPPHHPPHPH`, equal
   character-for-character to the exhibit's `seq` line and to `inputs/seqs/s1_9.txt`. (Thachuk's -53 is a 2D
   **square**-lattice number — the paper never mentions "triangular" — and is correctly not used as the bar.)
5. **Bar, from the primary HTML.** `inputs/bouroubi_full.html` sha256 `3337c4b1…` matches. Table 3 row 9
   reads `9 | 85 | NA | NA | NA | NA | NA | NA | -98 | Fig.7(i)`; Tables 4–5 stop at length 64; the text says
   "Instances larger than 64 are not covered in the literature for the 2D triangular lattice model."
   Energy convention is identical: `E(s) = -Σ_{i=1}^{n-2} Σ_{j=i+2}^{n} δ_ij x_ij` ("non-consecutive").
   Table 2 row 9 is the identical run-length string `H4P4H12P6(H12P3)3HP2(H2P2)2HPH`.
   The paper's own Fig. 9(i) conformation (`inputs/paper_fig9i_s1_9_reversed.txt`) scores -98 under my
   checker — reproducing the table value.
6. **-101 < -98** strictly (by 3). All other Table 3 columns are NA at length 85.

## Hidden quantifiers hunted

- *"Same sequence"* — yes, verbatim (item 4). Bouroubi's benchmark row 9 is the same string.
- *"Really the 6-neighbour triangular lattice?"* — **Exhibit:** yes (item 3). **Bar paper:** its textual
  neighbour list `(i±1,j),(i±1,j±1)` (all six cells in the two adjacent columns) is triangle-free and cannot be
  embedded as six equal-length vectors, i.e. it is *not* the triangular-lattice graph — a typo in the paper.
  Resolved from the paper's own drawings: of the 544 PSTricks segments in the embedded Fig. 9 source, the
  499 chain-step segments lie exclusively on three undirected axes at 30°/90°/150° (a regular triangular
  lattice, 60° spacing; 0 segments at 0°/45°/60°/120°/135°), and Fig. 9(a,b,d,f,i,j) decode to the Table 3
  values on the claim's lattice. The paper's operational lattice is therefore the standard 6-neighbour one and
  -98 is a genuine published value for this cell on this lattice.
- *"Energy convention the same?"* — yes (item 5).
- *"Which published tables count?"* — Bouroubi-Boumedine (arXiv 1907.04190 / TJEES 29(2) 2021) counts.
  Fefelova et al. 2021: sequences 1–8 only, no S1-9 value. Böckenhauer et al. 2008 (TS): NA at length 85 per
  Bouroubi's Table 3 (paywalled, unread). **Thukral et al. 2018 does NOT count** — reasons below.
- *Subsumed?* — No. The folder records an earlier -99 on this cell as CONFIRMED_PARTIAL but unsubmitted
  (2026-11-27); -101 is strictly below both -98 and that -99, i.e. a new best-known energy for the cell.
- *Null model* — not needed: this is an explicit-object claim whose content is deterministically decidable
  (validity + energy of one file), and I verified it twice with two independent checkers. Judged; agreed.
- *Optimality* — not required by the partial win. (Side finding: 59 H-sites have at most 150 internal edges on
  this lattice — side-5 hexagon minus two corners; hexagonal isoperimetry, confirmed by exhaustive pair-removal,
  swap search and 12-start annealing, never exceeded — and the sequence has 49 consecutive H-H bonds, so
  non-consecutive contacts ≤ 150 − 49 = 101. The exhibit attains the bound, so -101 is the optimum; no
  published proof of optimality exists, and nothing on this lattice can be below it.)

## Thukral et al. 2018, Table 5 row B9 = -115 — decision: excluded from "a published table for the 2D triangular lattice"

Judged from the primary text (`inputs/thukral_2018/thukral_2018_PMC6031167.xml`, sha256 `9ef2114b…`, verified):

1. The paper's own lattice definition (Section 3, verbatim): "C ∈ {F, B, U, D, FU, BU, BD, FD} (n-1) for …
   triangular lattice … single step move of (1,0), (-1,0), (0,1), (0,-1), (1,1), (-1,1), (-1,-1), and (1,-1)";
   the move encoder draws "forward-up (FU), backward-up (BU), forward-down (FD), and backward-down (BD) … by
   random numbers 6, 7, 8, and 9"; Fig. 1's example encoding "FDDBUBUUFUFDFDFDDBU" uses those moves. That is the
   square lattice plus all four diagonals (8-neighbour), a different graph from the 6-neighbour triangular
   lattice of the bank's definition and of the exhibit. Its caption label notwithstanding, Table 5 is not a
   table for the lattice named in the partial win.
2. Its B9 sequence as printed, `H4P4H12P6H12P3H12P3H12P3H(P2H2)2(PH)2`, expands to **84** residues and is not
   the Thachuk S1-9 string (one P short), so it is not even the same sequence as printed.
3. Independent corroboration: -115 is impossible on the 6-neighbour triangular lattice for this sequence —
   the combinatorial maximum of non-consecutive contacts is 101 (above), so -115 exceeds it by 14 and cannot be
   a 6-neighbour value under any reading. (Consistently, Thukral's own MA(EP+HC) values for B1–B8, e.g. -17 for
   the 20-mer whose triangular optimum is -15, are not triangular-lattice energies, while its literature
   columns HGA/ERS-GA/HHGA/TS/CMA/OSSGA are the standard triangular values.)
4. Consequence check: if -115 counted, the partial win would be unattainable for this cell by *any* triangular
   conformation, which contradicts the partial win's own definition. Excluding it is the only literal reading.

## confirmed_scope

The conformation `object/exhibit_s1_9_v4.txt` (sha256 105841ad…a768d17; seq = Thachuk 2007 Table 1 S1-9 verbatim, 85 residues) is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice with 101 non-consecutive H-H contacts, energy -101, strictly below the only published 6-neighbour 2D-triangular value for S1-9, -98 (Bouroubi & Boumedine 2021, arXiv 1907.04190 / TJEES 29(2), Table 3 row 9, GALSTS; all other columns NA).

## Reproduction (this folder)

```
python3 inputs/check_hp_tri.py object/exhibit_s1_9_v4.txt inputs/seqs/s1_9.txt   # VALID ... energy=-101
python3 inputs/check_hp_tri.py inputs/paper_fig9i_s1_9_reversed.txt inputs/seqs/s1_9.txt   # -98 (bar paper's own drawing)
sha256sum object/exhibit_s1_9_v4.txt inputs/bouroubi_full.html inputs/thukral_2018/thukral_2018_PMC6031167.xml
```
Own scripts (from-definition checker, XML sequence expander, drawing-angle census, 59-site edge bound) were run
from a private temp dir after a collision was noticed on the shared `tmp/skeptic/mycheck.py` (another process
overwrote it mid-session); no file under `inputs/` or `object/` was modified — all hashes equal those recorded.

context: headless pi -p
pass: true
