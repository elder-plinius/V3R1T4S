# REPRODUCE review: one MaxSAT instance of the family approximately-propagation-complete (cost 344)
context: fresh subagent started for this claim only

Files are named relative to claim/. My scratch scripts are in work-reproduce/ next to this report.

## Definition used
From target.md: "a complete assignment to the standardised WCNF (...) that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B, recomputed by an independent checker."
From REPRODUCE.md (old format): "a header `p wcnf variables clauses top`; clauses of weight top or more are hard, all others soft", and "Cost = total weight of soft clauses without a true literal."

I wrote my checker (mychk.py) from this before opening code/verify.py or evidence/check_bound.py. Its first run stopped with a parse error, because it did not treat the lines `c{`, `c}` and `c---` as comments. I changed that one test, still before opening the authors' code; nothing else was changed.

## The one row: 0ed4e0889677022a393042654bb6e01d

| check | result |
|---|---|
| SHA256SUMS | all 76 entries OK, before and after my runs; the folder has 77 files, the other one being SHA256SUMS itself. PREREG.sha256 OK. Object, instance and code/verify.py hashes equal those in rows.csv and PREREG.md |
| instance | header 11561 variables, 171411 clauses, top 11562; counted 159850 hard + 11561 soft = 171411. Every hard clause has only positive literals; every soft clause is one negated variable of weight 1 |
| each variable assigned exactly once | yes, 1..11561 |
| hard clauses falsified | 0 of 159850 |
| cost | 344, equal to `ours` (344 true variables) |
| order | 344 < 346 (public_best) <= 348 (best_known_cost) |
| data/meta.db row | family approximately-propagation-complete, disqualified no, optimal_cost unknown, best_known_cost 348 |
| live meta.db, fetched 2027-01-01T01:50Z | byte-identical to data/meta.db (sha256 68255bd6...) |
| gbdc.wcnfhash of the instance | 0ed4e0889677022a393042654bb6e01d, equal to the row's hash |
| code/verify.py with 344 348 | "hard 159850 broken 0 soft 11561 cost 344", PASS; same numbers as mine. Two runs gave identical output. With expected cost 343 it prints FAIL |

Extra check: each of the 344 chosen clauses is necessary, i.e. setting any single one to false breaks a hard clause.

The MSE result files in data/mse-results show 348 as the lowest cost for this instance (2024 anytime tracks), as CLAIM.md says.

## Corrupted objects I made

| corruption | my checker | code/verify.py (344 348) |
|---|---|---|
| first true variable set to false | 1 hard clause violated | FAIL |
| a middle true variable set to false | 8 hard clauses violated | FAIL |
| one extra variable set to true | feasible, but cost 345, not 344 | FAIL |
| last variable missing | rejected | FAIL |
| a variable assigned twice | rejected | FAIL |
| all variables false | 159850 hard clauses violated | FAIL |
| one variable too many | rejected | FAIL |

## Lower bound 279
Argument, re-derived: cost = number of true variables. Give clause c a whole-number weight y_c >= 0, with S = sum of y_c and M = the largest sum of y_c over the clauses containing one variable. In a feasible assignment every clause contains a true variable, so S <= sum over true variables of their loads <= M * (number of true variables). Hence cost >= S/M, rounded up. This is valid, and it needs exactly the structure found above (positive hard clauses, unit negative soft clauses of weight 1, one per variable).

My own script (mybound.py, written before reading theirs) gives, from evidence/weights.csv: 2265 weighted clauses, S = 56611, M = 203, S/M = 278.87, so at least 279. evidence/check_bound.py prints the same numbers, and its output is identical to evidence/check_bound.log. Its code checks the needed structure, except that it does not reject a repeated row in weights.csv; I checked that there is none.
The bound shows that 143 is impossible for this file. It does not show 344 optimal, and the claim does not say so.

## Not confirmed here (none affects the cost)
- The public best of 346 is taken from rows.csv; the source log is not in the claim folder. That is for the NOVELTY reviewer. The bank's own bar is 348.
- The search programs (reduce.cpp, rwls2.cpp) are not in the folder, so the search and the 16 fresh starts cannot be rerun from it. The saved text evidence/fresh_starts.txt does agree with CLAIM.md: 4 of 16 reached 344, the rest 345 to 347.
- The earlier own answer of 345 and its overlap of 181, and the 2024 best-cost list with 143, are not in the folder either.
- I did not rerun evidence/mkbound.py (the weights are checked directly, so how they were found does not matter), code/zero.py (implied by the bound) or code/fetch.py.

## Verdict
The object, its cost of 344, the board row, the instance identity and the lower bound all reproduce with independent code. No mismatch, missing object or non-determinism was found.

pass: true
