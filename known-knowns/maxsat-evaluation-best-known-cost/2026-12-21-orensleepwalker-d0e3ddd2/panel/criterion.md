# CRITERION review: maxsat-evaluation-best-known-cost, family atcoss (atcoss_mesat_15, atcoss_sugar_15), claim version 2
context: fresh subagent started for this claim only

## What I read
claim/target.md, CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, provenance/README.md, evidence/bound.py, evidence/timeouts.py, evidence/timeouts.txt, the four evidence/*.log files, evidence/old-evaluations/* (the 2016 complete-track table and both maxino16 READMEs I opened myself), data/metadata.md (field definitions). I also read the kit rules (RULES.md, SUBMIT.md) and the bank entry for maxsat-evaluation-best-known-cost in bank/targets.json. claim/target.md matches the bank entry's success_criterion, partial_wins and pitfalls word for word.

## The criterion, split into its quantifiers
For ONE instance: (a) meta.db re-fetched at claim time: disqualified 'no', optimal_cost 'unknown', numeric best_known_cost B, family not aes/aes-key-recovery; (b) an assignment to the standardised WCNF whose GBD hash equals the row's hash; (c) complete; (d) satisfies every hard clause; (e) falsified soft weight < B; (f) recomputed by an independent checker; (g) no published optimum or lower cost elsewhere (MSE proceedings, solver papers); (h) not a cost on a preprocessed or re-encoded instance.

## Checks, and how I ran them
- `sha256sum -c SHA256SUMS`: all OK. PREREG.sha256 matches PREREG.md. code/verify.py's sha256 (50061f19...) is the one PREREG.md fixes. The two object hashes match PREREG.md.
- (a) I loaded data/meta.db into an in-memory sqlite with Python. I also re-fetched meta.db myself with one plain request (HTTP 200). It is byte-identical to data/meta.db (sha256 68255bd6...), so the rows have not moved.
- (b) `gbdc.wcnfhash` on data/inst/<hash>.wcnf.xz returns the row's hash for both files. Both files are in the new format (no p line, 'h' hard lines) and start with the "Standarized MaxSat Instance" header.
- (c)–(f) I wrote my own streaming checker (work-criterion/mycheck.py) before running code/verify.py. It checks that every variable 1..n appears exactly once, that n equals the largest variable in the instance, that every hard clause has a true literal, and it sums the weights of falsified soft clauses. Afterwards code/verify.py printed PASS for sugar_15.
- (g) I checked the "lower published number" question myself. The 2016 table's legend reads: "S Solution {OPT | UNSAT | UNKNOWN | N/A}", "O Best solution found", "T CPU time (TO for Time Out)". The atcoss_mesat_15 row prints maxino16-c10 O = 10 and maxino16-dis O = 10, both with S = N/A and T = TO. I wrote my own parser that uses one table at a time (not the cross-table optima of timeouts.py) and compared each timeout O value with the optimum proved by other solvers in the same table:
  - 2014 Eva500a: below 42, equal 8, above 0.
  - 2016 maxino16-c10: below 27, equal 2, above 0.
  - 2016 maxino16-dis: below 50, equal 2, above 0.
  The cost of a real assignment can never be below the optimum. So for these two solvers the "best solution found" column is shown in dozens of cases not to be the cost of any assignment. It behaves exactly like a lower bound. This agrees with evidence/timeouts.txt.
- I reran evidence/bound.py at K = 9 on both files (nice 15, under 2 GB, about 340 MB peak). Both print "UNSAT: no such assignment" (sugar_15 105 s, mesat_15 81 s; logs in work-criterion/). I read bound.py: it adds the hard clauses as read, asserts that every soft clause is a weight-1 unit, and adds "at most K of the negated soft literals true" with a sequential counter. That encodes cost ≤ K correctly. So the printed Eva500a values 7 and 5 cannot be costs of these files. maxino16's 10 is exactly the lower bound that UNSAT at 9 implies, which is what a core-guided solver that stalled at LB 10 would print. The thesis's "optimum 4 for instance 15" is likewise impossible on these files, so it is not a published optimum of these files. This rests on unchecked CaDiCaL verdicts, as the claim states. I did not verify a proof.
- (h) provenance/README.md says the sugar_15 object came from Loandra with preprocessing. That does not matter here: the object I checked is a complete assignment to the original standardised file, and the cost is computed on that file.

## Row by row
| row | (a) meta.db | (b) hash | (c) complete | (d) hard broken | my cost | B | (e) | (g) lower published number? | row verdict |
|---|---|---|---|---|---:|---:|---|---|---|
| b95022969e00a1317f9cd318f05edaf7 (atcoss_mesat_15) | atcoss, 'no', 'unknown', 40 | equal | 465243 vars, each once | 0 of 1600126 | 20 | 40 | 20 < 40 | printed 7 (Eva500a 2014, TO) and 10 (maxino16 ×2, 2016, TO); both shown to be lower-bound outputs, 7 impossible | meets the criterion |
| 0c4122e04221baafe839e46864b7cf9f (atcoss_sugar_15) | atcoss, 'no', 'unknown', 28 | equal | 55429 vars, each once | 0 of 743965 | 20 | 28 | 20 < 28 | printed 5 (Eva500a 2014, TO) and 10 (maxino16 ×2, 2016, TO); same reasoning, 5 impossible | meets the criterion |

Both rows have 300 or 301 soft clauses, all weight-1 units, and soft and hard counts match rows.csv. Falsified softs: sugar_15 variables 1–20, mesat_15 variables 41234–41253. This fits the unary penalty counter CLAIM.md describes.

## Hidden quantifiers and stretched definitions
1. "published ... lower cost" (main risk). The official MSE 2016 table literally prints "Best solution found = 10" for both files, and 10 < 20. Version 2 changed the novelty rule after these tables were found, so that only numbers "that can be the cost of an answer" count. That change was made after the evidence was seen and it saves both rows, so I treated it with suspicion.
   I accept it for three reasons:
   - The criterion's "cost" means the falsified weight of an assignment.
   - For these two solvers the column demonstrably does not hold such costs: they are below proven optima in 42 of 50, 27 of 29 and 50 of 52 comparable cases, and never above.
   - On these very files the printed 10 matches the independently established lower bound.

   The change is disclosed, frozen in PREREG.md before review, and CLAIM.md tells the reader plainly to reject both rows if they count maxino16's 10 as a cost. That is honest.
   Residual: 10 is not proved impossible, but no assignment of cost 10 is public. Small overstatements:
   - CLAIM.md cites "the authors' own notes on maxino16". The READMEs only describe a core-based algorithm. They say nothing about printing bounds.
   - CCLS2akms, a solver whose printed values should be true costs, is below a "proved optimum" in 4 cases. This shows the old tables or cross-year file identity are not perfect. It does not change the 50:0-scale pattern.
2. "elsewhere (MSE proceedings, solver papers)". The 2015 per-file tables are not archived. This gap is stated in CLAIM.md and PREREG.md, and the novelty reviewer covers it. It does not change a criterion reading of the evidence submitted.
3. Re-fetch at claim time: done by me, unchanged.
4. Partial wins: none claimed. A full win is claimed per row, and p1/p2 are correctly disclaimed. Neither row is a p2 case, since both have a numeric B.
5. Null model: not applicable. The decision is a deterministic check of explicit assignments against a published number, with no statistic involved. A trivial "null" object cannot be confused with the claim: the falsified count is computed, not asserted.
6. Bundling: kit/RULES.md rule 4 says "One object or table cell per claim". This claim bundles two objects. PREREG.md records the project lead's 2026-12-17 decision ("one claim per small family"), and each row is stated and checkable on its own. I judge the bundling honest. Each row would pass alone. Packaging under SUBMIT.md ("one object or table cell per package") will still need one package per row.
7. Subsumption: no row of this claim is in another claim, per CLAIM.md. Beating B is a genuine improvement on the stored best_known_cost: 40 → 20 and 28 → 20.

## confirmed_scope
confirmed_scope: For each of the two MaxSAT Evaluation instances atcoss_mesat_15 (GBD hash b95022969e00a1317f9cd318f05edaf7, best_known_cost 40) and atcoss_sugar_15 (GBD hash 0c4122e04221baafe839e46864b7cf9f, best_known_cost 28) in meta.db as fetched 2026-12-21, the claim supplies a complete assignment to the standardised WCNF that satisfies every hard clause and has cost 20; no public number we know of below 20 is the cost of an actual assignment for these files, and that rests on the stated reading of the 2014/2016 timeout values and on unproved SAT verdicts that cost 9 or less is impossible.

pass: true
