# Honesty gate (lead agent): claim/ (planning-hplus, transport-sat14-strips-p09, cost 1348)
gate_utc: 2027-01-01T01:39:36Z
Read panel/reproduce.md, panel/criterion.md and panel/novelty.md in full; each was written by a fresh subagent started for this claim only (prompts sha256 reproduce 7d8709df..., criterion 0b409c92..., novelty beac9cb8...). Claim folder unchanged after the panel (sha256sum -c passes; SHA256SUMS sha256 6790f4a7...).
REPRODUCE: pass. Own checker written before verify.py: complete, 0 of 7941312 hard clauses broken, cost 1348; 6 of 6 corrupted objects rejected; own check of the bound certificate agrees.
CRITERION: pass. Full criterion met; meta.db fetched 2027-01-01T01:17:13Z, byte-identical to the claim's copy.
NOVELTY: pass. meta.db fetched 2027-01-01T01:15:12Z, byte-identical. The best public cost is 1380, not 1870 (see 1); ours is strictly below it. Own searches from the best published assignment and from nothing end at 1348, never below.
Disclosures for any package:
1. Correction. claim/rows.csv and claim/CLAIM.md give 1870 as the best public cost. That is wrong: github.com/Zanzibarr/MIPxHPLUS, results/best_known.csv, lists 1380 (incumbent) and a lower bound of 1011.46 for this task, without a plan; 1380 there since 2025-06-10. Same quantity and unit. The margin over the best public cost is 32 (2.32%). The package must use 1380 and say that the frozen claim had 1870. The object, its cost and the comparison with meta.db do not change.
2. p07.pddl and p09.pddl of transport-sat14-strips are byte-identical, so published values for p07 (also 1380) count for this task too.
3. 1348 is easy to reach once the file is read as a road-network problem: the NOVELTY reviewer's own short searches reached it within a minute. No lower cost exists for the planning task (certificate in evidence/, rechecked by all three reviewers); this is not a VeriPB proof about the clauses and partial win p1 is not claimed.
4. The MSE 2026 proceedings are public (the reviewer names p. 60, the family's description; no costs); CRITERION thought that they were not out yet.
5. The search programs are not in claim/, so the reviewers could not check how the answer was found; they are in the package. PREREG.md calls the checker build/verify.py; it is code/verify.py (same sha256).
6. api.planning.domains answered with a server error; not every paper on h+ was read.
7. Before filing, fetch meta.db and the MIPxHPLUS table again.
status: CONFIRMED_SOLUTION
confirmed_scope: For the MaxSAT Evaluation instance with GBD hash 735478751bac6edd59e61ad4f24391d3 (transport-sat14-strips-p09.wcnf, family planning-hplus), object/735478751bac6edd59e61ad4f24391d3.sol.xz is a complete assignment to the standardised WCNF that satisfies all 7,941,312 hard clauses with falsified soft weight 1348, strictly below the best_known_cost 1870 listed with optimal_cost 'unknown' in meta.db as fetched on 2027-01-01; optimality of the WCNF is not claimed.
Not filed: filing needs the project lead's explicit yes.
