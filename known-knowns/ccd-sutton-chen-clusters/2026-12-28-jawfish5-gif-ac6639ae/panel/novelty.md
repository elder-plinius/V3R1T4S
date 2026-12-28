# Skeptic: NOVELTY
context: written by a fresh, isolated subagent skeptic acting independently of the authors and of the other reviewers
date: 2026-12-28

This report was written by a fresh, isolated subagent skeptic, not the same session, not role-play and not a single shared context.

Scope: partial win p2 of \`ccd-sutton-chen-clusters\`, a data-integrity audit of the posted Cambridge Cluster Database (CCD) Sutton-Chen point files. The two energy-reproduction failures are \`9-6/points/23\` and block 1 of \`10-8/points/21\`; \`10-8/points/12\` is an additional format defect only. No new minimum is claimed.

## Competing V3R1T4S claims

- The upstream \`elder-plinius/V3R1T4S\` main branch was at \`f74d96a764569e8c1b6c59984784c593bca07cc4\`, identical to the local checkout. Excluding this submission, I scanned the file names and contents of \`known-knowns/\`, \`sealed-envelopes/\` and \`TROPHY_CASE.md\`: 11287 files. None mentions Sutton, \`ccd-sutton-chen\`, the CCD Sutton-Chen paths, or the distinctive energies of these cells. The matches for "9-6" were incidental byte sequences in compressed or binary files of unrelated families. \`sealed-envelopes/\` contains only \`vesuvius-first-letters-unread\` and \`bouchaudy-cipher-machines\`. KNOWN.
- The cached list of 1565 pull requests (613 open, 952 closed; latest update 2026-12-28 10:41 MT) was searched by title and body. "sutton", "ccd-sutton" and "Sutton-Chen" gave no matches. The 7 literal matches for "9-6" were substrings of unrelated constant-weight code parameters and a page range or DOI. KNOWN.
- Live GitHub search of issues and pull requests in \`elder-plinius/V3R1T4S\` on 2026-12-28 returned HTTP 200 and zero results for each of "sutton", "ccd-sutton" and "Sutton-Chen". The live search for the unquoted query "9-6" returned 326 loosely matched results; the first page contained unrelated problems, and the cached titles and bodies above contain no matching Sutton-Chen claim. KNOWN.
- The live list of the 100 most recently updated pull requests (open and closed) covered all changes since the cache. Only two were new or changed: #1629, the unrelated Kob-Andersen crystal claim, and #1612, a constant-weight code claim. Neither concerns Sutton-Chen. KNOWN.
- Existing CCD integrity reports concern other databases: binary Lennard-Jones (PR #799), cobalt (PR #484), Thomson and Riesz data, and Lennard-Jones and Morse files (PRs #333 and #376). None reports the Sutton-Chen files audited here. KNOWN.

## CCD pages and literature

- The status page https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC.html (HTTP 200, 2026-12-28 16:35:38 MT) links the three tables and says points files for each minimum are accessible from them. It invites improvements but lists no errata. The potential page https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/potential.html and the database index https://www-wales.ch.cam.ac.uk/CCD.html also contain no notice about these files. The three table pages describe each points file as one structure in Cartesian coordinates, beginning with a line of potential parameters; none flags any of the three entries. KNOWN.
- The Oxford copies https://doye.chem.ox.ac.uk/jon/structures/SC/, https://doye.chem.ox.ac.uk/jon/structures/SC.html and their 9-6 and 10-8 tables returned HTTP 200. The two Oxford tables are byte-identical to the Cambridge tables. The three individual point files at the corresponding Oxford paths returned HTTP 404, so the Oxford copy provides no corrected version of them. KNOWN.
- The mirror http://www.junlilab.org/database/SC.html (HTTP 200; last modified November 2018) repeats the database description and gives no correction notice. Its section headed as the 10-8 table repeats the 9-6 values, which is unrelated to reporting the three point-file defects. KNOWN.
- Doye and Wales, New J. Chem. 22, 733 (1998), https://arxiv.org/abs/cond-mat/9711038, publish the energies -5191.4317 for 9-6 N = 23 and -5439.9207 for 10-8 N = 21 and point to the downloadable database. The paper does not describe these point-file defects. The Crossref record for DOI 10.1039/a709249k lists no update, erratum or related correction. KNOWN.
- Lopez-Castro, Ortiz-Chi and Merino, GrowPAL, J. Chem. Theory Comput. 20, 4939 (2024), https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11171261/fullTextXML, benchmark all three Sutton-Chen variants for N = 5..80 against the CCD. Their reported discrepancies are new lower minima for 12-6 N = 68 and 10-8 N = 58 and the failure of their algorithm to find the 10-8 N = 60 minimum. These are different cells and different observations; the paper does not report the three file defects. KNOWN.
- Web searches for database errors, errata, the exact energies and the individual file paths found no prior report. The search also returned Shao, Liu and Cai, J. Chem. Theory Comput. 1, 762 (2005), on silver clusters with Gupta and Sutton-Chen potentials; only search-result material for that paper was seen. KNOWN.
- Recent literature: an arXiv query for "Sutton-Chen" returned 12 records, only one since December 2024 (https://arxiv.org/abs/2511.20506, interatomic potentials, no mention of these files in its abstract). A Europe PMC query for Sutton-Chen clusters since 2024-12-28 returned four records, mostly on alloys and supported particles; their titles do not indicate a CCD audit, and their full texts were not read. A Europe PMC search combining Sutton-Chen, the Cambridge Cluster Database and terms for errors returned no records. KNOWN.
- Code: a GitHub-wide search for Sutton-Chen cluster issues and pull requests returned 11 items. They reproduce or benchmark other CCD cells, such as 12-6 N = 75 and 79 in ZJUVAI/math-witness, or add and run Sutton-Chen potentials in HaoZeke/anneal and rgpot. Their descriptions do not report these defects. I read the source release asset \`anneal-0.16.0.tar.gz\` from https://github.com/HaoZeke/anneal/releases (2615 files, 44 mentioning Sutton) and found none of these three file paths, none of the distinctive energies, and no nearby description of malformed Sutton-Chen files. KNOWN.

## Live files are still defective

Each URL was fetched once with a plain request. All seven files below are byte-identical to the copies stored in \`baselines/\`. The three defective point files and the comparison file were last modified on 2024-07-25.

| URL | fetched | HTTP | sha256 |
|---|---|---|---|
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/table.9-6.html | 2026-12-28 16:35:39 MT | 200 | \`4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138\` |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/table.10-8.html | 2026-12-28 16:35:39 MT | 200 | \`d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952\` |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/12-6/table.12-6.html | 2026-12-28 16:36:13 MT | 200 | \`d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f\` |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/9-6/points/23 | 2026-12-28 16:35:40 MT | 200 | \`d2b39913259cd9be1c01bf0bdce51d2ac99e85ee0df6941d8332acda493f328f\` |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/points/23 | 2026-12-28 16:35:41 MT | 200 | \`d2b39913259cd9be1c01bf0bdce51d2ac99e85ee0df6941d8332acda493f328f\` |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/points/21 | 2026-12-28 16:35:41 MT | 200 | \`addae4f53ad3a3f83d412f466fc631295cbfa49e384e0920ae21ddae2a990f5f\` |
| https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC/10-8/points/12 | 2026-12-28 16:35:42 MT | 200 | \`416ff3fb0878b508f536516adcd1cfab745713940b52051cbaefe130c7a0e089\` |

My own direct energy calculation used the parameters of the variant directory: 9-6 with n = 9, m = 6, c = 39.432, and 10-8 with n = 10, m = 8, c = 34.408, as given on the CCD potential page.

| file | live table energy | live file contents and computed energy |
|---|---|---|
| 9-6/points/23 | -5191.4317 | Byte-identical to 10-8/points/23; its header gives the 10-8 parameters. Under 9-6 its energy is -5186.939496. Under 10-8 it is -5990.738819, reproducing the 10-8 N = 23 table value -5990.7388. |
| 10-8/points/21 | -5439.9207 | Eight blocks of 22 lines. Block 1 has header n = 0, m = 0 and energy -5274.698414 under 10-8. Blocks 5 through 8 are within 1e-4 of the table value; block 8 gives -5439.920748. |
| 10-8/points/12 | -3005.9274 | Two blocks of 13 lines. Block 1 has header n = 0, m = 0; block 2 has the correct header and coordinates differing only at the level of 4.2e-11. Both give -3005.927418 under 10-8, so this is a format defect only. |

NUMERICAL.

## What is and is not new

- The tabulated energies themselves are long published by Doye and Wales (1998). The contribution assessed here is the documentation of these specific discrepancies between the posted point files and those energies. I found no earlier report or correction of them.
- The defect in \`10-8/points/21\` depends on reading the first block, as a reader expecting the documented single-structure format would. The same file contains the tabulated minimum in its later blocks.
- This is not a new minimum and does not improve any Sutton-Chen cluster energy.
- Limitations: the search was time-bounded and covered indexed web results, the sources named above, and one recent software release. Unindexed documents, paywalled full texts and other code repositories could contain an earlier mention. Sealed commitments cannot reveal their contents, and PR comments were not exhaustively searched.

verdict: SURVIVES for p2; no prior V3R1T4S claim, CCD notice or publication reporting these three Sutton-Chen point-file defects was found, and all three defects remain in the live CCD files.
erratum (editor, 2026-12-28): the reference above to blocks 5-8 should read blocks 6-8; block 5 differs by +0.000730 (see object/sc_p2_audit.csv). The verdict is unaffected.
pass: true
