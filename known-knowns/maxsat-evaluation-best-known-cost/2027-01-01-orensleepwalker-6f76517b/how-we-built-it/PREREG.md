Frozen UTC: 2027-01-01T01:43:20Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for one instance of the family oblique-decision-trees (project lead, 2027-01-01: one separate claim for each one-row family).
Disclosure: the assignment and the evidence were found in exploratory work before this plan was frozen. This plan fixes the object, the checks and the counting rule. Found by Andy (Claude Code), 2027-01-01, from nothing: odt.cpp finds for one split at a time the exact best line over all 78 feature pairs (rotating sweep), repeats this over the tree, and uses annealed restarts from random trees; totree.py writes the tree as a full assignment of the original file; lines.py writes the splits as whole-number lines; orient.py mirrors splits whose left side was above the line, because the file only accepts the lower side as left (the same tree, the same errors). No published tree or assignment was used.

null_test: not needed because the result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Object (fixed now, sha256):
6f76517b9a36a9c67b9fda846e973c24f3a23a403f0b0f39ae10344c59e9abf5  object/8e7208ff4ec100e231c2eafa0c3bdc7d.sol.xz  cost 75
Board: meta.db fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md): meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and cost < B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance, and below every published solution of the underlying problem that carries over to this file.
Counting rule: if any check fails, the claim is withdrawn. Before filing, meta.db is fetched again and the claim is withdrawn if the row moved to or below our cost.
Not claimed: optimality; partial wins p1 or p2; anything about accuracy on new patients (this is training error); any search method as new.
Known gaps: the cost is not proved optimal. The MSE 2026 descriptions of solvers and benchmarks are not public yet, as far as we know.
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
