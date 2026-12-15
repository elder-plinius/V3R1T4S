# NOVELTY review: 15 single-cell-dna-sequencing MaxSAT instances below their best known cost (claim version 3)
context: fresh subagent started for this claim only

Role: NOVELTY. I read only claim/ (read-only), the public web, GitHub and the target repository. My scratch files are in panel/work-novelty/. All processes I started ran one at a time under `nice -n 15`. I started no solver.

## 1. Status source, fetched once

- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Fetched once, with no retry: request at 2026-12-15T03:15:29Z, HTTP 200, 13,120,574 bytes, done at 03:15:30Z.
- sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. This is byte-identical to claim/data/meta.db and is the hash pinned in claim/PREREG.md.
- Value per row: I queried every row of claim/rows.csv. Each has family single-cell-dna-sequencing, disqualified 'no', optimal_cost 'unknown', and best_known_cost equal to the value in claim/CLAIM.md. Each best_known_cost is strictly above ours, so no row has moved.
- Repository state: maxsat-evaluations/data head is 7b52058 (2026-10-07). Its 56 result CSVs under results/ are byte-identical to claim/data/mse-results/. The only file not copied is 2026-summary.md, which has no per-instance data.

## 2. What the family encodes and where the files come from

I read the MSE 2020 proceedings (draft PDF from maxsat-evaluations.github.io/2020/mse20proc-draft.pdf, pages 60-62; authors Rashidi Mehrabadi, Malikic and Sahinalp).

- The family is the PhISCS maximum-likelihood conflict-free (perfect phylogeny) matrix problem.
- Variables: Y_ij for each observed entry, Z_ij = not Y_ij for observed 0s, and B_{p,q,a,b} for the three-gamete constraints.
- Soft unit clauses carry log10((1-alpha)/beta) or log10((1-beta)/alpha), times 2^38, rounded.
- So cost / 2^38 equals the log10-likelihood deficit plus a constant fixed by the input matrix. A likelihood published under another unit for the same matrix would convert exactly this way.
- The 400 instances are simulations: simNo 1-10, s 5/15 subclones, (m, n) pairs, fp 0.01/0.0001, fn 0.05/0.20, plus 5% missing entries.
- In the instances I parsed, the soft clauses have exactly two distinct weights, for example 442371435561 and 2470381851357 in df6db306ef.
- This is not an encoding of a public library with its own record table, so the source-library pitfall in target.md does not apply. The only "source" objects would be the simulated ground-truth trees.

## 3. Sources searched, and how

All scanning was by instance name and by GBD hash. Names come from meta.db. The 2021 copies are named "scSequencing_Mehrabadi/simNo_..."; meta.db has exactly one hash per file name, and no other family row shares a name with any of our 15.

- **MSE results 2017-2026** (claim/data/mse-results/, identical to live). For 2017-2021 I used only the *_cost columns, not the score columns. The minima equal best_known_cost on all 15 rows.
- **MSE site best-cost lists and tables** (maxsat-evaluations.github.io, pushed 2026-10-24). I read mse20-incomplete-weighted-best.csv, 2022 bestcosts-weighted.csv, 2023 and 2024 best_costs.csv, and the 2020/2021/2022 complete and incomplete table-all.html files. Nothing is below ours. Our 15 names do not occur in the 2022 or 2024 lists.
- **MSE 2026 logs.** I read logs.zip of Zenodo record 21358014 by HTTP range requests (central directory plus 1,242 members). These are the .o/.c/.w files for all 6 of our rows that were run in 2026, over all tracks and solvers. Findings are in section 5.
- **RELAY** (github.com/Abrar2652/RELAY). I cloned head dd40426 (2026-08-05). The repo has no releases. I structurally scanned every csv/json/jsonl/log, about 31k run rows.
  - The minima equal the claim's public_best for 2d655dead8, 8fb439367e, b136c5b771, ebbfbaaa32 and fcb898bbb6. For the other rows RELAY is above the claim's public_best.
  - None of our 15 names has cost 0 or any other value below ours. The cost-0 rows are other files of the family, in RELAY's 2022 set.
