# NOVELTY review: 9 xai-mindset MaxSAT Evaluation instances below their best known cost
context: fresh subagent started for this claim only

Reviewer role: NOVELTY. I read only claim/ (CLAIM.md, rows.csv, target.md, PREREG.md listing, provenance/README.md, REPRODUCE.md, data/, code/zero.py) and wrote scratch files only to panel/work-novelty/. I did not read any other folder of this run or of any other run or scan. Files are named relative to claim/ unless marked as scratch.

## 1. Status source (fetched once)

- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Time: 2026-12-15T13:10:22Z, HTTP 200, 13,120,574 bytes, sha256 68255bd6...2cd32b4a.
- The fetched file is byte-identical to claim/data/meta.db (same sha256), so nothing changed since the claim's fetch (2026-12-14T20:00:58Z).
- Values for the 9 rows: all family xai-mindset, disqualified 'no', optimal_cost 'unknown'. best_known_cost: 2228134d6a 555, 288e384925 510, 2a041153d2 185, 7ee244cc73 535, 8fb8f6b553 172, a123bf38e6 183, a5ca62b61a 137, baa25bdccc 179, e48e53446c 371. All are eligible under the target's board condition.

I also checked the claimed costs myself, because novelty depends on them. My own streaming checker (scratch cost.py) found every object complete, with no hard clause violated. The costs are 498, 504, 179, 402, 149, 149, 129, 171 and 366, matching rows.csv. gbdc.wcnfhash returns the file-name hash for all 9 files in data/inst/, and `sha256sum -c SHA256SUMS` passes.

## 2. What the family encodes and where it comes from

The MSE 2018 proceedings give the family's description on p. 43 ("XAI-MinDSet2: Explainable AI with MaxSAT", Ignatiev and Marques-Silva). I read the full text of the proceedings from the Helsinki repository (handle 10138/237139, DSpace text bitstream). Each file is the MinDS2 decision-set encoding of Ignatiev, Pereira, Narodytska and Marques-Silva (IJCAR 2018) for one PMLB dataset, at the smallest rule count k. All rules are non-overlapping and classify every training example correctly. Unit soft clauses deselect each literal slot, so cost = number of literals used in a k-rule decision set. The instance structure matches this: all soft clauses are negative unit clauses of weight 1.

There is no source library with a known optimum, as there is for MIPLIB or CVRPLIB. The objective depends on the authors' exact one-hot binarisation, their exact k and the MinDS2 encoding. A cost can only carry over from a decision set built under that exact setup.

## 3. Sources searched and what they give

MSE results (claim/data/mse-results/, 2017-2026): I took the minimum over every cost column for each hash. I skipped the score columns (2017-2021), the VBS columns and the complete/exact tracks, whose values are times. I also compared the live 2024 and 2026 result CSVs from the data repository against the claim's copies (byte-identical). The minimum costs equal meta.db's best_known_cost for every row.

MSE site best-cost columns (table-all pages) for 2018, 2019, 2020, 2021, 2022, 2023 and 2024, unweighted, 60 s and 300 s, plus 2020's mse20-incomplete-unweighted-best.csv. The 2022 incomplete track lists cleveland 412, colic 163 and ecoli 511. The data repository's 2022 incomplete rows for these hashes are empty, so 412 is lower than meta.db's 535 for cleveland, as the claim says. No other site value is below meta.db's value for our rows.

Proceedings and source paper: the MSE 2018 proceedings (p. 43) give no costs. The claim names a known gap: "the papers behind the files give no per-file costs". I tried once to find an open copy of the IJCAR 2018 paper. Springer redirected to a cookie wall, which I did not bypass. The authors' own preprint is openly hosted (alexeyignatiev.github.io/assets/pdf/ipnms-ijcar18-preprint.pdf, 16 pages), and I read it. Its Section 5.3 reports literal minimisation only as ratio plots against a virtual best and on subsampled data. There is no per-dataset literal count. **The gap is confirmed and makes no row doubtful.**

