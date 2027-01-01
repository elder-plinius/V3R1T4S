# CRITERION review: one MaxSAT instance (0ed4e0889677022a393042654bb6e01d) below its best known cost
context: fresh subagent started for this claim only

confirmed_scope: For the MaxSAT Evaluation instance gen_mult_4_6_9999.wcnf (GBD hash 0ed4e0889677022a393042654bb6e01d, family approximately-propagation-complete), whose meta.db row fetched 2027-01-01 has disqualified 'no', optimal_cost 'unknown' and best_known_cost 348, the complete assignment in object/0ed4e0889677022a393042654bb6e01d.sol.xz satisfies all 159850 hard clauses and has cost 344, strictly below 348 and below the lowest other public cost the claim lists (346), with no claim of optimality.

## The criterion, clause by clause
| requirement | what I did | result |
|---|---|---|
| meta.db row re-fetched at claim time | fetched the status source once at 2027-01-01T01:45Z (HTTP 200) | byte-identical to data/meta.db (sha256 68255bd6...) |
| disqualified 'no', optimum 'unknown', numeric B | loaded data/meta.db into sqlite | 'no', 'unknown', 348 |
| family not aes / aes-key-recovery | same row | approximately-propagation-complete: eligible |
| exact standardised file, hash equal to the row's | gbdc.wcnfhash on data/inst/ | equals the row's hash; the file's header calls itself a standardised instance, in the old format (disclosed) |
| complete assignment, all hard clauses satisfied | my own parser and checker | 11561 of 11561 variables assigned once; 159850 hard clauses, 0 violated |
| cost strictly below B, recomputed | same checker; also code/verify.py | 344 in both (11561 unit soft clauses of weight 1); 344 < 348 |
| not a preprocessed or re-encoded instance | cost computed on the original file, not on the reduced one used in the search | met |
| no published optimum or lower cost elsewhere | the MSE result tables in data/mse-results/ and the site's best-cost lists (below) | nothing credible below 348 in MSE data; the wider literature and the 346 are the NOVELTY reviewer's job and I did not check them |

In data/mse-results/ the lowest value for this file is 348 (2024 anytime, 60 s and 300 s); 2018-2020 reach 353 at best. All files in claim/SHA256SUMS verify, PREREG.md matches PREREG.sha256, and the object and checker have the hashes fixed in PREREG.md.

## The impossible 143
I fetched the best-cost lists of 2020, 2022, 2023 and 2024 from the MaxSAT Evaluation site's repository. 2020 and 2023 show 353, 2022 does not list the file, 2024 shows 143. This number is a published "lower cost" on its face, so the claim stands only if it is truly impossible. It is, by two arguments:
1. The claim's certificate. I read evidence/check_bound.py: the argument (weak duality for a covering problem) is correct, and its structural assumptions hold in my own parse (every hard clause all positive, every soft clause a distinct negated variable of weight 1). My own code gives total weight 56611, largest load 203, hence cost at least 279. evidence/check_bound.py gives the same.
2. My own simpler argument, without the claim's weights: a greedy pass finds 187 hard clauses that share no variable pairwise. Each needs its own true variable, so every assignment costs at least 187 > 143.

The statement that the same list has many values below known optima is also true: of 445 entries I could match by file name to meta.db, 49 are below the optimum recorded there. Setting 143 aside is justified by proof, not by opinion.

## Hidden quantifiers, stretched wording, null model
- One instance, one object, no "for all" statement, no claim of optimality, p1 or p2. The result is the full criterion for one instance, which is what the criterion asks for.
- No statistic is involved, so no null test is needed. As a difficulty check, a plain greedy cover costs 404, so 344 is not trivial. No chosen clause can be dropped (all 344 are needed), so the answer has no slack of that simple kind.
- The margin is small (4 below meta.db, 2 below the best other public cost) and this is stated. The criterion asks only for "strictly less".

## Are the gaps and disclosures honest?
Yes. Non-optimality, the gap to 279, the small margin, the exploratory search, the 143 entry, the old file format, and the team's earlier 345 are all stated. evidence/fresh_starts.txt agrees with the text (16 starts: 4 at 344, 3 at 345, 7 at 346, 2 at 347).

Remarks that do not affect the verdict:
- reduce.cpp and rwls2.cpp are named but are not in the claim folder, so the search, the 16 starts and "started from nothing" cannot be reproduced from it. They should go into the package. The result does not depend on them.
- The earlier 345 answer is not included, so "shares 181 of its 344 chosen clauses" is unchecked.
- The source of 346 is named in rows.csv but no log extract is included; I did not verify it.
- PREREG.md names the checker build/verify.py; the file is code/verify.py, with the same sha256.

## Verdict
The full success criterion is met for the one row, subject to the NOVELTY reviewer's search outside the MSE data.

pass: true
