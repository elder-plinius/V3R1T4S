# Novelty review: 3 large-graph-community-detection instances below best known cost
context: fresh subagent started for this claim only

Role: NOVELTY. I read only claim/ (read-only) and public sources. Scratch work is in panel/work-novelty/.

## 1. Status source (fetched once, no retries)

- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Time: 2026-12-17T23:18:37Z to 23:18:42Z (UTC), HTTP 200, 13,120,574 bytes.
- sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. This is byte-identical to claim/data/meta.db (cmp), so the board has not moved since the claim's fetch (2026-12-14T20:00:58Z).
- I loaded it into sqlite and found these rows (family large-graph-community-detection, submitted 2019 by said-jabbour, disqualified 'no', optimal_cost 'unknown'):
  - 38a78b87e53c46614f478b00dd29f205 (YOUTUBE.wcnf.gz): best_known_cost 81439
  - 55c6173815781ffbb5a668ae3d5d5ae2 (AMAZON.wcnf.gz): best_known_cost 49131
  - c11072a5d2c67cb65c5c3abade10277f (DBLP.wcnf.gz): best_known_cost 53010
  
  The other five family rows (FOOTBALL, RAILWAY, KARATE, RISKMAP, POLITICSBOOK) are small instances with proven optima (13, 44, 4, 9, 17).

## 2. What the family encodes and where the files come from

- I parsed all three files in claim/data/inst/. Each soft clause is a unit `1 -x_v` (one per variable). Each hard clause is either a binary clause `-x_u -x_v` or a positive clause `x_v ∨ x_N(v)`, one per vertex, and nothing else. I rebuilt the graph from the binary clauses and checked that every positive clause is exactly the closed neighbourhood of its vertex: 0 mismatches and 0 clauses of another form in all three files. **So each instance is exactly Minimum Independent Dominating Set (MIDS, the minimum maximal independent set) on a graph, and cost = number of chosen vertices.**
- The MSE 2019 proceedings (hdl 10138/306989, p42) and the MSE 2020 proceedings (hdl 10138/318451, p55) both describe the files as "Datasets of Networks" (Jabbour, Mhadhbi, Raddaoui, Sais). The descriptions say the graphs are Amazon, DBLP and YouTube and cite AINA 2018, IEEE BigData 2018 and Computing 2020. I read the open AINA 2018 paper (HAL hal-03700076). Its constraints (4)/(6) and objective (7), min Σx_u, are exactly this MIDS encoding. It says the graphs are the SNAP networks. It used only the first (not necessarily optimal) WPM3 solution and reports only F1, NMI and modularity, not a cost.
- I downloaded SNAP com-amazon, com-dblp and com-youtube (snap.stanford.edu, one fetch each) and tested candidate reductions. The full graph, the 2-core, leaf removal and leaf+support removal all fail to match. **Keeping only the edges that lie in at least one triangle, then dropping isolated vertices, reproduces each instance exactly in vertex count, edge count and full degree sequence:**

  | Graph   | Vertices | Edges     |
  |---------|---------:|----------:|
  | AMAZON  | 265,088  | 714,660   |
  | DBLP    | 269,181  | 976,724   |
  | YOUTUBE | 261,730  | 1,397,278 |

- Consequence: the source objects are MIDS on the triangle-edge subgraphs of SNAP com-*. No graph library publishes MIDS values for these derived graphs. MIDS results on the full SNAP graphs (if any) are for different graphs, and there is no exact conversion between the two. I found no MIDS paper reporting on these graphs anyway (searches for MIDS on com-amazon, com-dblp or com-youtube found nothing).
- The pitfall about source libraries therefore does not apply.

## 3. Published costs for these exact instances

All sources below use the same formulas: the MSE 2020/2021/2022 copies (AMAZON.wcnf etc.) map to these hashes in the MSE result files, and the solver logs show the same soft-clause counts. In the tables, a row in bold is the best public cost for that instance.

