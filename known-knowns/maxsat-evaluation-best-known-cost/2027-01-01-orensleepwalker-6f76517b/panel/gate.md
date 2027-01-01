# Honesty gate (lead agent): claim/ (oblique-decision-trees, oblique_dt_heart_d3, cost 75)
gate_utc: 2027-01-01T02:57:29Z
Read panel/reproduce.md, panel/criterion.md and panel/novelty.md in full; each was written by a fresh subagent started for this claim only (prompts sha256 reproduce d1aa65bd..., criterion 044e5bb3..., novelty b804d478...). Claim folder unchanged after the panel (sha256sum -c passes; SHA256SUMS sha256 6bd3cac0..., as frozen).
REPRODUCE: pass. Own checker written before verify.py: complete, 0 of 10610998 hard clauses broken, cost 75; 7 of 7 corrupted objects rejected; own code counts the same 75 errors of the readable tree on the data.
CRITERION: pass. Full criterion met; meta.db fetched 2027-01-01, about 01:44 UTC, byte-identical to the claim's copy.
NOVELTY: pass. meta.db fetched 2027-01-01T01:44:55Z, byte-identical. Best public cost of this file 125; best published tree on the same data and depth about 116 errors (IAI). Own searches: 78 from the best published assignment; 75 once in 15 runs from random trees; never below.
Disclosures for any package:
1. The commercial IAI tree (IJCAI 2025, Table 2: 88.7%) makes about 116 errors on the same data at the same depth. It is not known whether it uses at most two features per split, so it may not be a solution of this file. Against 116 the margin is 41, not 50. The package must say this next to the table.
2. Small correction: "about 145 errors" for the MaxSAT method fits its 1-hour run (85.9%); the 5-minute run (85.6%) is about 148.
3. Correction of a stated gap: CLAIM.md says that the MSE 2026 descriptions are not public yet. They are (Report B-2026-1, University of Helsinki; found by the NOVELTY reviewer of our planning claim). The lead agent read the family's entry, p. 62: it confirms the meaning of the cost and the limit of two features per split, and gives no costs.
4. 75 is fairly easy to reach with a search made for trees and is not proved optimal. Plain descent from the best published assignment stops at 106.
5. This is training error. The data have 1025 rows but only 302 distinct ones.
6. The search programs are not in claim/, so the reviewers could not rerun the search or check the 61 restarts; they are in the package. PREREG.md calls the checker build/verify.py; it is code/verify.py (same sha256).
7. NOVELTY saw two log lines of an unrelated job through a wide file pattern; no effect.
8. Before filing, fetch meta.db again.
status: CONFIRMED_SOLUTION
confirmed_scope: For the MaxSAT Evaluation instance with GBD hash 8e7208ff4ec100e231c2eafa0c3bdc7d (oblique_dt_heart_d3.wcnf, family oblique-decision-trees), object/8e7208ff4ec100e231c2eafa0c3bdc7d.sol.xz is a complete assignment to the standardised WCNF that satisfies all 10,610,998 hard clauses and has cost 75, strictly below the best_known_cost of 125 listed in meta.db (optimal_cost 'unknown') as fetched on 2027-01-01, with no claim that 75 is optimal.
Not filed: filing needs the project lead's explicit yes.
