# MaxSAT Evaluation: planning-hplus transport-sat14-strips-p09 below its best known cost (1348 against 1870)

## What
For the MaxSAT Evaluation instance with GBD hash 735478751bac6edd59e61ad4f24391d3 (transport-sat14-strips-p09.wcnf, family planning-hplus), object/735478751bac6edd59e61ad4f24391d3.sol.xz is a complete assignment to the standardised WCNF that satisfies all 7,941,312 hard clauses with falsified soft weight 1348, strictly below the best_known_cost 1870 listed with optimal_cost 'unknown' in meta.db as fetched on 2027-01-01; optimality of the WCNF is not claimed.

The file asks for the cheapest relaxed plan (h+, actions never delete facts) of the planning task transport-sat14-strips p09 of the International Planning Competition 2014: 4 trucks, 25 packages, 204 places. Driving a road costs its length, each pick-up and each drop costs 1.
Our plan uses one truck: roads of total length 1298 and 50 pick-ups and drops. how-we-built-it/evidence/decode.py reads the task back out of the clauses, matches every drive and every package, and lists the 131 chosen actions.

| instance (GBD hash) | file (MSE name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| 735478751bac6edd59e61ad4f24391d3 | transport-sat14-strips-p09.wcnf | 1,870 | 1,380 | **1,348** | 2.3188% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 7 MB of instance files, which are not redistributed here. The check takes about a minute.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. The row has optimal_cost 'unknown' and is not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Partial win p1 (the lower bound in how-we-built-it/evidence/ is not a VeriPB proof) or p2; optimality of the WCNF file; a plan for the real task (relaxed plans ignore that a truck leaves its place); any search method as new.
Known gaps: the papers on h+ that we and our reviewers read give no value for this task, and not every paper was read. The public database api.planning.domains answered with a server error on 2027-01-01; it would list costs of real plans, which cannot be below 1348.

## Disclosures
- Evidence that the cost cannot be lower. In this task roads have the same length both ways, so the relaxed problem is a small road-network problem (one tree of roads per truck). how-we-built-it/evidence/check_bound.py checks a certificate (936 cuts with weights, how-we-built-it/evidence/cert.json) in whole-number arithmetic and finds that no relaxed plan of the task costs less than 1348, which is our cost. This is about the planning task; the step from the task to the clauses rests on how-we-built-it/evidence/decode.py and on the encoding being correct, not on a formal proof. We give it as evidence and do not claim partial win p1.
- A lower printed number than the table: in MSE 2026 (anytime weighted, 1707 s) PASMaxSAT-c printed "o 1760" on the way, then went on from "o 2007" and ended with an assignment that MSE scored 2007. We do not know of an assignment of cost 1760. Ours is below 1760 as well.
- Compared with: the table of MIPxHPLUS (1380), the MSE 2026 results (exact track; anytime tracks of 60 s, 300 s and 1707 s), the MSE 2026 solver logs of this file (Zenodo record 21358014), RELAY (github.com/Abrar2652/RELAY), github.com/jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT, CheungYuyam/SCOPE-MaxSAT, iliazintchenko/agent-sat and teemukoukkari/distributed-core-boosting (lowest there: 1870, from MSE). The file was new in 2026.
- Our own earlier answer for this file, found by a MaxSAT solver, cost 1843. It was not used as a start.
- The task file p09.pddl was read from github.com/AI-Planning/classical-domains (classical/transport-sat14-strips); the search worked on that task, and the plan was then written as an assignment to the original WCNF file. No published plan or assignment was used.
- Correction after our review: the frozen claim that the reviewers read gave 1870 as the best public cost. One reviewer found a lower one: 1380, listed for this planning task in github.com/Zanzibarr/MIPxHPLUS (results/best_known.csv, with a lower bound of 1011.46; unchanged at 1380 since 2025-06-10). It is the same quantity in the same unit. This package uses 1380 everywhere; how-we-built-it/rows.csv is corrected, and PREREG.md is left as it was frozen. The answer and its cost did not change.
- The task files p07.pddl and p09.pddl of transport-sat14-strips are byte-identical, so published values for p07 (also 1380) are values for this task.
- 1348 is easy to reach once the file is read as a road-network problem: a reviewer's own short searches reached it within a minute, and never went below it.
- The family is described in the MSE 2026 proceedings (p. 60), which give no costs.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark: planning-hplus, MaxSAT Evaluation 2026, by Masood Feyzbakhsh Rankooh, Andreas Niskanen and Matti Jarvisalo. Planning task: transport-sat14-strips p09, International Planning Competition 2014, from https://github.com/AI-Planning/classical-domains. Results table for h+: https://github.com/Zanzibarr/MIPxHPLUS (Zanella and Salvagnin).
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Claude Code (lead agent: search, checks, claim) and three fresh reviewer subagents.
