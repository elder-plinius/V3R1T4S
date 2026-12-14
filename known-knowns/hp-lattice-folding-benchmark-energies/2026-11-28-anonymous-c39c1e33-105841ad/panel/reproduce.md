# VERDICT — hp-lattice-folding-benchmark-energies / fcc-or-tri-new-best / S1-9 2D-triangular -101

Skeptic panel, REPRODUCE lens. Local files only, no network. Everything below was
re-derived from the saved files in this folder.

## Instruction (verbatim, from the kit)
"Before reading the author's code, write your own checker from the definition (quote it).
Verify every property and the claimed value from the saved files; re-derive every proof step.
For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch,
missing object or non-determinism."

## Definition (quoted from INSTRUCTION.md / CLAIM.md)
"a conformation is a self-avoiding walk on the 2D triangular lattice, which is Z^2 with the
6 neighbours (x±1,y), (x,y±1), (x+1,y+1), (x-1,y-1) per site. Energy = -(number of H-H
residue pairs with |i-j|>1 that sit on neighbouring lattice sites)."

## Order of work
1. Wrote `skeptic_checker.py` (this folder, stdlib only) from the definition **before** opening
   `inputs/check_hp_tri.py`. It parses the Thachuk XML itself (Table 1 row whose first cell is
   `S1-9`), flattens `<sub>` tags, expands the run-length notation with its own expander, and
   checks: sha256, file format, sequence equality (vs XML-derived S1-9 and vs inputs/seqs/s1_9.txt),
   z==0, unit triangular steps, self-avoidance, contacts (two independent counting methods),
   energy vs the exhibit's `energy` line, and energy < -98.
   `python3 skeptic_checker.py object/exhibit_s1_9_v4.txt inputs/thachuk_fullTextXML.xml inputs/seqs/s1_9.txt`
2. Ran it three times: byte-identical output, exit 0 (determinism).
3. Only then read and ran `inputs/check_hp_tri.py` twice as a cross-check, plus negative controls.

## Results (my checker, all PASS)
| property | result |
|---|---|
| sha256 of object/exhibit_s1_9_v4.txt | `105841adc7e1de72d0cba9da0aae2de8079bf4684fec3ee639ca30a92a768d17` == claimed |
| format | `seq <S>` line, exactly 85 `i x y z` lines with i = 0..84 contiguous, trailing `energy -101` line (the claimed value; verified below), nothing else |
| S1-9 from the fetched Thachuk XML | row `S1-9 | 85 | -53 | H4P4H12P6(H12P3)3HP2(H2P2)2HPH` → my expansion: 85 chars, 59 H, 26 P |
| sequence equality | exhibit `seq` == XML-derived S1-9 character-for-character; == inputs/seqs/s1_9.txt; == the row in inputs/thachuk_table1.txt |
| 2D | z == 0 for all 85 residues |
| unit steps | all 84 consecutive steps in {(±1,0),(0,±1),(1,1),(-1,-1)}; all six directions are used |
| self-avoidance | 85 distinct sites for 85 residues |
| contacts | 101 non-consecutive H-H neighbouring pairs (brute-force pair enumeration and neighbour-lookup count agree) |
| energy | -101 == exhibit's `energy -101` line |
| bar | -101 < -98 strictly (margin 3) |

Final line of my checker: `RESULT: VALID n=85 lattice=2D-triangular contacts=101 energy=-101 bar=-98`.

Not an exhaustive-search claim: the complete object (every residue, every step, every pair) was checked;
no sampling.

## Cross-check with the author's checker
`python3 inputs/check_hp_tri.py object/exhibit_s1_9_v4.txt inputs/seqs/s1_9.txt` →
`VALID: n=85, lattice=2D-triangular, H-H contacts=101, energy=-101`, identical on two runs, exit 0.
Same definition (TRI = the six vectors above; contacts j ≥ i+2). Two weaknesses that do not affect
this exhibit but are worth recording: it never checks the z column (a z≠0 file passes; mine rejects)
and it ignores the `energy` line (does not verify the claimed value; mine does). Negative controls
(seq H→P mutation, non-unit step, site collision, missing/extra residue line, wrong energy line,
z≠0): my checker rejects all six; the author's rejects the first four and the last two only via
the weakness just noted.

## The bar -98, from the primary text (inputs/bouroubi_full.html, sha256 3337c4b1…45f3 == REPRODUCE.md)
- Caption, Table 3 (verbatim): "The best conformations obtained by GALSTS compared with other
  algorithms for 10 H-P sequences in 2D triangular lattice model. Instances larger than 64 are
  not covered in the literature for the 2D triangular lattice model."
