Frozen UTC: 2027-01-01T01:40:32Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for one instance of the family approximately-propagation-complete (project lead, 2027-01-01: one separate claim for each one-row family).
Disclosure: the assignment and the evidence were found in exploratory work before this plan was frozen. This plan fixes the object, the checks and the counting rule. Found by Andy (Claude Code), 2027-01-01, from nothing: reduce.cpp shrinks the covering problem to an equivalent one, and rwls2.cpp searches it by swaps with clause weights (row weighting local search), 150 s per start. No published assignment was used as a start; published costs were used only as numbers to beat.

null_test: not needed because the result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Object (fixed now, sha256):
0f9b32982d75a0ade355040869a13abe794d69b34089ec843a7dca0b94ff95e9  object/0ed4e0889677022a393042654bb6e01d.sol.xz  cost 344
Board: meta.db fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md): meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and cost < B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance, and below every published solution of the underlying problem that carries over to this file.
Counting rule: if any check fails, the claim is withdrawn. Before filing, meta.db is fetched again and the claim is withdrawn if the row moved to or below our cost.
Not claimed: optimality; partial wins p1 or p2; anything about the encoding problem beyond the cost of the given file; any search method as new.
Known gaps: the cost is not proved optimal (our lower bound is 279). The source paper reports that its exact method ran out of time on this multiplier and gives no size for this file.
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
