# NOVELTY review: bnn-verification claim, version 3 (7228cf74c3 cost 3, e8d9dce1cd cost 14)
context: fresh subagent started for this claim only

Role: NOVELTY. I read only claim/ and public sources, and kept scratch files in panel/work-novelty/. I did not open any other folder of this run or of any other run or scan. I started no solver. All my processes ran one at a time under `nice -n 15` and each stayed under 2 GB. Nothing I started is still running.

## Verdict in one line
Both rows are strictly below every public cost I could find (3 < 25 and 14 < 85). I found no published optimum, assignment or lower cost for either file or for a sister file whose answers could carry over. My own searches, which use a model and code different from the claim's, reached the claimed costs but went no lower: no cost of 2 or less on row 1, and no cost of 5 or less on row 2. **Pass.**

## 1. Status source (fetched once, no retries)
- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Time: 2026-12-24T16:02:56Z. HTTP 200, 13,120,574 bytes, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. It is byte-identical to claim/data/meta.db.
- 7228cf74c3606b3ef226831276a20707: family bnn-verification, disqualified no, optimal_cost unknown, **best_known_cost 30**. submitted_as bnn_mnist_back_image_35_label9_adversarial_norm_inf_totalizer.wcnf.
- e8d9dce1cd33f43868d4d6e975bcca70: family unknown, disqualified no, optimal_cost unknown, **best_known_cost 85**. submitted_as unknown.
- Sister row found in meta.db: 4778dc6f6c5e740e59bc016ee7fb38b0 has the same file name as row 2 (bnn_mnist_back_image_4_label0_adversarial_norm_inf_totalizer.wcnf) but a different hash, with best_known_cost unknown. CLAIM.md does not mention it. I checked it under "sister files" below. It has no public cost at or below 14.

