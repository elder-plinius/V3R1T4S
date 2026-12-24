# MaxSAT Evaluation: bnn-verification bnn_mnist_back_image_4_label0 below its best known cost (14 against 85)

## What
For each of the two MaxSAT Evaluation bnn-verification instances 7228cf74c3606b3ef226831276a20707 and e8d9dce1cd33f43868d4d6e975bcca70 (meta.db of 2026-12-24, sha256 68255bd6..., optimal_cost unknown, best_known_cost 30 and 85), the assignment in claim/object/ satisfies every hard clause of the standardised WCNF with that GBD hash and has falsified soft weight 3 and 14 respectively, strictly below best_known_cost and below the lowest other public costs listed in claim/rows.csv (25 and 85); optimality is not claimed.

This is one of two bnn-verification instances we claim, each in its own package; the other, bnn_mnist_back_image_35_label9 (7228cf74c3606b3ef226831276a20707), is in a separate package. The file (submitted to the MaxSAT Evaluation 2020 by Masahiko Sakai; github.com/msakai/bnn-verification) encodes a trained binarized neural network for MNIST-back-image digits and one test image it classifies correctly. An assignment is a changed image for which another digit scores at least as high as the true one; the cost is the L-infinity size of the change in pixel values 0-255. The encoding uses totalizers, so the file has 132.7 million clauses (about 145 MB compressed).

| instance (GBD hash) | file (MSE name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| e8d9dce1cd33f43868d4d6e975bcca70 | bnn_mnist_back_image_4_label0_adversarial_norm_inf_totalizer | 85 | 85 | **14** | 83.5294% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 145 MB of instance files, which are not redistributed here. The file has 132.7 million clauses: the check downloads about 145 MB and takes several minutes and a few GB of memory.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2026-12-24T15:31:19Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. All 1 rows have optimal_cost 'unknown' and are not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality (the model check in the disclosures is evidence, not a proof on the WCNF file); partial wins p1 or p2; anything about the network or its robustness beyond the cost of the given file; any search method as new.
Known gaps: the second meta.db row with the same file name as e8d9dce1cd (see Disclosures).

## Disclosures
- e8d9dce1cd has family 'unknown' in meta.db. Its file name in the MSE 2020 result files (data/mse-results/2020-incomplete-weighted-*.csv) and in the MSE 2020 best-cost list is
  binaryNN-bnn_mnist_back_image_4_label0_adversarial_norm_inf_totalizer, from the same benchmark submission as 7228cf74c3, so it is claimed here with that family. The criterion only
  excludes aes/aes-key-recovery, so the label does not change whether the row qualifies.
- Public costs compared per file: MSE result files 2020-2021 (data/mse-results/), the official MSE 2020 incomplete weighted best-cost list (data/mse20-incomplete-weighted-best.csv,
  fetched once, 2026-12-20T23:35:42Z; URL in data/mse20_best_url.txt), and the public solver logs in jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT,
  CheungYuyam/SCOPE-MaxSAT, teemukoukkari/distributed-core-boosting and Abrar2652/RELAY (of these, only DeepDist lists these two files). Lowest public costs: 7228cf74c3 25 (github.com/nnarodytska/maxrr, isle/results_wt.txt, 2022: a MaxHS upper bound of 25 with lower bound 2, no assignment published; found by
  a reviewer of version 2, the earlier claim said 30); then 30 (MSE 2021 incomplete, 300 s; DeepDist logs 31 and
  more; the MSE 2021 complete track timed out on it with all 7 solvers; no MSE 2021 best-cost list is published, and the 2021 scores imply a best of 30); e8d9dce1cd 85 (MSE 2020
  incomplete, 300 s; the MSE 2020 and 2023 best-cost lists also give 85; DeepDist logs 91).
- Left out: a third win of the same campaign, 80a3383004 (bnn_mnist_35_label2, ours 1), because the MSE 2020 best-cost list gives it 1, a tie.
- Version history: version 2 (runs/2026-12-21-0110-maxsat-bnn2, costs 5 and 42) passed its panel of three on 2026-12-24 and was not filed. Its NOVELTY reviewer
  wrote a tabu search over the network the files encode and found costs 3 and 15, both valid (not published). This version 3 replaces the objects; the rows and criterion are the same.
- How the new answers were found (how-we-built-it/code/; exploratory, not preregistered): 7228cf74c3 cost 3 was first found by that reviewer; our own exhaustive enumeration in the
  same model of the network found a cost-3 input independently (how-we-built-it/code/exhaust_row1.txt), and that input, expanded to all 1,825,402 variables by unit propagation over the
  hard clauses (how-we-built-it/code/mkpartial.py, prop.cpp), is the object here. e8d9dce1cd cost 14 was found by our own runs of the reviewer's tabu search (how-we-built-it/code/ls.py; 3 seeds,
  120 s per level from 14 down to 5; how-we-built-it/code/ls_row2.txt), expanded the same way. Both searches start from the original test image, never from a published assignment.
