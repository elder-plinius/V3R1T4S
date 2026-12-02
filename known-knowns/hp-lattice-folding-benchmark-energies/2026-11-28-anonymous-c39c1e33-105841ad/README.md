# HP-model 2D-triangular S1-9: energy -101, below the published best -98

## What

The conformation `object/exhibit_s1_9_v4.txt` (sha256 105841ad…a768d17; seq = Thachuk 2007 Table 1 S1-9 verbatim, 85 residues) is a valid self-avoiding conformation on the 6-neighbour 2D triangular lattice with 101 non-consecutive H-H contacts, energy -101, strictly below the only published 6-neighbour 2D-triangular value for S1-9, -98 (Bouroubi & Boumedine 2021, arXiv 1907.04190 / TJEES 29(2), Table 3 row 9, GALSTS; all other columns NA).

This meets the enumerated partial win "fcc-or-tri-new-best" of the bank target
`hp-lattice-folding-benchmark-energies` (verbatim: "A new best-known energy for
one of the same sequences on the 3D FCC or 2D triangular lattice where a
published table (with URL) exists, strictly below the published value.") — one
cell: Thachuk 2007 Table 1 sequence S1-9 (85 residues, verbatim) on the 2D
triangular lattice (six neighbours per site), -101 < -98 (GALSTS, the bar paper's own best; every other column NA at length 85).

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
benchmark results table, row 9 (length 85), GALSTS, the bar paper's own best; every other column NA at length 85 (URL, fetch times, page sha256
and the extracted row in the-record-we-beat/cell.txt; the live table was
re-fetched HTTP 200 byte-identically by the NOVELTY panelist and again at the
honesty gate, see panel/). The sequence source is Thachuk et al. 2007 Table 1
(PMC2071922 fullTextXML, re-fetched HTTP 200 byte-identically at the same times).
A second published table names this sequence under a "2D triangular lattice" caption: Dubey, Balaji, Kini & Sathish Kumar 2018, Table 5, row B9, -115 in the paper's own column. That paper defines its lattice with
eight moves (square lattice plus all four diagonals; the verbatim definition is in
the-record-we-beat/cell.txt), so its values are not energies on the six-neighbour lattice of this
claim; moreover its printed B9 sequence expands to 84 residues and is not the Thachuk S1-9 string.
The panel skeptics (panel/novelty.md, panel/criterion.md) examined this and passed the claim; a
maintainer may judge differently, which is why it is stated here rather than hidden.

## Not claimed

- No optimality: -101 is not proven optimal for S1-9 on this lattice, only
  strictly below the published best.
- No other cell: S1-6 and S1-10 were packaged separately. S1-8 was not packaged;
  S1-7 is not claimed (our -71 ties the bar paper's own Figure 9(g) conformation and the -71 of
  Fefelova et al. 2021).
- Not a claim about any table whose lattice is not the six-neighbour triangular lattice: Dubey, Balaji, Kini & Sathish Kumar 2018 (Adv. Bioinformatics, DOI 10.1155/2018/7607384) caption their Table 5 "on the 2D
  triangular lattice model" but define their lattice with eight moves (square lattice plus all
  four diagonals; verbatim in the-record-we-beat/cell.txt), so their energies are not energies
  on the lattice of this claim. A maintainer who reads that caption literally will find -115 (row B9, its own method)
  there for S1-9.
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
  published 2D-triangular benchmark table and the -98 bar (GALSTS); their comparison columns
  (SGA, HGA, TS, ERS-GA, HHGA, IMOG) frame the cell.
- Fefelova, Lytvynenko, Fefelov 2021 (Ukrainian J. Inf. Technology 3(2), DOI 10.23939/ujit2021.02.027) and
  Dubey, Balaji, Kini & Sathish Kumar 2018 (Advances in Bioinformatics, DOI 10.1155/2018/7607384) — two further published
  tables checked for this cell (neither gives a six-neighbour triangular-lattice value for S1-9).
- Our own earlier conformation at -99 (packaged 2026-11-27, runs/2026-11-27-0354) was the seed of
  the run that found this object.
- The panel skeptics (three fresh headless contexts) independently re-verified
  the object, the sources and the criterion (panel/). Their verdicts refer to the
  2018 Advances in Bioinformatics paper as "Thukral et al. 2018", the label the claim
  packets carried at panel time; its authors are Dubey, Balaji, Kini & Sathish Kumar
  (read from the fetched XML). The DOI, URL, hash and quoted rows were correct throughout.
