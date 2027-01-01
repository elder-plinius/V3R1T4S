# Honesty gate (lead agent): claim/ (approximately-propagation-complete, gen_mult_4_6_9999, cost 344)
gate_utc: 2027-01-01T02:31:07Z
Read panel/reproduce.md, panel/criterion.md and panel/novelty.md in full; each was written by a fresh subagent started for this claim only (prompts sha256 reproduce 0a271161..., criterion 7e177a68..., novelty cb87f0b5...). Claim folder unchanged after the panel (sha256sum -c passes; SHA256SUMS sha256 4de05320...).
REPRODUCE: pass. Own checker written before verify.py: complete, 0 of 159850 hard clauses broken, cost 344; 7 of 7 corrupted objects rejected; own check of the lower bound agrees (279).
CRITERION: pass. Full criterion met; meta.db fetched 2027-01-01T01:45Z, byte-identical to the claim's copy.
NOVELTY: pass. meta.db fetched 2027-01-01T01:44:53Z, byte-identical. Best public cost 346 (USW-LS log in the DeepDist repository); ours is strictly below it. Own searches from nothing: 3 of 8 starts reach 344, none below.
Disclosures for any package:
1. Correction of wording. CLAIM.md says that the encoding must let unit propagation find every implied literal, up to an approximation. The setting "9999" asks for something else: every partial assignment that cannot be completed must trigger unit propagation or a conflict. The object, its cost and the comparison do not change. The package must use the correct description.
2. The source paper's table has "timeout" for this setting and 375, 4931 and 4936 clauses for the same multiplier under other settings; none is at or below 344.
3. 344 is easy to reach with a search made for covering problems (ours: 4 of 16 starts of 150 s; the reviewer's: 3 of 8 starts of 240 s). It is not proved optimal (bound 279). The margin over the best public cost is 2.
4. 346 is a printed cost in a public log; no assignment is published, so it could not be checked.
5. 143 in the MSE 2024 best-cost list and in lists with the same value is impossible (bound 279; CRITERION also found 187 hard clauses that share no variable).
6. SpinSAT (371) and Auto-MaxSAT (repeats 143) also list the file; CLAIM.md does not name them.
7. The search programs are not in claim/, so the reviewers could not rerun the search; they are in the package. PREREG.md calls the checker build/verify.py; it is code/verify.py (same sha256).
8. The MSE 2018 proceedings entry of the family was not read by the reviewer.
9. Before filing, fetch meta.db again.
status: CONFIRMED_SOLUTION
confirmed_scope: For the MaxSAT Evaluation instance gen_mult_4_6_9999.wcnf (GBD hash 0ed4e0889677022a393042654bb6e01d, family approximately-propagation-complete), whose meta.db row fetched 2027-01-01 has disqualified 'no', optimal_cost 'unknown' and best_known_cost 348, the complete assignment in object/0ed4e0889677022a393042654bb6e01d.sol.xz satisfies all 159850 hard clauses and has cost 344, strictly below 348 and below the lowest other public cost the claim lists (346), with no claim of optimality.
Not filed: filing needs the project lead's explicit yes.
