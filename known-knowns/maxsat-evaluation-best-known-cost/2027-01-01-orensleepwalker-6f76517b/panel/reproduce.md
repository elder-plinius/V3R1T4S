# REPRODUCE review: oblique-decision-trees instance 8e7208ff4ec100e231c2eafa0c3bdc7d, cost 75

context: fresh subagent started for this claim only

File names are relative to claim/. My own scripts are in the reviewer's scratch folder work-reproduce.

## Definition used (quoted from REPRODUCE.md)
"`h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. [...] Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal."

I wrote a streaming C++ checker (chk.cpp) from this text and ran it before opening code/verify.py. It rejects repeated or missing variables, literals on unassigned variables, malformed lines, and any broken hard clause.

## The one row

| check | found | result |
|---|---|---|
| variables | object/8e7208ff4ec100e231c2eafa0c3bdc7d.sol.xz assigns 1..15937 once each; the highest variable in the formula is 15937 | ok |
| hard clauses | 10,610,998 read, 0 broken | ok |
| soft clauses | 8,200, all of weight 1; 75 falsified | ok |
| cost | 75, equal to `ours` in rows.csv | ok |
| order | 75 < public_best 125 <= best_known_cost 125 | ok |
| data/meta.db row | family oblique-decision-trees, optimal_cost unknown, best_known_cost 125, disqualified no, unsat no, submitted_as oblique_dt_heart_d3.wcnf | ok |
| identity | gbdc.wcnfhash of the data/inst file = 8e7208ff4ec100e231c2eafa0c3bdc7d | ok |
| SHA256SUMS | 74 of 74 entries OK; the only other file is SHA256SUMS itself | ok |
| PREREG.md | matches PREREG.sha256; the code/verify.py hash quoted there matches | ok |

In the data/mse-results files the lowest printed value for this hash is 125 (2026 anytime, 1707 s), consistent with public_best. I did not search for other public results; that is the novelty role.

## Corrupted objects
My checker rejected all seven:
- three single-variable flips: 1, 1 and 2 broken hard clauses, costs 76, 75 and 76
- last variable removed
- a variable removed from the middle
- variable 1 given twice with opposite signs
- all signs reversed: 883,088 broken hard clauses

## The authors' checker
code/verify.py with arguments 75 and 125 printed `hard 10610998 broken 0 soft 8200 cost 75` and PASS, the same counts as mine. On one of my flipped objects (cost still 75, one broken hard clause) it printed FAIL, also in agreement.

## The readable tree
- heart.csv, downloaded as REPRODUCE.md says, has the stated sha256 (ddb2996b...); 1025 rows, 302 of them distinct.
- evidence/eval_tree.py: 75 errors, 92.68%.
- My own code, exact arithmetic: 75 errors, accuracy 0.92683, same leaf counts.
- evidence/object_to_tree.py: the object and evidence/tree.json agree on 7 feature pairs and 7175 patient sides.
- Extra check of my own: in the soft clauses, each of the 1025 patients has one class, and it equals the heart.csv target for all 1025. The single leaf variable set for each patient is the leaf the tree sends that patient to, for all 1025. The patients with a falsified soft clause are exactly the 75 the tree misclassifies, one clause each. So the cost is the number of misclassified patients, as claimed.

## Not checked
- The search was not rerun: its programs (odt.cpp, totree.py and others named in provenance/README.md) are not in the claim folder. The statements about it (61 restarts, 3 ending at 75) and the earlier answer of cost 114 are therefore unverified. The result does not depend on them.
- I used the saved data/meta.db and did not fetch it again.
- The published accuracies quoted in CLAIM.md were not checked here.
- code/fetch.py and code/zero.py were not run; no claimed value depends on them.

## Verdict
The row passes every check; no mismatch and no missing object.

pass: true
