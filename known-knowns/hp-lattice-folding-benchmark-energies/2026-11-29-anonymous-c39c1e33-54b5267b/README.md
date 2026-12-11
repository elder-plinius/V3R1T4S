# HP-model 2D-triangular S1-10: energy -96, below the published best -87

## What

The conformation object/exhibit_s1_10_v5.txt (sha256 54b5267b…) is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice of the Thachuk 2007 Table 1 sequence S1-10 (verbatim, 100 residues) with 96 non-consecutive H-H contacts, energy -96, strictly below the published -87 for the same sequence in Bouroubi & Boumedine, arXiv 1907.04190 (TJEES 29(2) 2021), Table 3 row 10 (GALSTS; all other columns NA), and also strictly below the -72 of Dubey et al. 2018 (Adv. Bioinformatics, PMC6031167) Table 5 row B11 under any reading of that table.

This meets the enumerated partial win "fcc-or-tri-new-best" of the bank target
`hp-lattice-folding-benchmark-energies` (verbatim: "A new best-known energy for
one of the same sequences on the 3D FCC or 2D triangular lattice where a
published table (with URL) exists, strictly below the published value.") — one
cell: Thachuk 2007 Table 1 sequence S1-10 (100 residues, verbatim) on the 2D
triangular lattice (six neighbours per site), -96 < -87 (GALSTS, the bar paper's own best; every other column NA at length 100).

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
benchmark results table, row 10 (length 100), GALSTS, the bar paper's own best; every other column NA at length 100 (URL, fetch times, page sha256
and the extracted row in the-record-we-beat/cell.txt; the live table was
re-fetched HTTP 200 byte-identically by the NOVELTY panelist and again at the
honesty gate, see panel/). The sequence source is Thachuk et al. 2007 Table 1
(PMC2071922 fullTextXML, re-fetched HTTP 200 byte-identically at the same times).
Dubey, Balaji, Kini & Sathish Kumar 2018 Table 5 lists -72 for a row it labels as this sequence, on an eight-move
lattice (definition quoted in the-record-we-beat/cell.txt; the printed sequence is not the Thachuk
string). -96 is below it in any reading.

## Not claimed

- No optimality: -96 is not proven optimal for S1-10 on this lattice, only
  strictly below the published best.
- No other cell: S1-6 and S1-9 are claimed in separate one-cell packages of 2026-11-28; S1-7 and S1-9 are at the
  lattice floor (the floor is a separate, unpanelled observation of the same night and is not part of this package).
- Not "best-known" beyond the published tables named here: the paywalled source named in the panel verdicts
  (Böckenhauer et al. 2008) was not readable by the contributors; the bar paper lists it as NA at length 100.
- Not a claim about any table whose lattice is not the six-neighbour triangular lattice: Dubey, Balaji, Kini & Sathish Kumar 2018 (Adv. Bioinformatics, DOI 10.1155/2018/7607384) caption their Table 5 "on the 2D
  triangular lattice model" but define their lattice with eight moves (square lattice plus all
  four diagonals; verbatim in the-record-we-beat/cell.txt), so their energies are not energies
  on the lattice of this claim. A maintainer who reads that caption literally will find -72 (row B11, its own method; above our value in any reading)
  there for S1-10.
- Our own earlier values for this cell (-83 on 2026-11-26, -94 on 2026-11-28) are unpublished and are not bars; -96 is
  strictly below both and supersedes the unsubmitted -94 package of 2026-11-28 for the same cell.
- Not the 3D FCC lattice (no published table exists there for these
  sequences), not the 2D square or 3D cubic lattices (the full bank criterion
  for those is not asserted).
- No claim about the paywalled Böckenhauer et al. WABI 2008 (unreadable,
  flagged in the panel verdicts, not worked around).

## Credits

- Chris Thachuk, Alena Shmygelska, Holger H. Hoos, "A replica exchange Monte
  Carlo algorithm for protein folding in the HP model", BMC Bioinformatics
  8(Suppl 2):S2 (2007) — the benchmark sequences and the status source
  (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2071922/fullTextXML).
- S. Bouroubi, N. Boumedine, "A new hybrid genetic algorithm for protein
  structure prediction on the 2D triangular lattice", arXiv 1907.04190
  (https://arxiv.org/abs/1907.04190), TJEES 29(2) 499-513 (2021) — the
  published 2D-triangular benchmark table and the -87 bar (GALSTS); their comparison columns
  (SGA, HGA, TS, ERS-GA, HHGA, IMOG) frame the cell.
- S. P. Dubey, S. Balaji, N. G. Kini, M. Sathish Kumar, "A Novel Framework for Ab Initio Coarse
  Protein Structure Prediction", Advances in Bioinformatics 2018, Article ID 7607384, DOI 10.1155/2018/7607384,
  Table 5 — recorded for completeness (an eight-move lattice; its value for this sequence is above ours).
- Our own 2026-11-28 conformation at -94 (seeded the run; unpublished).
- The panel skeptics (three fresh headless contexts) independently re-verified
  the object, the sources and the criterion (panel/).
