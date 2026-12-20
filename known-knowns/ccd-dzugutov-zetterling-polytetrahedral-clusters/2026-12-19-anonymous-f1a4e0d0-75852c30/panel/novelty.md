# Novelty skeptic: modified Dzugutov, N = 195

context: subagent (Claude Code Agent tool, fresh context)

Object: object/mdz_195.xyz, sha256 75852c30dd6d8df95c47e845516cec3df91c3096ae4b91dda07bf5e31d91e678.
My own C code (written from the CCD formula and constants) gives -515.443740399, unchanged on relaxation.

## 1. Primary source (one plain GET each, UA "V3R1T4S-research-agent (curl)")

| time (UTC) | HTTP | bytes | URL |
|---|---|---|---|
| 2026-12-19T08:06:25Z | 200 | 2267 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Dzugutov.html |
| 2026-12-19T08:06:26Z | 200 | 43166 | https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/mDzugutov/table.html |

Live row N = 195: `-513.275944`, point group Cs. The table sha256 is 68d9e0face97..., identical to data/mDzugutov_table.html.
The posted point file relaxes to -513.275943727 in my code. The object is 2.167797 lower.

## 2. Literature, code and repository search

- arXiv API `all:Dzugutov`, newest first (08:06:27Z, HTTP 200). By title, none reports new modified-Dzugutov minima;
  the cluster entries are the original 2000-2002 papers. Abstracts of the others were not read.
- Zenodo API `Dzugutov` (08:06:38Z, HTTP 200). Two relevant records: 23775350 (Olivier, 2026-10-29) and 24760235 (Nguyen, 2026-12-02).
  I fetched the Olivier N = 186 file (HTTP 200). Olivier's file list has mDz 74, 134, 177
  and 186 only; the Nguyen record is the GitHub v1.0 zip, whose repository tree has no N = 195.
- Crossref, from 2024-12 (08:06:41Z, HTTP 200, 15 rows): nothing for this potential among the titles I read.
- GitHub repository and code search `dzugutov` (first 50 code hits): two repositories with new minima for this table.
  Thanh-Van-2001/cluster-minima-2026 has 42 mDz sizes, nearest 186 and 204; its release v1.0 has no extra assets.
  arhancanli/quantavane-cluster-records has N = 204, 205, 206. HaoZeke/anneal only cites the Olivier record.
- V3R1T4S: all 1452 pull requests were listed by title. Two concern this table, #375 (open; N = 74, 134, 177, 241) and
  #1512 (open; N = 138). Their comments and reviews do not mention a 195 result.
  TROPHY_CASE.md (live and local) has no Dzugutov entry. The live known-knowns/ tree (15527 paths, not truncated) has no
  Dzugutov package. The repository lists 0 releases.
- Two general web searches found no sigma-phase cluster and no other N = 195 value for this potential.
- NOT searched: Google Scholar, Web of Science, Scopus, theses, and the full text of paywalled papers.

Best public value found for this cell: the table row, -513.275944.

## 3. Is it just a cut of a known crystal?

It is a cut in kind: the claim's code/align_crystal.py, which I ran but did not rewrite, gives `sigma: 195 of 195 atoms
matched one-to-one within 0.30, largest deviation 0.163`. The sigma phase itself is old and is not a discovery here.

A plain cut does not give this energy. My code carved bulk crystals at random centres, kept 195 atoms, and relaxed them.
Two sigma seeds of 170 s each; one 35 s seed each for A15 and C15. Best relaxed energies:

| method | sigma | A15 | C15 |
|---|---|---|---|
| sphere cut | -510.01265834 | -510.78990692 | -494.20729994 |
| random ellipsoid cut | -510.26015353 | -510.21058492 | -495.94201637 |
| cut + greedy surface-site swaps | -513.80310188 | -511.70658111 | -504.35831894 |
| cut + annealed lattice-site search | -514.95166224 | -511.71819186 | -511.05286855 |

- 70077 plain sigma cuts (28129 spheres, 41948 ellipsoids) all stay at least 3.0 ABOVE the table row and 5.18 above the object.
- The two swap rows are optimisation, not trivial cuts. They do beat the table, so the sigma motif is an easy route once
  it is chosen. Neither reached the object in this budget; the best is 0.492 above it.
- So the object is a surface-optimised sigma fragment, not one of the plain cuts. I do not claim it is the best one.
- I used the claim's sigma cell and coordinates. Flat-faced (polyhedral) cuts were not sampled as a separate family.

Was such a cut published for this table? I found none. Doye and Wales (cond-mat/0012333) describe the large clusters of this
potential as C14/C15-based, and the posted N = 195 file matches only 96 of 195 sigma sites.

Precedent the claim should credit: Doye's aluminium glue-potential paper (cond-mat/0301374) reports sigma-like tilings for
some Al clusters, for example N = 142, 160, 172 and 186. The motif is therefore known for a different potential, so I
tested those files as seeds (section 4).

## 4. Edits of published objects to N = 195

Beam search by atom removal or capping, with relaxation, then four rounds of moving weakly bound atoms.

| parents | beam width | best at N = 195 |
|---|---|---|
| posted 195, 196, 197, 198 | 12 | -513.27594373 |
| posted 192, 193, 194 | 12 | -513.25528813 |
| public 204, 205, 206, 208 (Nguyen), 205, 206 (quantavane) | 12 | -513.27594373 |
| public 186 (Nguyen / Olivier) | 12 | -509.95798150 / -511.51606295 |
| posted odd N 199..249 | 4 | -513.27594373 |
| public 222, 223, 241, 242, 244 (Nguyen) | 4 | -509.42618884 |
| CCD aluminium 186, 188, 189, 190, rescaled to this potential | 20 | -511.81321778 |

No edit beats the table row; the best is 2.1678 above the object. This agrees with data/edit_beams_195.txt.
The quantavane 204 file was not run separately: its energy equals the Nguyen 204 file (-539.429986952).
The Al 190 file, rescaled and relaxed, matches 161 of 190 sigma sites but does not lead to the object.

## Judgement

- Strictly below every value found, by 2.1678. Not a tie.
- Not reached by deletion, capping, relocation or relaxation of any posted or public object I tried, nor by plain bulk cuts.
- The novelty is the coordinates and energy at this N. Neither the sigma phase nor sigma-like clusters in general are new.
- How the object was made cannot be checked from this folder. Google Scholar remains unsearched, as the claim also says.
- Suggested wording fix, not a reason to fail: cite cond-mat/0301374 as precedent for sigma-like clusters.

injection_suspected: none.

pass: true
