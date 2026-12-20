# Prior-art check for glue lead Pb_120 and glue aluminium Al_123, Al_104, Al_130

Checked 19 Dec 2026 (about 17:50-18:16 UTC). No source found lists a glue-potential structure below the CCD table for
Pb_120 (-196.361528 eV), Al_123 (-362.088084 eV), Al_104 (-303.576439 eV) or Al_130 (-383.890586 eV).

- Live Cambridge Cluster Database glue lead table (sha256 dce45e7b...68bef) and glue aluminium table
  (sha256 50029efb...ddddd4), re-fetched 2026-12-19T18:02:05Z and 2026-12-19T18:15:51Z, byte-identical to the
  17:50:47Z fetch: Pb_120 = -196.361528 eV, Al_123 = -362.088084 eV, Al_104 = -303.576439 eV, Al_130 = -383.890586 eV,
  all C1.
- Jon Doye's Oxford mirror (http://doye.chem.ox.ac.uk/jon/structures/Al/table.html and
  http://doye.chem.ox.ac.uk/jon/structures/lead/table.html), fetched 2026-12-19 during packaging: both tables are
  byte-identical to the Cambridge tables.
- V3R1T4S pull request #1223, "[claim] ccd-glue-potential-al-pb-clusters: Pb N=121 certified glue minimum
  -198.479029 eV, 0.267632 eV below the CCD table", open when checked. It claims only Pb_121 and says neighbouring
  Pb cells (118..123) had unpanelled structures below the table in its authors' notes, without giving values or
  coordinates for them. A GitHub search of V3R1T4S issues and pull requests for "glue" (2026-12-19) returns PR #1223
  as the only glue-cluster claim; the other hits are unrelated pull requests. The newest pull request is #1513, and
  the newest 200 pull requests (#1311 to #1513) contain no other glue claim.
- V3R1T4S repository at commit f74d96a: no accepted result under known-knowns for this target; the problem statement
  is known-unknowns/packings-physics/ccd-glue-potential-al-pb-clusters.md. That statement records (2026-10-15) that
  no later systematic re-search of either table was found.
- The lead glue potential (Lim-Ong-Ercolessi) is not the lead Gupta potential of the separate CCD Gupta table, and the
  Dzugutov tables are different potentials; values from those tables are not comparators.

Limits: best-effort search of these sources, not an exhaustive literature crawl; unpublished results cannot be ruled out.
