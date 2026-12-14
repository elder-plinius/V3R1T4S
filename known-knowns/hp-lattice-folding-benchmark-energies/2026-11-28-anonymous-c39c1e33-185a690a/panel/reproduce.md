# VERDICT — hp-lattice-folding-benchmark-energies, S1-6 on the 2D triangular lattice, claimed −42

Skeptic panel, reproduce_ctx, 2026-11-28. Local files only (nothing fetched). Model: glm-5.4 via headless pi.

## 0. Definition I checked against (quoted from INSTRUCTION.md / CLAIM.md)

> "a conformation is a self-avoiding walk on the 2D triangular lattice, which is Z^2 with the 6
> neighbours (x±1,y), (x,y±1), (x+1,y+1), (x-1,y-1) per site. Energy = -(number of H-H
> residue pairs with |i-j|>1 that sit on neighbouring lattice sites)."

Claimed object: `object/exhibit_s1_6_v4.txt`, sha256 `185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c`,
holding `seq <S>` + one `i x y z` line per residue; energy −42 (42 non-consecutive H-H contacts);
bar −41 (E* column of Bouroubi-Boumedine 2021 Table 5; CLONALG+DE best in Fefelova et al. 2021 Table 4).

## 1. My own checker (written BEFORE reading inputs/check_hp_tri.py)

`skeptic_check_hp_tri.py` (this folder, stdlib only) — written from the quoted definition. Checks, in order:
file sha256; `seq` line is H/P only and equals the expected sequence character-for-character; exactly n
`i x y z` lines with indices 0..n−1 in order and z = 0; every consecutive step is in
{(1,0),(−1,0),(0,1),(0,−1),(1,1),(−1,−1)}; all n sites distinct; contacts counted twice — once by
brute force over all pairs with an independently written predicate for the same 6-neighbour set (unit
square minus the origin and the two anti-diagonal corners, with an assert that it equals the explicit
set on every offset in [−2,2]²) and once by neighbour lookup — energy = −contacts; the file's own
`energy` line must agree; the result must equal the claimed value and be strictly below −41.

Transparency note on my own first draft: it used a Euclidean d²=1 test for the brute-force count, which
is wrong for this sheared coordinate system ((1,1)/(−1,−1) neighbours have d²=2) and gave 29. My built-in
two-formulation cross-check caught it (29 vs 42); 13 of the 42 contacts are via (±1,±1) offsets. Fixed
before any verdict. The author's checker never had this bug.

Negative controls (all must FAIL, and do): H/P swap in the sequence, single-letter flip, 49-char expected
sequence, non-unit step, anti-diagonal (1,−1) step, collision, missing residue, duplicate index, z=1,
`energy −43` / `energy −41` line, claimed −41 on a −42 object.

Determinism: run twice → byte-identical output (`diff` empty).

## 2. The object — every property re-verified

| property | result |
|---|---|
| sha256 of `object/exhibit_s1_6_v4.txt` | `185a690a…d6a9c` — **matches** the claim |
| file shape | 52 lines: `seq …`, 50 × `i x y z` (indices 0..49 in order, all z=0), `energy -42`; LF, ASCII |
| (a) sequence == Thachuk 2007 Table 1 S1-6, character-for-character | **yes** — re-derived by me from the fetched XML (`inputs/thachuk_fullTextXML.xml`) with ElementTree + my own recursive run-length expander (`skeptic_derive_seq.py`): row `S1-6 | 50 | -21 | H2(PH)3PH4PH(P3H)2P4H(P3H)2PH4(PH)4H` → `HHPHPHPHPHHHHPHPPPHPPPHPPPPHPPPHPPPHPHHHHPHPHPHPHH` (50, 24 H / 26 P) == `inputs/seqs/s1_6.txt` == exhibit `seq` line. Notation string == `inputs/thachuk_table1.txt`. Run twice, identical. |
| (b) consecutive residues are unit triangular steps | **yes** — all 49 steps in the 6-step set |
| (c) no two residues share a site | **yes** — 50 distinct sites |
| (d) H-H pairs with \|i−j\|>1 on neighbouring sites | **42** → E = −42; both formulations in my checker agree; equals the file's `energy` line and the claimed value |
| Euclidean cross-check (independent of convention) | with the correct embedding (x − y/2, y√3/2): all 49 bond lengths = 1.000000000; min pairwise distance = 1.000000000; the unit-distance H-H pairs with \|i−j\|>1 are exactly the same 42 pairs |
| contact offsets | (−1,−1):11, (−1,0):11, (0,−1):10, (1,0):4, (0,1):4, (1,1):2 |
| author's `inputs/check_hp_tri.py` (read only afterwards; same 6-step set, same j≥i+2 rule) | run twice: `VALID: n=50, lattice=2D-triangular, H-H contacts=42, energy=-42` — agrees |

