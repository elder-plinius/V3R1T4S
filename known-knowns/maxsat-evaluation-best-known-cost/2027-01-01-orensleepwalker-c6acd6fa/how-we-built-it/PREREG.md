Frozen UTC: 2027-01-01T01:13:36Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for one instance of the family planning-hplus (project lead, 2027-01-01: one separate claim for each one-row family).
Disclosure: the assignment and the evidence were found in exploratory work before this plan was frozen. This plan fixes the object, the checks and the counting rule. Found by Andy (Claude Code), 2027-01-01, from nothing: hls.cpp searches over the sets of places each truck visits and over package assignments (annealing; 60 s, four of four runs ended at 1348); map.py and comp.cpp turn the plan into a full assignment of the original file by unit propagation. exact3.py then solved the road-network problem exactly and gave the same value.

null_test: not needed because the result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Object (fixed now, sha256):
e97385fcd09cdf1c275349dc4bb368b97660d2cf575391b4c5c544e3ec44b64e  object/735478751bac6edd59e61ad4f24391d3.sol.xz  cost 1348
Board: meta.db fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md): meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and cost < B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance, and below every published solution of the underlying problem that carries over to this file.
Counting rule: if any check fails, the claim is withdrawn. Before filing, meta.db is fetched again and the claim is withdrawn if the row moved to or below our cost.
Not claimed: partial win p1 (the lower bound below is not a VeriPB proof) or p2; a plan for the real task (relaxed plans ignore that a truck leaves its place); any search method as new.
Known gaps: the papers on computing h+ that we read (Rankooh and Rintanen, AAAI 2022 and ICAPS 2022; Rankooh and Janhunen, 2023; Feyzbakhsh Rankooh, Niskanen, Jarvisalo, KR 2025) give no value for this task. The public database api.planning.domains, which may list costs of real plans, answered with a server error on 2027-01-01.
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