Later decision-set papers:
- Yu, Ignatiev, Stuckey and Le Bodic (CP 2020 preprint, read) minimise total size directly, without the minimum-k constraint. They use different quantisation (feature domains of 2/3/4) and 5-fold cross-validation, so there is no conversion to these files.
- The same holds for the JAIR 2021 and two-stage (2021) follow-ups and for the alexeyignatiev/minds repository, which has code and no results.
- A size-minimal set without the k constraint could only give a lower bound on this objective, never a lower cost for these files.

Solver result repositories and logs. I shallow-cloned each one and scanned plain files and every zip member for these instances under all name variants (xai-mindset-, xai-mindset2-, _old, underscores):

| Source | What it gives for our instances |
|---|---|
| github.com/Abrar2652/RELAY @dd40426 (2026-08-05), dataset/ and results/ JSON and logs | lowest positive costs: diabetes 656, ecoli 510, heart-statlog 191, cleveland 412, heart-h 172, hungarian 187, colic 152, soybean 190, haberman 386; also cost 0 on 5 rows (see below) |
| CheungYuyam/SCOPE-MaxSAT @22c7803 (2026-09-08) | heart-h 167, colic 155, ecoli 592, soybean 234 |
| FurongYe/AAAI25-MaxSAT @17d376c (processed CSVs, SMAC best files, 8 raw zips) | heart-h 172, soybean 190, ecoli 561-610, colic 204, cleveland 503 |
| jmhmaxsat/DeepDist @4d89978 (15 result zips; o-lines) | diabetes 634, ecoli 561, heart-statlog 189, cleveland 464, heart-h 175, hungarian 179, colic 159, soybean 234, haberman 384 |
| jmhmaxsat/HistLS @725aa6a | weighted sets only, no hits |
| teemukoukkari/distributed-core-boosting @0ba1672 (only commits 0ba1672 and 67739ab; no releases): benchmarks/reference-costs.csv and all 26 results/*.csv | diabetes 513 (open-sample-m16-k2+1-cg-1800s), colic 137; the other 7 rows are not in its sample |
| sotam2369/SGAT-MS vba/*.csv | MSE-era values (diabetes 611, colic 152, haberman 371, heart-h 172, hungarian 183, ...) |
| whyte-yhy/SATLC results | 208 and above, far worse |
| DietVds/CertifiedMaxSAT test list | haberman timed out (no certified optimum); no other of our rows |
| 0kenx/nixie, aitongl.github.io, nnarodytska/maxrr, JHL-HUST/SPB-MaxSAT, crabsatellite/learned-control-layers, coseal aslib MAXSAT19 (runtimes only), radsz/jacop PR 897 (complete-track counts only) | nothing for our rows |

GitHub code search: I searched for the 9 full hashes and found no hits. I also searched for the file names (xai-mindset, xai-mindset2, haberman.wcnf, colic.wcnf, soybean.wcnf, hungarian.wcnf, heart-statlog.wcnf, ecoli.wcnf, cleveland.wcnf, diabetes.wcnf, heart-h.wcnf). Every repository found is listed above.

Release assets: `gh release list` shows no releases for RELAY, SCOPE-MaxSAT, AAAI25-MaxSAT, DeepDist, HistLS, distributed-core-boosting or nixie.

Recent papers (last 24 months): the ILP-preprocessing paper (arXiv 2506.06216v3), the CP 2026 enMaxCDCL lower-bound paper and its repository (zjl9959/enMaxCDCL_CP26), DeepDist (arXiv 2512.05619, covered by its repository) and Green ACO (arXiv 2611.28109) cite the family or MaxSAT benchmarks. None of them gives per-instance costs for these files.

This repository (github.com/elder-plinius/V3R1T4S, main pushed 2026-12-14T16:47:59Z):
- TROPHY_CASE.md has no MaxSAT entry.
- known-knowns/ (98 entries) has no maxsat-evaluation-best-known-cost entry, and none of the 9 hashes appears anywhere in the tree.
- The only MaxSAT PR, open or closed, is #1503 (DNA family). None of the 9 hashes is among its files.
- PR searches for xai-mindset, wcnf and "MaxSAT Evaluation" find nothing else.

One attempt was blocked: the Semantic Scholar API returned 429. I did not retry it, and the open preprint made it unnecessary.

## 4. Sister and neighbouring files

From base.db (fetched from the same data repository), I compared every xai-mindset file, and the whole database, by variables, hard and soft counts and clause-length counts:
- 8fb8f6b553 (heart-h) and a123bf38e6 (hungarian) have identical features. This matches the claim's disclosure that they are the same problem with features and examples renumbered.
- 88a7c40956 (bupa) and c621bcb28b (liver-disorder) are identical. They are left out of the claim.
- cc060d67bf (heart-c) and ea05ad3213 (cleve) are identical. Both have a known optimum of 203.
- None of our other 7 rows has a twin anywhere in the database, so no published answer carries over to them.
- cleveland (7ee244cc73, 7128 softs) is not cleve or heart-c (3160 softs, optimum 203) or cleveland-nominal (1768 softs, optimum 228). These encode different datasets or class sets.

For the heart-h/hungarian pair I took the lower public value of the two files as the bar, as the claim does: min(172, 167, 175, 183, 179) = 167.

## 5. RELAY cost-0 entries

RELAY lists cost 0 for ecoli, cleveland, heart-h, colic and soybean in some 60 s and 300 s runs. In the same files, NuWLS and SATLike give 0 on exactly the same entries, which suggests a parse failure. I wrote my own check, scratch zero_check.py, without running claim/code/zero.py. It forces every unit soft literal and unit-propagates the hard clauses. For all 5 files (288e384925, 7ee244cc73, 8fb8f6b553, a5ca62b61a, baa25bdccc), a hard clause is falsified in the first pass. Cost 0 is therefore impossible, and these entries are failed runs, not answers.

## 6. Row by row

| instance | meta.db best_known | best public cost found (source) | ours | strictly below? |
|---|---:|---|---:|---|
| 2228134d6a (diabetes) | 555 | 513 (distributed-core-boosting @0ba1672, open-sample m16 1800 s and reference-costs.csv) | 498 | yes, by 15 |
| 288e384925 (ecoli) | 510 | 510 (MSE 2024 Loandra; RELAY 510; MSE 2022 site 511) | 504 | yes, by 6 |
| 2a041153d2 (heart-statlog) | 185 | 185 (MSE 2020; DeepDist 189) | 179 | yes, by 6 |
| 7ee244cc73 (cleveland) | 535 | 412 (MSE 2022 site best-cost column, unweighted incomplete 60 s and 300 s; RELAY 412) | 402 | yes, by 10 |
| 8fb8f6b553 (heart-h) | 172 | 167 (SCOPE-MaxSAT NuWLS-c-2023, heart-h file) | 149 | yes, by 18 |
| a123bf38e6 (hungarian; twin of heart-h) | 183 | 167 (via twin); own file 179 (DeepDist SPB-MaxSAT-c-Band) | 149 | yes, by 18 |
| a5ca62b61a (colic) | 137 | 137 (MSE 2026 NuWLS-c-2026-UB; distributed-core-boosting 137) | 129 | yes, by 8 |
| baa25bdccc (soybean) | 179 | 179 (MSE 2018 LinSBPS) | 171 | yes, by 8 |
| e48e53446c (haberman) | 371 | 371 (MSE 2020/2021 Loandra) | 366 | yes, by 5 |

Every best public value I found equals the value in rows.csv. I found no lower or equal value and no published optimum for any row.

Trivial-edit rule:
- No published assignment exists for these files. Solver repositories and MSE publish costs only, and none is in claim/data.
- provenance/README.md says no published assignment was used as a start.
- The diabetes answer was seeded from the team's own earlier answer, not a published object.
- The heart-h object is the team's own hungarian answer mapped through the renumbering. That is a relabelling of their own object, not of a published one, and the claim discloses it.
- No row can be a trivial edit of a published object.

Ties: none. Every row is strictly below everything I found.

## 7. Limitations

- GitHub code search only indexes default branches and files below a size limit.
- Web searches are not exhaustive.
- I did not read the Springer version of IJCAR 2018 (cookie wall), but I did read the authors' preprint of the same paper.
- Results published only in paywalled venues, in non-public logs, or after this check could exist. I have no evidence of any.

## Verdict

All 9 rows pass the novelty check. The claim as submitted passes.

pass: true
