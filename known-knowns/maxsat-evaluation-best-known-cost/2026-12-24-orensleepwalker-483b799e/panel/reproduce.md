# REPRODUCE review: maxsat-bnn3 (2 bnn-verification rows below best_known_cost)
context: fresh subagent started for this claim only

Role: REPRODUCE. Only claim/ (read-only) and my scratch folder panel/work-reproduce/ were used. One process at a time, all under `nice -n 15`; no solver was started.

## Definition used (quoted) and my own checker
From claim/REPRODUCE.md step 3: "lines starting with 'c' are comments. New format: `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Old format: header `p wcnf <vars> <clauses> <top>`; a clause of weight >= top is hard. ... Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal." Step 5: "every variable assigned exactly once, every hard clause satisfied, cost equal to `ours`, `ours` < `public_best` <= `best_known_cost`." From claim/target.md success_criterion: "a complete assignment to the standardised WCNF ... (GBD hash equal to the row's hash) that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B".

I wrote panel/work-reproduce/mycheck.cpp (C++, streaming, 128-bit cost) from that text BEFORE opening claim/code/verify.py. It rejects: non-`v`/non-comment lines in the object, a variable assigned twice, a clause naming an unassigned variable, any variable 1..maxvar unassigned or any assigned beyond maxvar, clauses without a closing 0, zero/negative weights. It reads both formats. Toy tests (new and old format: good, broken hard, missing variable, duplicate variable) all gave the hand-computed verdicts and costs.

## Checks, row by row

| check | 7228cf74c3 | e8d9dce1cd |
|---|---|---|
| instance fetched with code/fetch.py (Zenodo 21283148) | 2020.zip | unknown.zip |
| instance sha256 = rows.csv instance_sha256 | yes (6319010f...) | yes (93acb774...) |
| gbdc.wcnfhash(instance) = row hash | yes | yes |
| object sha256 = rows.csv object_sha256 | yes (8f6aad4a...) | yes (ae53f508...) |
| my checker: variables assigned / missing / duplicate | 1,825,402 / 0 / 0 | 1,825,401 / 0 / 0 |
| hard clauses / broken | 132,682,525 / 0 | 132,682,524 / 0 |
| soft clauses / falsified | 160 / 3 | 159 / 13 |
| cost (mine) | 3 | 14 |
| = ours in rows.csv | yes (3) | yes (14) |
| counts = rows.csv variables, hard_clauses, soft_clauses | yes | yes |
| ours < public_best <= best_known_cost | 3 < 25 <= 30 | 14 < 85 <= 85 |
| meta.db (data/meta.db, fetched 2026-12-24T15:31:19Z): family, disqualified, optimal_cost, best_known_cost | bnn-verification, no, unknown, 30 | unknown, no, unknown, 85 |
| code/verify.py | hard 132682525 broken 0 soft 160 cost 3, PASS | hard 132682524 broken 0 soft 159 cost 14, PASS |

Both rows meet the criterion: disqualified 'no', optimal_cost 'unknown', numeric best_known_cost, family not aes/aes-key-recovery. For e8d9dce1cd the meta.db family is 'unknown'. This matches rows.csv and the CLAIM.md disclosure, and it does not affect eligibility. The variable counts also match the instances' own std_wcnf header comments (nvars 1825402 / 1825401, nhards, nsofts).

Public costs, checked against the saved data only. data/mse20-incomplete-weighted-best.csv gives 85 for binaryNN-bnn_mnist_back_image_4_label0. data/mse-results/2020-incomplete-weighted-300s.csv gives a best of 85 for e8d9dce1cd (others 91). data/mse-results/2021-incomplete-weighted-*.csv gives a best of 30 for 7228cf74c3 (Open-WBO-inc-bmo-satlike; 33 from another solver), and the 2021 complete track has no cost. I did not check the external value 25 (maxrr) or the literature; that is for the NOVELTY reviewer. Even so, ours is below it.

SHA256SUMS: `sha256sum -c` gave all 83 entries OK, and the list covers every file in claim/ except SHA256SUMS itself. I re-ran it at the end: still all OK, so claim/ was not changed.

## Corrupted objects (made by me from the row-1 object, checked against the real 7228cf74c3 instance)
- c1: flip variable 1825245 (makes one falsified soft clause true). Mine: INFEASIBLE (2 hard clauses broken, cost 2). code/verify.py: broken 2, FAIL.
- c2: drop the last literal. Mine: REJECT (unassigned variable).
- c3: add a second, opposite literal for variable 5. Mine: REJECT (assigned twice).
- c4: flip variable 1. Mine: INFEASIBLE (201 hard clauses broken).
- c5: flip variable 1825246. Mine: feasible but cost 4, which is not ours = 3, so the row check fails.
Outputs: panel/work-reproduce/corrupt_results.txt and verify_py_c1.txt.

## Determinism
Two independent implementations gave identical counts and costs on both rows: mine (about 31 s per file) and code/verify.py (about 4 min per file). The objects are explicit assignments, so no search or randomness is involved in the check.

## Not checked by me
Novelty against the literature and the external maxrr value, and the provenance model-check claims (no-cost-2 / no-cost-4 enumeration). The claim states those as evidence, not proof, and they are not part of the criterion.

## Verdict
Both rows reproduce exactly: valid complete assignments, every hard clause satisfied, costs 3 and 14 equal to 'ours', strictly below best_known_cost (30, 85) and the stated best public costs (25, 85). The hashes, meta.db rows, SHA256SUMS and the authors' checker all agree. No mismatch found.

pass: true
