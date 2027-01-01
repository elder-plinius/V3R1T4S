# MaxSAT Evaluation: approximately-propagation-complete gen_mult_4_6_9999 below its best known cost (344 against 348)

## What
For the MaxSAT Evaluation instance gen_mult_4_6_9999.wcnf (GBD hash 0ed4e0889677022a393042654bb6e01d, family approximately-propagation-complete), whose meta.db row fetched 2027-01-01 has disqualified 'no', optimal_cost 'unknown' and best_known_cost 348, the complete assignment in object/0ed4e0889677022a393042654bb6e01d.sol.xz satisfies all 159850 hard clauses and has cost 344, strictly below 348 and below the lowest other public cost the claim lists (346), with no claim of optimality.

The file asks for the smallest set of clauses that encodes a small multiplier (mult_4_6 in the tool) without extra variables, so that every partial assignment that cannot be completed triggers unit propagation or a conflict (setting "99 99" of the tool optic, Ehlers and Palau Romero, SAT 2018). As a formula it is a pure covering problem: 11561 candidate clauses, 159850 requirements; the cost is the number of chosen clauses.

| instance (GBD hash) | file (MSE name) | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| 0ed4e0889677022a393042654bb6e01d | gen_mult_4_6_9999.wcnf | 348 | 346 | **344** | 0.5780% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 9 MB of instance files, which are not redistributed here. The check takes well under a minute.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. The row has optimal_cost 'unknown' and is not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; anything about the encoding problem beyond the cost of the given file; any search method as new.
Known gaps: the cost is not proved optimal (our lower bound is 279). The source paper reports that its exact method ran out of time on this multiplier for this setting and gives no size for it; for the same multiplier under other settings it lists 375, 4931 and 4936 clauses. The family's entry in the MSE 2018 proceedings was not read by our reviewers.

## Disclosures
- Small margin: 344 against 346, the lowest public cost we know, and 348 in meta.db. Both public numbers come from general MaxSAT local search.
- How easy is it? Our search starts from nothing each time. Of 16 fresh starts of 150 s, 4 reached 344; the rest ended between 345 and 347 (how-we-built-it/evidence/fresh_starts.txt). Lower costs may exist.
- An impossible number in a public list: the 2024 best-cost list on the MaxSAT Evaluation site shows 143 for this file, while the solvers of that year reached 348 at best. No assignment can cost less than 279 (how-we-built-it/evidence/check_bound.py, a certificate in whole numbers). The same list has many other values below known optima.
- Compared with: MSE results 2017-2026 and best-cost lists, RELAY (github.com/Abrar2652/RELAY), SATLC, SGAT-MS, maxrr, github.com/jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT, CheungYuyam/SCOPE-MaxSAT, iliazintchenko/agent-sat and teemukoukkari/distributed-core-boosting. None has a commit after our comparison (checked 2027-01-01).
- Our own earlier answer for this file (found with a MaxSAT solver, 2026-12) cost 345. It was not used as a start; the new answer shares 181 of its 344 chosen clauses with it.
- The search ran on a smaller equivalent covering problem (clauses implied by others and dominated candidates removed by reduce.cpp); the answer was then checked on the original file.
- The instance file is in the old WCNF format; its GBD hash is that of the same clauses in the new format.
- Correction after our review: the frozen claim that the reviewers read described the file as asking that unit propagation finds every implied literal, up to an approximation. A reviewer pointed out that this setting asks for something else; the description above is the corrected one. The answer and its cost did not change.
- A reviewer wrote a separate covering search: 3 of 8 starts of 240 s from nothing also reached 344, and none went lower. So 344 is easy to reach for a search of this kind.
- 346 is a cost printed in a public solver log (USW-LS); no assignment is published with it, so we could not check it. SpinSAT lists 371 for this file; Auto-MaxSAT repeats the impossible 143.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark: approximately-propagation-complete encodings (tool optic), MaxSAT Evaluation 2018, by Ruediger Ehlers and Francisco Palau Romero. Best other public cost: USW-LS logs in https://github.com/jmhmaxsat/DeepDist.
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Claude Code (lead agent: search, checks, claim) and three fresh reviewer subagents.
