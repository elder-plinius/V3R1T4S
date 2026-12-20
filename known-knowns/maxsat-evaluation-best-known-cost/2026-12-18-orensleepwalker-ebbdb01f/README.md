# MaxSAT Evaluation: 3 large-graph-community-detection instances below their best known cost

## What
For each of the three large-graph-community-detection instances 38a78b87e53c46614f478b00dd29f205, 55c6173815781ffbb5a668ae3d5d5ae2 and c11072a5d2c67cb65c5c3abade10277f (meta.db unchanged at 2026-12-17T23:18Z; disqualified 'no', optimal_cost 'unknown', best_known_cost 81439, 49131, 53010), the object in claim/object/ is a complete assignment to the GBD-hash-verified standardised WCNF that satisfies every hard clause, with cost 79608, 48172 and 52331. Each cost is strictly below best_known_cost and below every public cost found (80130, 48829, 52467). Unread: BigData 2018 (no open file) and Computing 2020 (paywalled; a different model according to its abstract).

These are the 3 open instances of the family large-graph-community-detection in the MaxSAT Evaluation's metadata. Each file asks for a smallest independent dominating set: pick as few vertices as possible so that no two picked vertices are adjacent and every vertex is picked or next to a picked one. The cost is the number of picked vertices. The graphs are the SNAP networks com-youtube, com-amazon and com-dblp, cut down to the edges that lie in a triangle (one of our reviewers matched the vertex count, edge count and degree sequence exactly). Every row stands on its own and can be accepted or rejected alone.

| instance (GBD hash) | graph (MSE file name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| 38a78b87e53c46614f478b00dd29f205 | YOUTUBE | 81,439 | 80,130 | **79,608** | 0.6514% |
| 55c6173815781ffbb5a668ae3d5d5ae2 | AMAZON | 49,131 | 48,829 | **48,172** | 1.3455% |
| c11072a5d2c67cb65c5c3abade10277f | DBLP | 53,010 | 52,467 | **52,331** | 0.2592% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 25 MB of instance files, which are not redistributed here. Each file has 1.7 to 3.1 million hard clauses; allow some minutes per row on a laptop.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2026-12-14T20:00:58Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. All 3 rows have optimal_cost 'unknown' and are not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; anything about community detection beyond the cost of the given file; any search method as new.
Known gaps: not read (no open copy found): the instance authors' IEEE BigData 2018 paper (doi 10.1109/BigData.2018.8621868; its HAL record hal-01994552 has no file), and Jabbour et al., Computing 2020 (paywalled; it is cited in the MSE 2020 benchmark description, and its abstract describes a different model). We did read the open AINA 2018 paper in the same series (HAL hal-03700076) and the Jabbour HDR thesis (HAL tel-04284476): they report F1, NMI and modularity only, with no per-file costs.

## Disclosures
- Bundling: the kit prefers one table cell per claim. This claim holds 3 cells of one family; each can be accepted or rejected alone. Earlier merged claims in this repository did the same (pull requests 868, 1081, 1229).
- RELAY (github.com/Abrar2652/RELAY) also lists cost 0 for 3 of these instances (38a78b87e5, 55c6173815, c11072a5d2), in some runs. They are failed or misparsed runs, not answers: cost 0 is impossible because a hard clause would already be broken (how-we-built-it/code/zero.py; its output for all 3 files is how-we-built-it/zero_check.txt).
- Compared with: MSE results 2017-2026 and best-cost lists, RELAY, SATLC, SGAT-MS, maxrr, and the solver logs in github.com/jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT and CheungYuyam/SCOPE-MaxSAT, and the costs in teemukoukkari/distributed-core-boosting commit 0ba1672 (2026-12-15).
- Our review (three fresh reviewers, panel/) also found that the claim text names only one unread paper; the second, Computing 2020, is now named under Not claimed.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark description: the instance authors' page in the MSE 2020 proceedings (S. Jabbour and co-authors); graphs from SNAP (https://snap.stanford.edu/data/).
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Antigravity (search), Claude Code (lead agent: checks, search on two rows, claim), and three fresh reviewer subagents.