## 3. The bar −41 — re-derived from the primary texts in this folder

**Bouroubi & Boumedine 2021** (`inputs/bouroubi_full.html`, sha256 `3337c4b1…45f3` == REPRODUCE.md). I parsed
the `<figure>` tables myself (not via `inputs/bouroubi_tri_table.txt`):
- Table 5 ("E* is the best energy value"), row 6: `E* = −41 | GALSTS best −40 (dev. BKV 01) | worst −36 | ERS-GA −30 (11) | SGA −21 (20)`. The deviations (01, 11, 20) are all measured from −41 — internally consistent.
- Table 3, row 6: SGA −21, HGA −23, TS NA, ERS-GA −30, HHGA −38, IMOG −40, GALSTS −40.
- Energy convention: E(s) = −Σ_{i=1}^{n−2} Σ_{j=i+2}^{n} δ_ij x_ij ("non-consecutive hydrophobic monomers occupy adjacent grid points") — same as the definition.
- Lattice: "each vertex of the two dimensional triangular lattice has six neighbors"; Figure 1 is drawn as a hexagon (labels 1–6 at Up, Upper-Right, Upper-Left, Lower-Left, Lower-Right, Down; grid lines at 0°/±30°). *Caveat:* the Section 2.3 prose lists integer offsets (i+1,j),(i+1,j+1),(i−1,j+1),(i−1,j),(i−1,j−1),(i+1,j−1), which is not a hexagon — sloppy text; the figure, the title, and the exactly reproduced triangular-lattice literature values (e.g. TS −70/−50 for seq 7/8) fix the intended lattice as the standard 6-neighbour one.
- Table 2 spells sequence 6 differently: `H2(PH)3PH4PH(P3H)2P4(HP3)2HPH4(PH)3PH2` — expanded with my expander it is the **same** 50-char string as Thachuk S1-6 and the exhibit, so the −41 is for this sequence.

**Fefelova, Lytvynenko & Fefelov 2021, UJIT 3(2)** (`inputs/fefelova_2021/fefelova_2021_ujit_4027.pdf`, sha256 `b18550cd…d057` == README/REPRODUCE.md). pdftotext is unusable (no ToUnicode), so I rendered pages 2–5 myself with pdftoppm and read them:
- p. 31, Table 4 row 6: HHGA −38/−14,10… (best/mean −38/−34,10), IMOG −38/−34,10, GALSTS −40/−37,6, **CLONALG+DE −41/−39,30**. (Reference [2] on the same page is Bouroubi & Boumedine, TJECS 29, 499–513.)
- p. 28, eq. (1): E(S) = −Σ_{i=1}^{n−2} Σ_{j=i+2}^{n} I(N_i,N_j)·h(s_i,s_j), N_i "координати вузла двовимірної трикутної ґратки"; relative move alphabet {LD, LU, F, RU, RD} (5 relative moves ⇒ 6 neighbours).
- p. 29, Figure 1 draws the hexagon through (0,1), (1,1), (1,0), (0,−1), (−1,−1), (−1,0) — **literally the claim's neighbour set**.
- p. 30, Table 2 row 6 (third spelling) `h2(ph)3ph4p(hp3)2hp4(hp3)2hph4(ph)3ph2` → expands to the same 50-char string.

**Thukral et al. 2018** (`inputs/thukral_2018/thukral_2018_PMC6031167.xml`, sha256 `9ef2114b…78a9` == README). Judged from the primary text: Section 3 defines the "triangular" lattice with **eight** moves (1,0),(−1,0),(0,1),(0,−1),(1,1),(−1,1),(−1,−1),(1,−1) — the square lattice plus all four diagonals, a different graph. Table 5 row B6 (sequence == S1-6) lists CMA[47] −41 and OSSGA[40] −41 (secondary citations) and its own −38. This is not a 6-neighbour-triangular table; it neither raises nor lowers the bar. Not used.

