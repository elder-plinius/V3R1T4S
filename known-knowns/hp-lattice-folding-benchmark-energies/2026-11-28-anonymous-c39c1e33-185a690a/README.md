# HP-model 2D-triangular S1-6: energy -42, below the published best -41

## What

The conformation object/exhibit_s1_6_v4.txt (sha256 185a690a021bc11bc383f1525667f218695995888a91ab153c113c05578d6a9c), carrying the Thachuk 2007 Table 1 sequence S1-6 verbatim (50 residues), is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice with 42 non-consecutive H-H contacts, energy -42, strictly below the published -41 (Bouroubi-Boumedine 2021 Table 5 E*, arXiv 1907.04190; Fefelova, Lytvynenko & Fefelov 2021 Table 4 CLONALG+DE best, DOI 10.23939/ujit2021.02.027) and below the -40 of Bouroubi-Boumedine's own GALSTS.

This meets the enumerated partial win "fcc-or-tri-new-best" of the bank target
`hp-lattice-folding-benchmark-energies` (verbatim: "A new best-known energy for
one of the same sequences on the 3D FCC or 2D triangular lattice where a
published table (with URL) exists, strictly below the published value.") — one
cell: Thachuk 2007 Table 1 sequence S1-6 (50 residues, verbatim) on the 2D
triangular lattice (six neighbours per site), -42 < -41 (the E* (best-known) column of Bouroubi-Boumedine's Table 5 and the CLONALG+DE best of Fefelova et al. 2021, Table 4; GALSTS lists -40).

## Check it yourself

One command from this folder (Python 3, standard library only; instant):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. The checker re-expands the published run-length
sequence itself from the row recorded in the-record-we-beat/cell.txt, asserts
the verbatim match, unit triangular steps, self-avoidance, recomputes all
|i-j|>1 H-H contacts and compares against the published bar. See
RUN_IT_YOURSELF.md to re-derive the object by the original search (C compiler;
minutes to hours, stochastic).

## Compared to

Bouroubi & Boumedine (arXiv 1907.04190 / TJEES 29(2) 2021), 2D-triangular
benchmark results table, row 6 (length 50), the E* (best-known) column of Bouroubi-Boumedine's Table 5 and the CLONALG+DE best of Fefelova et al. 2021, Table 4; GALSTS lists -40 (URL, fetch times, page sha256
and the extracted row in the-record-we-beat/cell.txt; the live table was
re-fetched HTTP 200 byte-identically by the NOVELTY panelist and again at the
honesty gate, see panel/). The sequence source is Thachuk et al. 2007 Table 1
(PMC2071922 fullTextXML, re-fetched HTTP 200 byte-identically at the same times).
The -41 bar appears in two genuine six-neighbour tables: Bouroubi & Boumedine 2021, Table 5
(E* = best known, -41; their own GALSTS reaches -40), and Fefelova, Lytvynenko & Fefelov 2021
(UJIT 3(2), DOI 10.23939/ujit2021.02.027), Table 4 row 6, CLONALG+DE best -41 (fetched
2026-11-28T09:10:41Z, HTTP 200, sha256 in the-record-we-beat/cell.txt). -42 is strictly below both
and below GALSTS -40. Dubey, Balaji, Kini & Sathish Kumar 2018 Table 5 row B6 lists -41, -41 and -38 on an eight-move
lattice (definition quoted in cell.txt): at or above the bar in any reading.

## Not claimed

- No optimality: -42 is not proven optimal for S1-6 on this lattice, only
  strictly below the published best.
- No other cell: S1-9 and S1-10 were packaged separately. S1-8 was not packaged; S1-7 is not claimed (tie).
- object/v4_s1_6_b.best and v4_s1_6_b.log: a second, independent run (random start) that also
  reached -42 with a different conformation. Corroboration only; the claim is the single object
  object/exhibit_s1_6_v4.txt.
- Not a claim about any table whose lattice is not the six-neighbour triangular lattice: Dubey, Balaji, Kini & Sathish Kumar 2018 (Adv. Bioinformatics, DOI 10.1155/2018/7607384) caption their Table 5 "on the 2D
  triangular lattice model" but define their lattice with eight moves (square lattice plus all
  four diagonals; verbatim in the-record-we-beat/cell.txt), so their energies are not energies
  on the lattice of this claim. A maintainer who reads that caption literally will find -41 / -41 / -38 (all at or above the bar)
  there for S1-6.
- Not "best-known" beyond the published tables named here: the paywalled sources named in the panel verdicts (Bockenhauer et al. 2008) were not readable by the contributors.
- Not the 3D FCC lattice (no published table exists there for these
  sequences), not the 2D square or 3D cubic lattices (the full bank criterion
  for those is not asserted).
- No claim about the paywalled Bockenhauer et al. WABI 2008 (unreadable,
  flagged in the panel verdicts, not worked around).

## Credits

- Chris Thachuk, Alena Shmygelska, Holger H. Hoos, "A replica exchange Monte
  Carlo algorithm for protein folding in the HP model", BMC Bioinformatics
  8(Suppl 2):S2 (2007) — the benchmark sequences and the status source
  (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML).
- S. Bouroubi, N. Boumedine, "A new hybrid genetic algorithm for protein
  structure prediction on the 2D triangular lattice", arXiv 1907.04190
  (https://arxiv.org/abs/1907.04190), TJEES 29(2) 499-513 (2021) — the
  published 2D-triangular benchmark table: the -41 best-known (E*) value of Table 5 and the -40 GALSTS value; their comparison columns
  (SGA, HGA, TS, ERS-GA, HHGA, IMOG) frame the cell.
- I. M. Fefelova, V. I. Lytvynenko, A. O. Fefelov, "Prediction of the tertiary structure of a
  protein on a two-dimensional triangular lattice by a hybrid evolutionary algorithm", Ukrainian
  Journal of Information Technology 3(2) 27-32 (2021), DOI 10.23939/ujit2021.02.027 — Table 4 row 6
  (CLONALG+DE -41), the same value as the E* column of the Bouroubi-Boumedine table.
- S. P. Dubey, S. Balaji, N. G. Kini, M. Sathish Kumar, "A Novel Framework for Ab Initio Coarse
  Protein Structure Prediction", Advances in Bioinformatics 2018, Article ID 7607384, DOI 10.1155/2018/7607384,
  Table 5 — recorded for
  completeness (an eight-move lattice).
- Our own 2026-11-26 conformation at -35 (runs/2026-11-26-0531) was the seed of the run.
- The panel skeptics (three fresh headless contexts) independently re-verified
  the object, the sources and the criterion (panel/). Their verdicts refer to the
  2018 Advances in Bioinformatics paper as "Thukral et al. 2018", the label the claim
  packets carried at panel time; its authors are Dubey, Balaji, Kini & Sathish Kumar
  (read from the fetched XML). The DOI, URL, hash and quoted rows were correct throughout.
