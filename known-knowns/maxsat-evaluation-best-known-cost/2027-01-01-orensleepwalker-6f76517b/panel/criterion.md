# CRITERION review: oblique_dt_heart_d3.wcnf, cost 75 against best known cost 125

context: fresh subagent started for this claim only

Files are named relative to claim/. I read target.md, CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, the code and evidence scripts, the kit rules and the bank entry. target.md carries the bank's success criterion and partial wins unchanged in substance.

## The criterion, clause by clause (single row 8e7208ff4ec100e231c2eafa0c3bdc7d)

| Clause | What I did | Result |
|---|---|---|
| meta.db row re-fetched at claim time | Fetched the live file 2027-01-01, about 01:44 UTC, HTTP 200; loaded it into sqlite | sha256 68255bd6... , identical to data/meta.db. Row: family oblique-decision-trees, disqualified 'no', optimal_cost 'unknown', best_known_cost 125. Met |
| Family not aes / aes-key-recovery | Same row | Met |
| Standardised WCNF with the row's hash | gbdc.wcnfhash on data/inst/; also downloaded the archive member again with code/fetch.py | Hash equal; downloaded file byte-identical (sha256 65138548...). Met |
| Complete assignment, every hard clause true | My own C++ checker, written from the format definition | 15,937 variables, each assigned once; 10,610,998 hard clauses, 0 broken. Met |
| Falsified soft weight strictly below B | Same checker, all 8,200 soft clauses | Cost 75 < 125. Met |
| Not a preprocessed or re-encoded instance | The check runs on the original file | Met |
| No published optimum or lower cost elsewhere | Read the source paper (IJCAI 2025, 2558-2565) and the MSE 2026 tables in data/mse-results | No optimum and nothing at or below 75 found. Met as far as I checked; the wide search belongs to NOVELTY |

Other checks: SHA256SUMS and PREREG.sha256 verify. code/verify.py prints PASS. Flipping variable 1, 8000 or 15937 breaks hard clauses in each case, so my checker does reject bad assignments. The MSE 2026 tables give 125 as the lowest cost (1707 s anytime track); no exact solver finished.

## Meaning of the cost

evidence/eval_tree.py on heart.csv (sha256 as stated) gives 1025 rows, 75 errors, 92.68%. evidence/object_to_tree.py confirms that the object and evidence/tree.json agree on all 7 feature pairs and all 7,175 patient sides. So "75 misclassified rows, training error" is right. The data have only 302 distinct rows out of 1025; CLAIM.md says that many rows are repeated and that each counts.

## Comparison with the source paper

I extracted the paper's text. Table 1: Heart has 1025 examples, 13 features, 2 classes, so it is the same data size as this file (the separate "Heart 60+" set has 309). Table 2 is headed training accuracy, so it is the same measure. Row Heart, d=3: HHCART 82.0%, IAI 88.7%, NuWLS 85.6% (5 min) and 85.9% (1 h), no result for the exact methods. CLAIM.md quotes all four correctly, and 92.68% is above all of them.

Converted to errors on 1025 rows: 88.7% is 116; 85.9% is 145; 85.6% is 148; 82.0% is 184 or 185.

Two remarks, neither changing the verdict:
1. "About 145 errors" is given for both MaxSAT figures. It fits the 1 hour run; the 5 minute run is 148.
2. IAI's 116 errors is below 125. The paper does not say whether IAI was held to two features per split, so it is unknown whether that tree fits this file. If it does, the best public value is 116, and the margin is 41 (35%), not the 50 (40%) in the table. CLAIM.md discloses the 116 and the doubt, but the table and the "below_public" columns of rows.csv use 125. The 50 / 40% should be read as the margin over the MSE value. I read "lower cost elsewhere" as lower than the claimed cost; 75 beats 116 either way.

## Hidden quantifiers, null model, subsumption

- The criterion asks for one instance; one is given. No bundling.
- No null test is needed: an explicit object is checked deterministically against a published number.
- p1 and p2 are not claimed, correctly. Optimality is not claimed, correctly.
- 125 to 75 is not a marginal change. The claim openly says the instance is easy for a search made for trees and that 75 may not be optimal. This limits how impressive the result is, not whether the criterion is met.

## Honesty of gaps and disclosures

PREREG.md says plainly that the object was found before the plan was frozen; the plan fixes only the checks. The stated gaps (no optimality proof, MSE 2026 descriptions not public) are fair. I could not check from the package: the restart counts (61 restarts, 3 at 75), the earlier own answer of 114, the lowest cost in the solver logs, and the list of other repositories compared. The search program is not in the package. None of these is needed for the criterion.

confirmed_scope: For the MaxSAT Evaluation instance with GBD hash 8e7208ff4ec100e231c2eafa0c3bdc7d (oblique_dt_heart_d3.wcnf, family oblique-decision-trees), object/8e7208ff4ec100e231c2eafa0c3bdc7d.sol.xz is a complete assignment to the standardised WCNF that satisfies all 10,610,998 hard clauses and has cost 75, strictly below the best_known_cost of 125 listed in meta.db (optimal_cost 'unknown') as fetched on 2027-01-01, with no claim that 75 is optimal.

pass: true