**Conclusion on the bar:** best published value for S1-6 on the 6-neighbour 2D triangular lattice present in this folder = **−41** (two independent primary sources, same sequence, same lattice, same energy convention). **−42 < −41 strictly.** Also below every other published number for the cell (GALSTS −40, HHGA/IMOG −38, ERS-GA −30, HGA −23, SGA −21). Whether anything < −41 exists elsewhere is the NOVELTY skeptic's live-search job; nothing in this folder does.

## 4. Provenance claims in REPRODUCE.md vs the saved logs

- `object/exhibit_s1_6_v4.log`: line 2 `HPINIT …tri2_s1_6_a.best loaded: energy -35` (line 1 is `[    0s] seeded energy -35`); improve lines at 8s −38, 14s −39, 19s −40, 295s −41, 714s −42; `FINAL hops=692 hopfail=339 kicks=0 accepted=22 rejected=331 reheats=64 qiter=14091212 qmoves=727729 sregs=2905738 pivots=120048 cranks=5763 best=-42`; params line `HPK=8 … seeded=1` — all **verbatim** as quoted.
- `object/second_run_v4_s1_6_b.log` / `.best.txt` (sha256 `4d9da7f4…917c` == REPRODUCE.md): random-init −25, −42 at 292s, FINAL line verbatim; my checker: VALID, 42 contacts, −42; all 50 residue lines differ from the exhibit (a genuinely different conformation). Corroboration only, as stated.
- `inputs/seqs_expand_check.txt`, `inputs/seq_match_result.txt`: re-generated with the author's `inputs/expand_seqs.py` (needed symlinks to the `data/` layout) — S1-6 MATCH, Fefelova row 6 ==, Thukral B6 ==, ALL_CHECKS PASS. Cross-check only; my own derivation in §2 is primary.
- Engine source (`hpfold_tri4.c`), gates and the seed file live outside this folder and were not verifiable here; they are not needed — validity rests on the deterministic checker.

## 5. Defects found (none affecting the claimed object or the bar)

1. **Missing auxiliary file.** REPRODUCE.md cites `inputs/paper_fig9f_s1_6_drawn.txt` ("Fig. 9(f) decodes to −40"); it is not in the folder (only the fig9i files were shipped), and the author's `decode_figs.py` cannot run from here (it iterates S1-10 first and needs `inputs/seqs/s1_10.txt`). The recorded result (`inputs/paper_figure_decode.txt`: −40 drawn / −40 reversed, MATCH) is consistent with **my own re-derivation** from the saved HTML's PSTricks alttext (50-node component → simple path → 6 directions at 30°+60k° → my checker: 40 contacts, −40 in both chain directions, deterministic on re-run). This side fact only corroborates the paper's GALSTS −40; it is not the claimed object and not the bar. Packaging defect; should be fixed by shipping the file or dropping the citation.
2. Bouroubi-Boumedine Section 2.3 neighbour list is not a hexagon (see §3). A defect of the cited paper, not of the claim; resolved by its Figure 1 and by Fefelova's Figure 1.
3. Thukral 2018's "triangular" lattice has 8 moves (see §3). Correctly flagged by the author in `inputs/published_values.md`; does not affect the bar.

## 6. Verdict

Everything the instruction asks me to check holds: the object exists with the claimed hash; its sequence is
the verbatim Thachuk S1-6 (re-derived from the fetched XML); all steps are unit triangular steps; it is
self-avoiding; it has exactly 42 non-consecutive H-H contacts (energy −42, matching the file and the claim);
−42 is strictly below −41, which I re-derived from both primary bar sources (Bouroubi-Boumedine Table 5 E*;
Fefelova Table 4 CLONALG+DE) on the same sequence and the same 6-neighbour lattice; both checkers agree and
are deterministic across repeated runs. The only missing file is an auxiliary side-evidence artifact whose
content I reproduced with the same result. Under the kit's "fail on any mismatch, missing object or
non-determinism", I read "object" as the claimed conformation and the saved sources it depends on — all
present and consistent — so the defects in §5 are recorded but do not flip the verdict. (A panellist reading
"missing object" as "any file cited anywhere" may override; the substantive verification is above.)

context: headless pi -p
pass: true