- Model check (evidence, not a proof): in the numpy model of the network (how-we-built-it/code/bnnmodel.py; its answers pass the full WCNF check), every set of pixel changes was tried
  for the lowest levels: on 7228cf74c3 no change of cost 2 or less makes another digit score at least as high as the true one (all 8,192 sets at level 2), so 3 is the lowest
  in that model; on e8d9dce1cd none of cost 4 or less does (all 8,388,608 sets at level 4). The search found nothing between 5 and 13 on e8d9dce1cd. The public lower bound on
  7228cf74c3 is 2 (maxrr, MaxHS).
- Earlier plan: runs/2026-12-21-0110-maxsat-bnn was frozen 2026-12-20T23:53:08Z but never built or reviewed, because its object files lacked the leading 'v'.
- One row of a two-row claim: the other row (bnn_mnist_back_image_35_label9, 7228cf74c3606b3ef226831276a20707) is filed in its own package; each can be accepted or rejected alone.
- All answers come from exploratory searches; no answer started from a published assignment. The answer on e8d9dce1cd may not be optimal, and later results may be lower.
- Added after our review (gate amendment, panel/gate.md): meta.db has a second row, 4778dc6f6c5e740e59bc016ee7fb38b0, with the same file name as e8d9dce1cd (bnn_mnist_back_image_4_label0_adversarial_norm_inf_totalizer.wcnf), family bnn-verification, optimal_cost and best_known_cost 'unknown'. It was used only in the MSE 2026 exact track. Its header matches e8d9dce1cd's but its clause list differs (our reviewers fetched it from Zenodo record 21358014). Its lowest public value is 91 (MSE 2026 logs: EvalMaxRes printed 91; COGS printed 130 with an assignment), above ours. A reviewer found that the e8d9dce1cd assignment of this package also satisfies every hard clause of that file at cost 14. That row is not claimed: its best_known_cost is not numeric, and a published assignment (COGS, 130) already exists for it.
- Object format: object/ holds the same assignment as the frozen claim's object (sha256 ae53f5080a0a0975f4aa1b792648373a5828654003bd6ce88b281d90582becb0), written in the compact MaxSAT Evaluation form (one 0/1 character per variable) so the file stays under 1 MB (sha256 6b538681c0978397a63b2a2d476024ffdd19df0dce91550b42b497d72c39c222); how-we-built-it/convert.py does the conversion, and verify-it-yourself/verify.py reads both forms (three added lines; the reviewers checked the frozen form).

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark: M. Sakai, MaxSAT Evaluation 2020 benchmark description (proceedings p. 37) and github.com/msakai/bnn-verification; encoding after Narodytska et al., AAAI 2018. Public upper bound 25 on bnn_mnist_back_image_35_label9: github.com/nnarodytska/maxrr (isle/results_wt.txt).
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Claude Code (lead agent: search, checks, claim), Antigravity (search on version 2), a reviewer of version 2 who found the first lower answers, and three fresh reviewer subagents.
