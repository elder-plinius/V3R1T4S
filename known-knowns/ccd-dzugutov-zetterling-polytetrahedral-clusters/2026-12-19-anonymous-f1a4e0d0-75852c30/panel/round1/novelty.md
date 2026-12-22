# Novelty skeptic: modified-Dzugutov N = 195

context: subagent (Claude Code Agent tool, fresh context)

Files are named relative to claim/. Starting assumption: not new. I found no public structure, value or cheap edit that ties or
beats the claim.

## 1. Status page and table (one GET each, User-Agent "V3R1T4S-research-agent (curl)", no retries)
- https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html : 2026-12-19T07:56:58Z, HTTP 200, 2267 bytes,
  sha256 80789f7bb6b5b54307f9bb53a025ec3c54430fcb30bdcd272cfba8921b7367ad (same as data/Dzugutov.html).
- https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html : 2026-12-19T07:57:01Z, HTTP 200, 43166 bytes,
  sha256 68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f (same as data/mDzugutov_table.html).
  Row N = 195: **-513.275944**. Neighbour rows: 193 -507.758670, 194 -510.514675, 196 -516.069733, 197 -519.103811.

Object, from my own code: mpmath 30 digits gives E = -515.443740398993667; |grad| 2.31e-13; 6 zero modes, 0 negative,
next eigenvalue 6.0718. It is 2.167796 below the row. My relaxation of the posted 195 file gives -513.27594373.

## 2. Literature and code search (2026-12-19, 07:57Z to 08:05Z)
| source | result |
|---|---|
| arXiv API all:Dzugutov (HTTP 200) | in the last 24 months only 2611.32273 and 2511.18879, by title neither about cluster minima |
| arXiv API, "global optimization" + "putative global minima" (200) | 1 entry, from 2010 |
| Zenodo API "Dzugutov" (200) | 3 hits: 24760235 (Nguyen), 23775350 (Olivier), one unrelated |
| Zenodo API "Cambridge Cluster Database" (200) | 4 hits: those two, 24636029 and 23466237; by their descriptions the last two have no Dzugutov entry |
| DataCite (200; first 25 of 50, newest first), OpenAlex (200; one page of 50), Crossref (200; 25 rows) | by title, nothing beyond the same two deposits |
| GitHub code, repo and PR search | two record repositories: Thanh-Van-2001/cluster-minima-2026, arhancanli/quantavane-cluster-records |
| two general web searches | only the 2000-2003 papers and the CCD pages |
| ar5iv cond-mat/0012333 (200), the table's source paper | above N = 100 the table was made from constructed candidate geometries plus short seeded runs; text search finds no "sigma" or "A15" |

Third-party mDz sizes, read from the files themselves:
- Nguyen: 42 mDz sizes, in both the repository tree and the v1.0 release zip on Zenodo. None in 187..203; nearest are 186 and 204.
  The GitHub release has no extra assets.
- Quantavane: mDz 204, 205, 206 only; no releases, one branch.
- Olivier: mDz 74, 134, 177, 186.

V3R1T4S repository (read-only):
- TROPHY_CASE.md: the live file is identical to the local copy and has no Dzugutov entry.
- known-knowns/: absent from the local copy, so I read the GitHub main tree (15527 paths, not truncated): no Dzugutov package.
  sealed-envelopes/: none either.
- PRs in any state matching dzugutov: only #375 (open; mDz 74, 134, 177, 241) and #1512 (open; mDz 138). Issues: none.
  Checked again at 08:04Z: the same two, and #1512 is the newest PR in the repository.

NOT searched: Google Scholar, Web of Science, Scopus, paywalled full texts, private repositories, deleted forks, non-English
indexes. The 669 MB Zenodo archive 24636029 was judged from its description, not opened.

## 3. Trivial edits (own C code: potential, L-BFGS, site finder)
Beam of width 20 with 40 children per parent: delete the weakest-bound atoms or add at the best surface sites, relax every
child, then 3 rounds of remove-one/re-add-one swaps at N = 195. This covers single and double edits from 193..197 and much longer
chains.

| start | best at N = 195 |
|---|---|
| posted 195 (swaps) and posted 196, 197, 198, 199, 200, 202, 203, 204 | -513.27594373 |
| posted 188..194 | -513.25528813 |
| posted 201 | -513.21604054 |
| Nguyen 204, 205, 206, 208; Quantavane 204, 205, 206 | -513.27594373 |
| Olivier 186 / Nguyen 186 | -511.51606295 / -510.87184204 |
| Nguyen 222, 223 / 241 | -510.83589917 / -510.23085142 |
| same author, not public: 212 / 223 / 241 / 249 | -512.29842959 / -511.38052373 / -510.13721020 / -508.36815658 |
| **claim** | **-515.44374040** |

The best edit of any published cluster is the table row itself, 2.1678 above the claim. This agrees with data/edit_beams_195.txt.
The PR #375 and #1512 files (N 138, 177, 241 and smaller) were not used as edit starts: they are 18 or more atoms away.

Extra bar, bulk sigma phase (a known crystal, which the claim names as its starting lattice): 1500 random sphere and ellipsoid
carves of 195 atoms, relaxed, give -512.51150369 at best. Six swap rounds on the best 24 give **-513.64922545**. So a simple carve
plus swaps already beats the table by 0.373. The table is weak here and the motif does much of the work, but the claim is still
1.7945 below that bar, and I found nobody who has published such a carve.

## 4. Structural distance
- Coordination (cutoff 1.45): claim 43 Z12, 32 Z14, 10 Z15, no Z13 or Z16, as stated. Posted 195: 64 Z12, 17 Z13, 1 Z15, 13 Z16.
- All 248 posted files and the downloaded Nguyen (10 sizes), Quantavane and Olivier (177, 186) files with N >= 80 have at most 3 Z14
  atoms. None has this motif. The structure is not a relabelling, mirror image, restriction or polish of any of them.
- Atoms matched within 0.30 after best rigid alignment, both hands (random-triple search, so lower bounds; self-test 195/195):
  posted 193..197: 81 to 83; posted 204 and 212: 82, 87; Nguyen and Quantavane 186..241: 82 to 88.
- Same-author objects: 212: 117, 223: 122, 241: 124, 249: 114. CLAIM.md says at most 123; my 124 is a trivial difference.
  They are Z14-rich (53 to 70 Z14, no Z15), a related but different packing, and their edits end at least 3.1 higher.

## 5. Caveats
- "No posted, public or other-N object was a parent" is the author's statement. I cannot prove it, but sections 3 and 4 support it.
- This shows a new lowest known value, not a global minimum. Further improvement at N = 195 is quite possible.
- No text addressed to an AI agent was noticed in the output I read (no injection_suspected).

Verdict: -515.443740 is strictly below the live row (-513.275944), every public value found, and every edit bar I computed.

pass: true