## 2. Instance identity and a quick object check (supporting only)
- I downloaded both files with claim/code/fetch.py into my scratch folder. Their sha256 equal instance_sha256 in claim/rows.csv: 6319010f... for row 1 and 93acb774... for row 2. `gbdc.wcnfhash` returns 7228cf74c3606b3ef226831276a20707 and e8d9dce1cd33f43868d4d6e975bcca70.
- My own streaming C++ checker (work-novelty/src/chk.cpp) ran over claim/object/*.sol.xz:
  - Row 1: 1,825,402 variables each assigned once, 132,682,525 hard clauses, 0 falsified, cost **3**.
  - Row 2: 1,825,401 variables, 132,682,524 hard clauses, 0 falsified, cost **14**.
- What the files encode (benchmark author's source at github.com/msakai/bnn-verification, commit a1a2be7: encoder.py, generate_maxsat_instances.py, maxsat2020/description.tex):
  - A binarized network 784-200-100-100-100-10 trained on MNIST-back-image, plus one test image. Row 1 is image 35, true label 9 (hard unit -794). Row 2 is image 4, true label 0 (hard unit -785).
  - The cost is the L-infinity size of the pixel change. Each relaxation variable carries a soft unit clause whose weight is the step to the next |delta|.
  - From the WCNF I derived every pixel's original binarized bit and flip level. All 784 pixels can be flipped in both files. Row 1 has 160 levels and row 2 has 159 (row 2 has no level 11).
  - The original-image pixel values these levels imply are all within 0..255. So the 2020 encoder bug that msakai fixed in 2024 (PR #1, which allowed flips to values outside 0..255) does not affect either file.

## 3. Literature and code search (last 24 months and older), per source
| source | 7228cf74c3 (back_image_35_label9) | e8d9dce1cd (back_image_4_label0) |
|---|---|---|
| meta.db (live, above) | 30 | 85 |
| MSE result files in claim/data/mse-results (2017-2026) | 2021 incomplete 300 s: 30, 33; 60 s: none; 2021 complete: all 7 timeouts | 2020 incomplete 300 s: 85 (Open-WBO-Inc-complete), 91; 60 s: none |
| MSE site best-cost lists (maxsat-evaluations.github.io: 2020 incomplete w/uw, 2022 w/uw, 2023, 2024) | not listed (2021 has no list; its table-all.html shows a "best" column of 30) | 2020 list 85 (byte-identical to claim/data/mse20-incomplete-weighted-best.csv); 2023 list 85 |
| MSE 2026 logs.zip, Zenodo record 21358014 (central directory read by HTTP range requests, 173,780 members) | 0 members with this hash | 0 members with this hash |
| nnarodytska/maxrr isle/results_wt.txt (2022) | MaxHS ub **25**, lb 2; rc2comp lb 2; no assignment | not present |
| jmhmaxsat/DeepDist and HistLS result zips (all 25 downloaded) | DeepDist-c o 31, SPB-MaxSAT-c-FPS 34, -Band 35, others no o-line; **0 v-lines** in any log | DeepDist-c / SPB-c variants o 91; **0 v-lines** |
| Abrar2652/RELAY (full clone: dataset/, results/, campaign traces, logs) | listed (2021 wms); every solver at 60 s and 300 s gives inf/Infinity (no solution); traces empty | not present |
| FurongYe/AAAI25-MaxSAT best-found lists (MSE22/23) | not present (only other bnn files) | not present |
| CheungYuyam/SCOPE-MaxSAT cleaned results | not present | not present |
| teemukoukkari/distributed-core-boosting (all 26 result CSVs) | not present | not present (sister 4778dc6f6c: no cost, 600 s and 3600 s) |
| msakai/bnn-verification tree (533 paths), README, logs/, PB25/, miplib2024_submission/, release asset PB25-bnn-verification-20250419.tar.gz (listed), PRs #1-#10 | only the original-image PNG; optimal values are given only for images 7, back_image 32, back_image 73, rot 16, rot 8 | only the original-image PNG |
| MSE 2020 proceedings description (msakai maxsat2020/description.tex) | no per-instance values | no per-instance values |
| Narodytska et al. AAAI 2018 (open copy, ar5iv 1709.06662) | own Torch-trained networks, aggregate counts only, no per-image values | same |
| Yang et al., SAT 2025 / arXiv 2507.02916 | Baluta et al. benchmark, Hamming-distance robustness; no Sakai instances | same |
| Kim and Luedtke, arXiv 2510.01525 (2025) | nine networks of their own on MNIST, l1 default; no Sakai instances | same |
| VNN-COMP 2025 summary (arXiv 2512.19007) | no mention | no mention |
| github.com/elder-plinius/V3R1T4S: TROPHY_CASE.md, known-knowns/ (98 folders), PRs open and closed | no MaxSAT entry or folder; PR searches for maxsat, bnn, bnn-verification, both hashes: only #1503, #1504, #1522, #1531 and #1532 (other families) | same |
| Web searches (exact file names; topic with 2025-2026) | nothing | nothing |

Other objectives or units: the only related public numbers are L-infinity sizes on the same 0-255 scale, which equal the WCNF cost directly. They are the msakai README optima for five other images and Narodytska's aggregate epsilon counts on different networks. Nothing published for these two images in any norm carries over.

Sister files:
- 4778dc6f6c (same name as row 2, MSE 2026 exact track). I read its 30 .o and .v members from logs.zip by range requests. Best o-lines: EvalMaxRes 91; COGS 194, 175, 130, with v-lines. All other solvers printed no o-line. No proof, and nothing at or below 14.
- No other bnn-verification file is for images 35 or 4 of mnist_back_image. Answers for other images cannot carry over, because the instance is defined by the image.

**Best public cost per row:**
- 7228cf74c3: **25** (maxrr MaxHS upper bound, no assignment published). Ours is 3, strictly below: 22 under, 88.0%.
- e8d9dce1cd: **85** (MSE 2020 incomplete 300 s; also the 2020 and 2023 best-cost lists). Ours is 14, strictly below: 71 under, 83.5%. If the sister file 4778dc6f6c is counted as the same problem, its best public value is 91, so the bar does not change.

Trivial edits of a published object (deletion, restriction, propagation, relabelling, symmetry, polish): no assignment for either file is published anywhere I looked (MSE 2026 logs have none for these hashes; DeepDist and HistLS logs have no v-lines; maxrr publishes none). So neither object can be an edit of a published one. CLAIM.md says neither search started from a published assignment, and I found nothing that contradicts this.

## 4. Known gaps named in CLAIM.md
- The msakai logs were searched by name but not opened: I listed all of them. They cover only the five other images, so this gap does not make either row doubtful.
- Narodytska et al. 2018: I read an open copy (ar5iv) once. It uses networks the authors trained themselves and reports no per-image values, so it does not make either row doubtful.
- The model check is in a re-implementation and is not a proof on the WCNF. This is disclosed. It matters for optimality, which is not claimed, and not for novelty.

## 5. My own searches (not copies of provenance/ls.py or exhaust.py)
Model:
- I wrote work-novelty/src/mymodel.py directly from msakai encoder.py (block thresholds, ceiling and floor per sign of gamma, output conditions `2(Wo_c-Wo_j).h >= ceil(K_j-K_i)`) and models/mnist_back_image.npz at a1a2be7.
- The pixel bits and levels come from my own extraction from the WCNF files (src/chk.cpp, src/levels.py), not from the claim's data files.
- Validation:
  - The original images are classified 9 and 0.
  - Both claimed objects are adversarial in my model: row 1 to class 3 with slack 12, row 2 to class 6 with slack 0 (a tie, which the encoding allows).
  - One first-layer unit (block 0, unit 127) has a threshold 6.0000243 close to an integer. I repeated the key exhaustive checks with that threshold moved by one, and the results did not change.

Searches (C++, work-novelty/src/search.cpp and gray.cpp; logs in work-novelty/runs/). All start from the original test image; I found no published assignment to start from.
- **Branch-and-bound** with layer-wise interval bounds:
  - Row 1: complete, no adversarial set at level 1 or 2. At level 3 it finds cost 3.
  - Row 2: at levels 4, 5 and 13 it timed out after 300 s, 120 s and 180 s without finding a solution. The bounds are too weak there.
- **Gray-code exhaustive enumeration**, incremental through all layers:
  - Row 1: level 2, all 8,192 subsets, none adversarial. Level 3 finds cost 3.
  - Row 2: level 3, all 131,072, none. Level 4, all 8,388,608, none. **Level 5, all 134,217,728, none (390 s).**
- **Simulated annealing** over flip sets (smooth objective: sum of negative pairwise margins; restarts from the original):
  - Row 1: level 3 found a different cost-3 set (pixels 133, 684, 722, 781) in 18 s. Level 2 found nothing in 60 s.
  - Row 2: level 14 found a different cost-14 set in 20 s. Levels 13, 12, 10, 9, 8, 7, 6 and 5 found nothing in 60 s each. Three more runs at level 13 found nothing in 120 s each. Best violation was -4.

Total search time: about 4 minutes on row 1 and about 30 minutes on row 2.

**Result:** no run reached a cost below ours on either row.
- Row 1: my runs tie ours at 3 and cannot go lower in the model. My exhaustive check proves no cost of 2 or less in the model.
- Row 2: my runs reach 14 and nothing lower. My exhaustive check proves no cost of 5 or less in the model; levels 6 to 13 are not excluded.

## 6. Judging the model check (CLAIM.md, provenance/)
- **Sound as evidence:** yes, for what it says.
  - Inside the network model, enumerating every subset of pixels with level at most L is complete for "cost at most L", because the cost is the largest level among the flipped pixels.
  - My independent model and code reproduce it exactly: no cost of 2 or less on row 1 (8,192 sets) and no cost of 4 or less on row 2 (8,388,608 sets). My run also extends row 2 to "no cost of 5 or less".
- **Limit:** it rests on the model matching the WCNF. The match is shown only in one direction: answers found in the model pass the full WCNF check. The hidden-unit thresholds are recomputed from the weights, not read from the totalizer clauses.
- **Stated honestly:** CLAIM.md calls it "evidence, not a proof", does not claim optimality, and says plainly that 14 may not be optimal.
- **Contradictions:** nothing I found contradicts it. The public lower bound of 2 on row 1 (maxrr) is consistent with it.

## 7. Row-by-row conclusion
| row | best public | ours | strictly below? | own search below ours? | published optimum / assignment? |
|---|---:|---:|---|---|---|
| 7228cf74c3 | 25 (maxrr MaxHS ub; MSE 2021 30) | 3 | yes (22 below) | no (ties at 3; level 2 or less impossible in model) | none |
| e8d9dce1cd | 85 (MSE 2020; 2020 and 2023 lists; sister 4778dc6f6c best 91) | 14 | yes (71 below) | no (reached 14; level 5 or less impossible in model) | none |

Remarks, none of which changes the verdict:
- CLAIM.md does not mention the sister meta.db row 4778dc6f6c, which has the same file name as row 2. Its public costs (91, 130) are above ours. Naming it in the claim would be more complete.
- Row 2's family is 'unknown' in meta.db. CLAIM.md discloses this, and the criterion does not depend on it.

pass: true
