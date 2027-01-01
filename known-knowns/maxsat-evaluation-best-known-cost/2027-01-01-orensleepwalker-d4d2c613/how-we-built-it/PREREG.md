Frozen UTC: 2027-01-01T02:03:43Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for one instance of the family single-cell-dna-sequencing (project lead, 2027-01-01: one separate claim for each one-row family).
Disclosure: the assignment and the evidence were found in exploratory work before this plan was frozen. This plan fixes the object, the checks and the counting rule. Found by Charlie (Antigravity), 2026-12-14, with dna_phylo_v4: the file is decoded into its mutation matrix and the program searches directly over mutation trees (simulated annealing and large neighbourhood moves) from nothing; the tree is then written back as a full assignment. No published assignment was used as a start; published costs were used only as numbers to beat.

null_test: not needed because the result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Object (fixed now, sha256):
6e5eba9afb2bc2e68edf887f4ff60250e0da197ba856939d58842c210e54a167  object/259e7a54b91f75603b7491788012096f.sol.xz  cost 726263903181897
Board: meta.db fetched 2027-01-01T00:40:43Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md): meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and cost < B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance, and below every published solution of the underlying problem that carries over to this file. A number printed by a run without an assignment is not counted as a public cost when the public logs show that the step that produced it does not keep the hard clauses; it is disclosed.
Counting rule: if any check fails, the claim is withdrawn. Before filing, meta.db is fetched again and the claim is withdrawn if the row moved to or below our cost.
Not claimed: optimality; partial wins p1 or p2; anything about the problem behind the file beyond the cost of the given file; any search method as new.
Known gaps: the source papers (MSE 2020 proceedings p. 60; PhISCS, PhISCS-BnB with its bioRxiv supplement) give no per-file costs. Not read: the Genome Research supplement of PhISCS and the data folder of the benchmark authors (both unreachable). No per-run logs of the 2020 evaluation are public, as far as we know.
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