**MSE results in claim/data/mse-results/**

I parsed every file. Columns named score in 2017-2021 were ignored and only the _cost columns were used.

| Year / track | YOUTUBE | AMAZON | DBLP |
|---|---:|---:|---:|
| 2020 incomplete, best | 109363 | 52564 | 58639 |
| 2021 incomplete, best | 112502 | 52408 | 58599 |
| 2022 incomplete | blank in claim file | blank in claim file | blank in claim file |
| 2026 anytime 1707 s | 81439 | 49131 | 53010 |
| 2026 anytime 300 s | 81439 | 49142 | 53010 |
| 2026 anytime 60 s | 83075 | 50004 | 53973 |
| Exact tracks 2020-2026 | all timeout / memout / unknown | same | same |

**MSE site best-cost lists** (maxsat-evaluations.github.io: 2020 best CSV, 2022 bestcosts-unweighted, 2023 best_costs, 2024 best_costs)

| List | YOUTUBE | AMAZON | DBLP |
|---|---:|---:|---:|
| 2020 best CSV | 109363 | 52564 | 58639 |
| 2022 / 2023 lists | 86376 | 51608 | 57081 |
| 2024 list | not listed | not listed | not listed |

The 2026 proceedings draft (mse26proc_draft.pdf) does not mention the family's graphs or any costs for them.

**Public repositories** (shallow clones at the stated heads; I scanned every text, JSON, log, zip and tar member for these instance names or hashes and took the minimum)

| Repository | YOUTUBE | AMAZON | DBLP |
|---|---:|---:|---:|
| RELAY (Abrar2652/RELAY @ dd40426) | **80130** (results/repro/baselines_300s/spb_results_raw.json, 2020/ms) | 48864 (nuwls) | 52865 (nuwls) |
| DeepDist (jmhmaxsat/DeepDist @ 4d89978, zips) | **80130** (DeepDist-alt2, PMS_2022 log) | 48864 (NuWLS) | **52467** (DeepDist-alt3, PMS_2021 DBLP log, last `o` line) |
| AAAI25-MaxSAT (FurongYe @ 17d376c) | 88350 | **48829** (processed/best-found/best-found-MSE22-uw.csv and NuWLs raw log) | 52708 |
| SGAT-MS (sotam2369 @ c1efa16, vba CSVs) | 86376 | 51608 | 57081 |
| SATLC (whyte-yhy @ 15e5342) | 110555 | — | 80565 |
| distributed-core-boosting (teemukoukkari @ 0ba1672) | ≥ 96155 | ≥ 52771 | ≥ 57767 |

Notes on the repository rows:
- **RELAY zeros:** RELAY also lists cost 0.0 for all three in many 2022 nuwls/satlike runs. These are impossible. Every vertex has a hard clause x_v ∨ x_N(v), so any feasible assignment has cost ≥ 1; in fact cost ≥ the number of connected components (8267, 8036 and 1999 respectively). They are failed runs, not answers.
- **distributed-core-boosting:** I checked all result CSVs and the 1800 s open-sample runs. Its reference costs equal meta.db.

**Repositories and files that cover other instances or nothing**
- jmhmaxsat/HistLS: weighted (WPMS) logs only, so these unweighted instances are not covered.
- CheungYuyam/SCOPE-MaxSAT, 0kenx/nixie (instance lists only) and DietVds/CertifiedMaxSAT (the numbers there are times, not costs): no costs for these instances.
- nnarodytska/maxrr and the "dblp/amazon/youtube.dimacs" entries in SGAT and the MSE lists are the css-refactoring family, which is a different instance.
- None of these repositories has releases (checked via the API).

**GitHub code search**
- The three hashes return no hits.
- The names (AMAZON/YOUTUBE/DBLP.wcnf, large-graph-commmunity, commmunity-detection_jabbour) return hits only in the repositories above plus maxsat-evaluations.github.io.

**Literature**
- Web searches covered: the family name, the instance names, the source papers, later MaxSAT local-search papers (MaxFPS and others report family aggregates only) and MIDS on SNAP graphs. None found a per-instance cost below the ones above, or any optimum.
- The AINA 2018 paper reports no cost.

**V3R1T4S repository** (elder-plinius/V3R1T4S @ fd566d7)
- TROPHY_CASE.md has no MaxSAT entry.
- known-knowns/ has no MaxSAT, MSE or community entry.
- Open and closed PRs: searches for maxsat, best known cost, wcnf, community and the hashes find only #1503 (single-cell) and #1504 (xai-mindset). Both are sister claims and neither touches these rows.

## 4. Row by row

Our costs were rechecked independently. I used my own checker against the edge lists rebuilt from the WCNFs, which cover every hard clause. Results: YOUTUBE 79608, AMAZON 48172, DBLP 52331, each with 0 independence violations and 0 undominated vertices.

| Instance | meta.db best_known | Best public cost found | Ours | Strictly below both? |
|---|---:|---|---:|---|
| 38a78b87e53c46614f478b00dd29f205 (YOUTUBE) | 81439 | 80130 (RELAY spb 300 s; also DeepDist-alt2) | 79608 | yes, by 522 |
| 55c6173815781ffbb5a668ae3d5d5ae2 (AMAZON) | 49131 | 48829 (AAAI25-MaxSAT NuWLs) | 48172 | yes, by 657 |
| c11072a5d2c67cb65c5c3abade10277f (DBLP) | 53010 | 52467 (DeepDist-alt3 2021 log) | 52331 | yes, by 136 |

The best public values I found are exactly those in claim/rows.csv. I found nothing lower anywhere, and no optimum or lower bound anywhere that would make these costs impossible.

**Trivial edits and seeding**
- The only published material for these instances is cost numbers in logs and tables. No public assignments exist, so the objects cannot be trivial edits of a published object.
- claim/provenance/README.md says that no published assignment was used and that the DBLP object was seeded from the team's own NuWLS run.
- Sister files in the family (Karate and others) are different graphs, so their optima do not carry over.

## 5. Known gaps

- **IEEE BigData 2018 paper** (named in CLAIM.md, DOI 10.1109/BigData.2018.8621868). I made one attempt to find an open copy: the HAL API record hal-01994552 has no file attached. Not read. Its abstract describes seed expansion by maximal cliques via chordal graphs, which is not this MIDS objective. The sister AINA 2018 paper used only WPM3's first solution on a 2 GB machine and reports no costs.
- **Computing 2020 paper** (Jabbour et al., cited in the 2020 benchmark description but not named in CLAIM.md). I made one fetch attempt at the Springer PDF and got an HTML page, not a PDF (paywall). Not read. By its abstract it presents centred k-linked and preference-centroid models, a different encoding.

Neither gap makes any row doubtful in my judgement. A 2018-2020 result below today's local-search bests (NuWLS, SPB, DeepDist with 300 s runs) on these 260k-vertex instances is very unlikely, and the open paper of the same series reports no costs. Still, the claim should name the Computing 2020 paper as a second unread source.

## Verdict

For each of the three rows, ours is strictly below meta.db's best_known_cost and strictly below every public cost I could find (MSE 2017-2026 results and best lists, RELAY, DeepDist, HistLS, AAAI25-MaxSAT, SGAT-MS, SATLC, maxrr, CertifiedMaxSAT, SCOPE-MaxSAT, distributed-core-boosting, nixie, the source papers, and the V3R1T4S repo and its PRs). No published optimum exists, and the underlying graphs (triangle-edge subgraphs of SNAP com-*) have no source library with known values. Overall verdict for the claim as submitted: pass.

pass: true