- Row 9 (verbatim, flattened): `9 85 NA NA NA NA NA NA -98 Fig. 7(i)`; the row-9 sequence is
  printed `H4 P4 H12 P6 (H12 P3)3 H P2 (H2 P2)2 H P H`, i.e. Thachuk S1-9's notation verbatim.
  "-98" occurs exactly once in the whole paper; Tables 4 and 5 stop at length 64, so -98 is the
  paper's only number for this cell.
- Lattice (verbatim): "each vertex of the two dimensional triangular lattice has six neighbors";
  Figure 1 directions Right-Up, Up, Left-Up, Left-Down, Down, Right-Down. Energy (verbatim LaTeX):
  `E(s)=-\sum_{i=1}^{n-2}\sum_{j=i+2}^{n}\delta_{ij}\ x_{ij}` with δ_ij = 1 iff both H — the
  non-consecutive-contact convention of this claim.
- Caveat on the primary text: Figure 3's neighbour list `(i+1,j),(i+1,j+1),(i-1,j+1),(i-1,j),(i-1,j-1),(i+1,j-1)`
  read literally as Cartesian coordinates is a triangle-free 6-regular graph, not a triangular
  lattice — a sloppy figure. The operative lattice is Figure 1 plus the drawings, and the
  paper's own Fig. 7(i) conformation for this cell (inputs/paper_fig9i_s1_9_reversed.txt, decoded
  from the PSTricks source) uses exactly the six step directions of this claim's definition, is
  self-avoiding, and scores **-98 under my checker** — the published bar is reproducible under the
  claim's convention. Independent geometry check on the raw PSTricks: all 499 lattice edges lie on
  the 30°/90°/150° axes (60° triangular lattice); the 22 horizontal segments are sub-figure frames.
- inputs/bouroubi_tri_table.txt row `9 85 NA NA NA NA NA NA -98 Fig.7(i)` matches the HTML.

## Other published numbers for this cell (inputs/published_values.md) — judged from the primary text
- **Thukral et al. 2018, Table 5, row B9 = -115 (MA(EP+HC)), caption "… on the 2D triangular
  lattice model".** Verified in the fetched XML (sha256 9ef2114b…78a9 == README):
  Section 3 defines the lattice as `C ∈ {F, B, U, D, FU, BU, BD, FD}^(n-1)` for "triangular" —
  **eight** moves (square lattice plus all four diagonals), not the six-neighbour triangular
  lattice of this claim. Their B9 string `H4P4H12P6H12P3H12P3H12P3H(P2H2)2(PH)2` expands to **84**
  residues (one P short at position 82), so it is not Thachuk S1-9 character-for-character either.
  -115 is therefore a value on a different lattice for a different string: it is not a bar for
  the 6-neighbour 2D-triangular S1-9 cell. (The 8-move graph contains every triangular edge, so
  -115 there bounds nothing about this cell.) Out of scope.
- Fefelova et al. 2021: no value for S1-9 (sequences 1–8 only; no fetched copy in this folder,
  so taken as "no number", not as a bar).
- Bockenhauer et al. WABI 2008: NA at length 85 per Bouroubi-Boumedine Table 3 (paywalled; unread).
- Authors' own earlier -99 (2026-11-27): unpublished, not a bar.
No published 6-neighbour 2D-triangular value for S1-9 below -98 was found in the saved materials;
the live literature re-fetch is the NOVELTY skeptic's job and is not asserted here.

## Packaging notes (non-blocking)
- `inputs/expand_seqs.py` hard-codes `data/...` paths from the run folder and cannot run as-is
  here (FileNotFoundError). With the path redirected it expands S1-9 to len 85, H=59 — same as my
  expander and as the saved inputs/seqs_expand_check.txt line `S1-9 len 85 H=59 MATCH`.
- The Fig. 7(i) drawing→walk decode was produced by the author's decode_figs.py; I verified the
  resulting walk with my own checker and the drawing's edge geometry independently, but did not
  re-implement the decode. It is a convention cross-check only, not load-bearing: the bar is the
  printed Table 3 value.

## Summary
Every property and claimed value in CLAIM.md/REPRODUCE.md matched the saved files: hash, sequence
(verbatim Thachuk S1-9, re-derived from the XML), 2D, unit triangular steps, self-avoidance, 101
contacts, energy -101, strictly below the published -98 on the same lattice under the same
non-consecutive-contact convention. Both checkers deterministic. No mismatch, no missing object.

context: headless pi -p

pass: true