- **DeepDist and HistLS** (github.com/jmhmaxsat, both pushed 2025-12-03). I read all 25 result zips by parsing the "o" lines. The minima equal the claim's public_best for 3e7323d788 (HistLS-NoDist), 525bb7b659 (DeepDist), 52abf84a0c (SPB-MaxSAT-c-Band), 719f76d24f (SPB-MaxSAT-c-FPS) and a14e900d27 (USW-LS). The same author's RASLite repo holds code only.
- **distributed-core-boosting** (teemukoukkari, commit 0ba1672, 2026-12-13). I read benchmarks/costs2026.csv, reference-costs.csv (their best over MSE 2026 and all their runs) and all 26 results/*.csv. For our 6 2026 rows the reference cost equals best_known_cost, and every run cost is above ours.
- **FurongYe/AAAI25-MaxSAT.** Its processed CSVs and raw zips hold only 4 MSE 2022 files of this family, none of them ours.
- **Other repositories.** sotam2369/SGAT-MS (vba 2020/2022/2023), whyte-yhy/SATLC, nnarodytska/maxrr, CheungYuyam/SCOPE-MaxSAT, 0kenx/nixie (no committed costs), GSteve-Paul/Exact and normal-account/EvalMaxSAT2022 (hard-coded costs; none of our rows). None has a cost at or below ours.
  - maxrr/isle/results_wt.txt gives 3600 s lower and upper bounds for six of our rows. All lower bounds are below ours, for example 2d655dead8 maximum LB 702075400075423, and all upper bounds are above ours. No optimum is proven.
- **GitHub code search** for "scSequencing", "scSequencing_Mehrabadi", "simNo_", "fp_0.0001-fn_0.20", "fn_0.05.wcnf" and "simNo_2-s_15" found no repository beyond those above.
- **Literature, last 24 months.** I searched the web and read the following; none gives per-file costs for these instances:
  - WABI 2026 (Luque et al., exact PhISCS-BnB pruning, repo jdluque/faster-tphyl-reconstruction): its own simulations, FN-only flip objective, not the MSE files.
  - CP 2025 SLS core-boosted search (Lübke and Berg): MSE 2024 anytime benchmarks, which do not contain our rows, and aggregate scores only.
  - DeepDist (arXiv 2512.05619): results already covered by its repository.
  - PhISCS, PhISCS-BnB and algo-cancer/PhISCS-BnB: example data only.
  - algo-cancer/omlta: different simulated trees.
- **Target repository** (github.com/elder-plinius/V3R1T4S, pushed 2026-12-14T16:47:59Z).
  - TROPHY_CASE.md has no MaxSAT entry.
  - known-knowns/ (98 folders) has no MaxSAT folder; the only MaxSAT file in the tree is the bank entry under known-unknowns/.
  - Of all 1,441 PRs (#1-#1501, open and closed), none is a MaxSAT claim, and search for maxsat, best-known-cost, single-cell-dna-sequencing, scSequencing and the hashes found nothing.

## 4. Per row: best public cost found, and whether ours is strictly below

Here "best public" is the lowest valid cost I found in any source.

| row | best public (source) | ours | strictly below? |
|---|---:|---:|---|
| 26cbedb22d | 1547430962711202 (MSE 2026 NuWLS-c-2026 300 s, checker VERIFIED) | 1539737897422222 | yes |
| 2d655dead8 | 822716631543200 (RELAY spb_c 300 s 2021) | 816233900111282 | yes |
| 3e7323d788 | 1072641029828876 (HistLS-NoDist) | 1066423655378042 | yes |
| 4a7a9159c6 | 4572868207305600 (MSE 2026 SGAT-NuWLS-c 60 s, VERIFIED) | 4530584396253753 | yes |
| 525bb7b659 | 247150113275636 (DeepDist, 2021 file). An invalid 245505954656682 exists, see section 5. | 246710476966194 | yes |
| 52abf84a0c | 1617717848907654 (DeepDist repo, SPB-MaxSAT-c-Band) | 1605773820147507 | yes |
| 719f76d24f | 940603203580178 (DeepDist repo, SPB-MaxSAT-c-FPS) | 937411362795270 | yes |
| 8fb439367e | 2047186186893526 (RELAY spb 300 s 2020) | 2040820415489524 | yes |
| a14e900d27 | 383767157932528 (USW-LS, in the DeepDist and HistLS repos) | 382943724804575 | yes |
| af8c165964 | 1497973685335542 (MSE 2026 NuWLS-c-2026, VERIFIED) | 1483790936814584 | yes |
| b136c5b771 | 3144137760578690 (RELAY spb 2021; SPB-MaxSAT in the DeepDist and HistLS repos) | 3104456106110096 | yes |
| b772801028 | 1144513018168104 (MSE 2026 SGAT-NuWLS-c, VERIFIED) | 1142754472930336 | yes |
| df6db306ef | 3164173709717367 (MSE 2026 NuWLS-c-2026, VERIFIED) | 3127014509130243 | yes |
| ebbfbaaa32 | 652388698602009 (RELAY nuwls 300 s 2020; NuWLS in the DeepDist and HistLS repos) | 648849727117521 | yes |
| fcb898bbb6 | 942400513568016 (RELAY nuwls_c 300 s 2020) | 937792952450397 | yes |

On every row my best public value equals the claim's rows.csv public_best. No published optimum exists for any row.

The smallest margins are:
- 525bb7b659: 439,636,309,442, exactly one soft weight of that file.
- b772801028: 1,758,545,237,768, which is four times that weight.

These are small but strict.

Sister files: the rows with the same simNo and s but other fp, fn or size have different noisy matrices and different weights. No published cost or answer on them carries over to these files.

## 5. Public numbers below ours in the MSE 2026 logs, and why none counts

- **525bb7b659, PX-TT-Open-WBO-Inc, 60 s.** It prints "o 245505954656682", which is below ours, and MSE's checker says "INVALID (solution not feasible)".
  - I checked its printed v-line against data/inst myself: 241 of 1,504,826 hard clauses are falsified, at soft cost 245505954656682. The value comes from a "crossover child" in its log.
  - Trivial-repair test: I fixed every variable that occurs in a soft clause to that assignment, which keeps the cost the same, and ran unit propagation over the hard clauses. It hits a conflict in pass 2. So no feasible completion has that cost, and the number is not a valid public cost.
  - Its 1707 s run (247264499894450) is also INVALID, and is above ours anyway.
- **df6db306ef, PX-TT-Open-WBO-Inc, 1707 s.** The run crashed ("Topor ERROR", no s-line, no checker verdict) after printing "o 7551". In its log this is "objective function 1 = o 7551", an internal count at one weight level, followed by "o 3165684670786059".
  - 7551 cannot be the cost of any assignment. The two soft weights are 442371435561 and 2470381851357, so every nonzero cost is at least 442371435561.
  - The rule that dropped 259e7a54b9 (a plausible value that cannot be ruled out) therefore does not apply here.
- **b772801028, PX-TT-Open-WBO-Inc, 1707 s.** It prints 1144302155096290 with no status. That is above ours.
- **Lower bounds.** No exact-track log claims an optimum for any of the 6 rows.

## 6. Trivial edits of published objects

Public assignments exist only for the 6 2026 rows, as v-lines in the MSE 2026 logs. I found none for the 9 rows from 2020/2021.

I compared ours with the best VERIFIED public assignment on the soft (matrix) variables:

| row | entries that differ | share of soft vars |
|---|---:|---:|
| 26cbedb22d | 146 | 0.2% |
| 4a7a9159c6 | 201 | 0.2% |
| 525bb7b659 | 70 | 0.7% |
| af8c165964 | 372 | 0.8% |
| b772801028 | 54 | 0.1% |
| df6db306ef | 312 | 0.4% |

On the Y-matrix entries, the differences are spread over 22-67 mutations and 38-200 cells (b772801028, 525bb7b659, af8c165964). This is a coordinated tree change, not a deletion, relabelling, symmetry or single propagation step. Closeness to the public answers is expected, because both are near-maximum-likelihood fits of the same data.

I did not independently re-run the claim's clean-up of the public assignments (single cells and mutations moved within the tree); I started no search. For the statement that this clean-up stays above ours on all 6 rows, I rely on the claim's table. Our objects are not seeded from public assignments according to claim/provenance/README.md, which I cannot verify from outside.

## 7. Known gaps in CLAIM.md: one attempt each

- **Benchmark authors' data folder.** The proceedings link is https://drive.google.com/open?id=1zaKUrXbuQz1FZNNeycrlrS_iP4sZu2BX, with the extracted text's space read as '_'. One fetch returned HTTP 404, so it is unreachable.
  - Per the proceedings, this folder is the download of the instances, possibly with the simulated data.
  - No per-file cost is known to be published there. A ground-truth matrix, if it is there, would be a feasible object whose cost nobody has published, and maximum-likelihood fits like ours normally score at least as well as the truth.
  - I judge this gap not to make any row doubtful, but it is a real unread source.
- **PhISCS Genome Research supplement.** One fetch of https://genome.cshlp.org/content/29/11/1860/suppl/DC1 returned 404. The paper describes methods and simulations and gives no per-file MaxSAT costs. Not doubtful.
- **Additional gap I found.** Per-run logs of the MSE 2020/2021 incomplete tracks: I found no public archive. Only the result tables and best lists, all checked above, are public. A crashed 2020/2021 run printing an unrecorded lower value can therefore not be excluded, in the same way as for 259e7a54b9. No such value is known, so this is a disclosure, not a failure.

## 8. Verdict

- All 15 rows pass novelty. For each, ours is strictly below every valid public cost I found: MSE 2017-2026 results, best lists and 2026 logs; RELAY; DeepDist; HistLS; distributed-core-boosting; AAAI25; SGAT-MS; SATLC; maxrr; SCOPE; nixie; Exact; EvalMaxSAT2022; the literature; and this repository's trophy case, known-knowns and PRs.
- No published optimum exists for any row.
- The two sub-record printed values (525bb7b659 245505954656682, df6db306ef 7551) are shown not to be valid costs.
- No row fails.
- Disclosures to carry:
  - the unreachable Drive folder;
  - no public 2020/2021 per-run logs;
  - the trivial-edit comparison on 6 rows relies partly on the claim's own clean-up test;
  - the margins on 525bb7b659 (one soft weight) and b772801028 (four soft weights) are small.

pass: true
