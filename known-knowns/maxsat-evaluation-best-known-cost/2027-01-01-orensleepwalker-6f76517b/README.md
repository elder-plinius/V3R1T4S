# MaxSAT Evaluation: oblique-decision-trees oblique_dt_heart_d3 below its best known cost (75 against 125)

## What
For the MaxSAT Evaluation instance with GBD hash 8e7208ff4ec100e231c2eafa0c3bdc7d (oblique_dt_heart_d3.wcnf, family oblique-decision-trees), object/8e7208ff4ec100e231c2eafa0c3bdc7d.sol.xz is a complete assignment to the standardised WCNF that satisfies all 10,610,998 hard clauses and has cost 75, strictly below the best_known_cost of 125 listed in meta.db (optimal_cost 'unknown') as fetched on 2027-01-01, with no claim that 75 is optimal.

The file asks for a decision tree of depth 3 on the heart disease data (1025 patients, 13 features) that makes as few errors as possible; each of the 7 splits is a straight line in the plane of two features. The cost is the number of misclassified patients.
Our tree makes 75 errors, which is 92.68% accuracy on these 1025 rows. how-we-built-it/evidence/tree.json gives it as seven lines with whole-number coefficients.

The table compares with the best public cost for this exact file, 125. A published tree on the same data at the same depth does better than that: the commercial IAI method has 88.7% accuracy, about 116 errors (IJCAI 2025, Table 2). It is not known whether that tree keeps to two features per split, as this file requires. Against 116 our margin is 41 errors instead of 50.

| instance (GBD hash) | file (MSE name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| 8e7208ff4ec100e231c2eafa0c3bdc7d | oblique_dt_heart_d3.wcnf | 125 | 125 | **75** | 40.0000% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 18 MB of instance files, which are not redistributed here. The check takes about a minute.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. The row has optimal_cost 'unknown' and is not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; anything about accuracy on new patients (this is training error); any search method as new.
Known gaps: the cost is not proved optimal.

## Disclosures
- Published trees for the same data and depth: Avellaneda, "Learning Optimal Oblique Decision Trees with (Max)SAT", IJCAI 2025, pages 2558-2565 (https://www.ijcai.org/proceedings/2025/285), Table 2, row Heart, d=3: 82.0% (HHCART), 88.7% (IAI, commercial, about 116 errors; it may use more than two features in a split), 85.6% and 85.9% (the MaxSAT method after 5 minutes and 1 hour, about 148 and 145 errors). All are worse than ours.
- How easy is it? Our search optimises one split at a time exactly and restarts from random trees. Of 61 restarts 3 ended at 75; the others ended between 76 and 94. So costs far below 125 are easy to reach with a search made for trees, and 75 may not be the optimum.
- Compared with: the MSE 2026 results (exact track; anytime tracks of 60 s, 300 s and 1707 s), the MSE 2026 solver logs of this file (Zenodo record 21358014; lowest printed cost 125), RELAY (github.com/Abrar2652/RELAY), github.com/jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT, CheungYuyam/SCOPE-MaxSAT, iliazintchenko/agent-sat and teemukoukkari/distributed-core-boosting (lowest there: 125, from MSE). The file was new in 2026.
- Our own earlier answer for this file, found by a MaxSAT solver, cost 114. It was not used as a start.
- The data file heart.csv was read from the repository of the benchmark author (github.com/FlorentAvellaneda/InferOptimalObliqueDT); the search worked on it, and the tree was then written as an assignment to the original WCNF file. The data are not redistributed here. Many rows of this data set are repeated patients; the file counts every row.
- Corrections after our review: the frozen claim gave "about 145 errors" for both runs of the MaxSAT method (the shorter one is about 148), and said that the MSE 2026 descriptions were not public. They are (Report B-2026-1, University of Helsinki). The family's entry, p. 62, confirms that the cost is the number of training errors and that each split uses at most two features; it gives no costs. The answer and its cost did not change.
- A reviewer wrote a separate tree search. From the best published assignment it got to 106 by plain descent and to 78 with annealing (about 35 minutes). From random trees 1 of 15 runs reached 75, in nearly the same tree as ours, and none went lower.
- The 1025 rows hold only 302 distinct ones.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark: oblique-decision-trees, MaxSAT Evaluation 2026, by Florent Avellaneda; paper: Learning Optimal Oblique Decision Trees with (Max)SAT, IJCAI 2025. Data: the public heart disease data set, as in https://github.com/FlorentAvellaneda/InferOptimalObliqueDT.
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Claude Code (lead agent: search, checks, claim) and three fresh reviewer subagents.
