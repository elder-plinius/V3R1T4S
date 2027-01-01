# REPRODUCE review: one MaxSAT instance (259e7a54b91f75603b7491788012096f)
context: fresh subagent started for this claim only

File names are relative to claim/. My own scripts are in work-reproduce/ next to this report.

## Definition used
From target.md: "a complete assignment to the standardised WCNF (...) that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B, recomputed by an independent checker."
From REPRODUCE.md: "clauses of weight top or more are hard, all others soft ... Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal."
I wrote my checker (my.py) from these before opening code/verify.py.

## The one row
| check | result |
|---|---|
| instance as parsed | 104179 variables, top 42596742377932808, 7508608 hard and 47573 soft clauses; equals rows.csv and the file's own header |
| object/259e7a54b91f75603b7491788012096f.sol.xz | every variable 1..104179 assigned exactly once |
| hard clauses | 0 of 7508608 falsified |
| cost, my checker | 726263903181897, exactly `ours` |
| order | 726263903181897 < 732829487196577 (`public_best`) <= 732829487196577 (`best_known_cost`); difference 6565584014680 = 0.8959% |
| data/meta.db row | family single-cell-dna-sequencing, disqualified no, optimal_cost unknown, best_known_cost 732829487196577, unsat no |
| gbdc.wcnfhash of the instance | 259e7a54b91f75603b7491788012096f, equal to the row's hash |
| public_best in data/mse-results | the lowest cost listed for this file in any of the CSV files is 732829487196577 (PASMaxSAT-c, 2026 anytime weighted, all three limits) |
| SHA256SUMS | all 114 entries OK; it lists every other file in the folder. PREREG.sha256, and the object, board and verify.py hashes in PREREG.md, also match |
| code/verify.py, run as described | "hard 7508608 broken 0 soft 47573 cost 726263903181897", PASS: the same as mine |

Second, independent view (tree.py): I decoded the file to its 500 x 100 matrix (39329 zeros, 8244 ones, 2427 missing). The object's matrix has no three-gamete conflict, so it fits a perfect phylogeny. It flips 345 zeros (weight 820698001835) and 354 ones (weight 1251760148443), which again sums to 726263903181897.

## Corrupted objects
My checker rejected all 15 corruptions: last variable dropped; a variable repeated; a variable out of range; a contradicting literal; missing 'v'; all variables false (39329 hard clauses broken); eight single random flips (1 to 45 hard clauses broken); and one deliberately falsified hard clause.

## evidence/px_table.py
Rerun: output byte-identical to evidence/px_table.log. My own parser (logs.py) of the 27 logs and the 2026 result files gives the same last values, crossover marks, assignment marks and verdicts in all 27 rows, and the same counts: 20 judged runs that ended on a crossover value, 20 incorrect, 3 below a known optimum (two files with known optimum, six runs). The 2026 anytime weighted result files list exactly 9 files of the family, so 27 logs is complete for this solver. The 363 broken hard clauses of the 60 s run come from the authors' script, whose clause test I read and found correct; I did not recompute that number with my own code.
The 1707 s log prints 726139624307754, which is 124278874143 below ours, and prints no assignment. This is disclosed correctly. It remains unproved whether a valid assignment of that cost exists.
code/zero.py: prints IMPOSSIBLE (hard clause -50001 -50002 -50003 violated, pass 3), as claimed.

## Finding: one supporting sentence is not confirmed
CLAIM.md says the seven starts of the authors' search were "each from nothing with its own seed". The end values and the count (5 of 7 at 726263903181897, none lower) agree with evidence/independent_starts.csv and evidence/starts/. But "from nothing" is not shown by the logs, and they give reason to doubt it:
- all seven logs (six _s1_ logs and cold_start_20270101.err) open with the same line, INIT cost=730798455337680, before any search. That is already below the best public cost;
- _s1_w0, _w1 and _w2 then report an improvement labelled WARM_POLISH;
- the _s2_ logs, which the claim says started from a given answer, show that answer in the same INIT field;
- no log records a seed.
The INIT value might be a fixed construction made by the program, or it might be a saved earlier assignment. The search program is not in the folder, so I cannot tell. Six simple deterministic tree constructions of my own gave 742926420966883 to 787616949688402, not the INIT value; this does not settle it. The same words, "from nothing", are in provenance/README.md and PREREG.md.
The authors should explain the INIT value, or reword these sentences, before filing. Until then the seven runs should not be counted as independent starts.
This does not affect the verdict: the result is an explicit assignment, and its validity, cost and comparison do not depend on how it was found. CLAIM.md itself says that the starts prove nothing.

## Not checked
The live meta.db (I used the saved copy); the quoted solver source code and whether the logs equal those in the Zenodo archive (neither archive is in the folder); the other public collections named in CLAIM.md; the earlier reviewers' measurements; the "about 9 minutes" of the _s2_ runs (their logs hold no times).

## Verdict
The single row is confirmed: valid assignment, exact cost, strictly below the best known and best public cost in the saved files. The "from nothing" wording is unconfirmed and should be fixed or explained.

pass: true
