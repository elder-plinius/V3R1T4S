# MaxSAT Evaluation: atcoss_mesat_15 below its best known cost (20 against 40)

## What
For each of the two MaxSAT Evaluation instances atcoss_mesat_15 (GBD hash b95022969e00a1317f9cd318f05edaf7, best_known_cost 40) and atcoss_sugar_15 (GBD hash 0c4122e04221baafe839e46864b7cf9f, best_known_cost 28) in meta.db as fetched 2026-12-21, the claim supplies a complete assignment to the standardised WCNF that satisfies every hard clause and has cost 20; no public number we know of below 20 is the cost of an actual assignment for these files, and that rests on the stated reading of the 2014/2016 timeout values and on unproved SAT verdicts that cost 9 or less is impossible.

This is one of two open atcoss instances that we claim, each in its own package; the other, atcoss_sugar_15 (0c4122e04221baafe839e46864b7cf9f), is in a separate package. The file encodes a monthly shift schedule for air traffic controllers (atcoss = air traffic controller shift scheduling; submitted to the MaxSAT Evaluation 2014 by Mirko Stojadinovic). Every soft clause is a unit clause of weight 1, and the cost of an assignment is the schedule's penalty. mesat and sugar most likely name the two SAT encoders (the author's meSAT and Sugar) that turned the same schedule instance into a file; we could not confirm that the two files encode different problems (our claim as frozen said they do; corrected after our review). If sugar_15's best public cost of 28 carried over to mesat_15, ours (20) is still below it.

| instance (GBD hash) | file (MSE name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| b95022969e00a1317f9cd318f05edaf7 | atcoss_mesat_15 | 40 | 40 | **20** | 50.0000% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 2 MB of instance files, which are not redistributed here. The file has under 2 million hard clauses; allow a few minutes on a laptop.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2026-12-21T11:22:22Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. All 1 rows have optimal_cost 'unknown' and are not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; anything about the problem behind the file beyond the cost of the given file; any search method as new.
Known gaps: the per-file tables of the 2015 evaluation, which used this file, are not archived (only summary pages are), so 2015 values are unknown to us. It is not proved that cost 10 is impossible; the printed 10 of maxino16 (2016) is judged from the evidence under Disclosures. The bound on cost 9 rests on SAT solver verdicts without a checked proof file.

## Disclosures
- Older published numbers below ours. meta.db and data/mse-results do not cover the evaluations of 2014 to 2016, which used both files. Their per-file tables (Wayback Machine copies in how-we-built-it/evidence/old-evaluations) print, below our 20:
  | evaluation, solver | atcoss_mesat_15 | atcoss_sugar_15 | status in the table |
  |---|---:|---:|---|
  | 2014 complete track, Eva500a | 7 | 5 | S = N/A, T = TO (timeout) |
  | 2016 complete track, maxino16-c10 and maxino16-dis | 10 | 10 | S = N/A, T = TO (timeout) |

  We do not count these as costs, for two reasons:
  1. 5 and 7 are impossible. No assignment with cost 9 or less exists on either file (how-we-built-it/evidence/bound.py: the original file's hard clauses plus 'at most 9 soft clauses falsified', UNSAT by CaDiCaL 1.9.5 in about a minute each; logs how-we-built-it/evidence/mesat15_k9.log, sugar15_k9.log; control logs: with our object assumed, the same script gives SAT at 20 and UNSAT at 19). A second encoding, which uses the chain of 299 implications between the soft literals already in the files, gave UNSAT for every bound from 5 to 9 with CaDiCaL 3.0.0 on both files.
  2. The numbers these solvers print on a timeout behave as lower bounds, not as costs of answers. In the two tables, over the files whose optimum another solver proved, their timeout values are below the optimum in 128 cases (Eva500a 50, maxino16-c10 28, maxino16-dis 50), equal in 12 and above in none. The cost of an answer is never below the optimum. Of the 39 other solver entries with such values, 37 are never below the optimum; the other two are CCLS2akms (2014 and 2016), below it in 4 cases of 1,021 (how-we-built-it/evidence/timeouts.py, timeouts.txt). Both are core-guided or core-based solvers, which raise a lower bound from below; the maxino16 READMEs in how-we-built-it/evidence/old-evaluations only describe its core-based algorithm; they do not say what a value printed on a timeout means (corrected after our review: the claim as frozen said these notes support the lower-bound reading).
  So 10 agrees with our own lower bound of 10 on both files. This is strong evidence that nobody reported an answer of cost 10, not a proof, and 10 itself is not excluded: three solver runs of 45 minutes per file (CaDiCaL and Kissat) on 'cost at most 10' ended without a verdict, while 'at most 9' takes about a minute. That jump could mean that 10 is attainable, or only that the bound is hard to prove. No assignment behind the printed values is public as far as we know.
  The other values in these tables are 301 and 2000 (mesat_15) and 75, 124, 136, 157 and 2000 (sugar_15), all above ours. The incomplete tracks of 2014 and 2016 list both files without any value.
- Version 2 (2026-12-21). Version 1, with the same two objects, was built on 2026-12-18 and never reviewed. It did not know the 2014 and 2016 values. Its novelty rule would have dropped a row for any public number at or below ours; version 2 counts only numbers that can be the cost of an answer, and states the reason above. A reader who counts maxino16's 10 as a published cost should reject both rows.
- Compared with: MSE results 2017-2026, the official best-cost lists of 2020, 2022 and 2023 (40 for mesat_15; 28 or 39 for sugar_15), the 2014 and 2016 tables above, RELAY (github.com/Abrar2652/RELAY), SATLC, SGAT-MS, and the solver logs in github.com/jmhmaxsat/DeepDist,
  jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT and CheungYuyam/SCOPE-MaxSAT, and the costs in teemukoukkari/distributed-core-boosting commit 0ba1672; RELAY, DeepDist, HistLS, AAAI25-MaxSAT, SCOPE-MaxSAT and distributed-core-boosting have no later commit on 2026-12-21; SATLC and SGAT-MS were last checked on 2026-12-18.
- The thesis (Stojadinovic 2016, Table 4.4) lists a best value of 4 for its instance 15, marked as a proven optimum. It does not apply to these files: on both files no assignment with cost 9 or less exists (first point). The thesis's numbers and the MSE files differ in other instances too (MSE best vs thesis value: instance 4 30/28, instance 5 10/6, instances 2 and 3 50/52, instance 10 13/16; instances 6, 14, 18, 19 agree), so its weights or rules are not always those of the files. A bound check of the same kind on sugar_05 (cost at most 6) did not finish within an hour, so that pair is left unexplained.
- One row of a two-row claim: the other row (atcoss_sugar_15, 0c4122e04221baafe839e46864b7cf9f) is filed in its own package; each can be accepted or rejected alone.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark description: MSE 2014 benchmark submission by M. Stojadinovic; problem and encodings: Stojadinovic, PhD thesis, University of Belgrade, 2016. Older evaluation tables: http://www.maxsat.udl.cat (Wayback Machine copies).
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Claude Code (lead agent: search on mesat_15, checks, claim), Antigravity (search on sugar_15), and three fresh reviewer subagents.
