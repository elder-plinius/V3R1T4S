# Honesty gate (lead agent): claim/ (single-cell-dna-sequencing, 259e7a54b9, cost 726263903181897; version 2)
gate_utc: 2027-01-01T02:50:10Z
Read panel/reproduce.md, panel/criterion.md and panel/novelty.md in full; each was written by a fresh subagent started for this claim only (prompts sha256 reproduce 4767a10c..., criterion 00f9498b..., novelty ea22e22f...). Claim folder unchanged after the panel (sha256sum -c passes; SHA256SUMS sha256 c3a6cb32..., as frozen).
REPRODUCE: pass. Own checker written before verify.py: complete, 0 of 7508608 hard clauses broken, cost 726263903181897; 15 of 15 corrupted objects rejected; the table of public runs reproduces.
CRITERION: pass. Full criterion met; meta.db fetched 2027-01-01T02:06Z, byte-identical to the claim's copy. The lower printed number is not a published cost.
NOVELTY: pass. meta.db fetched 2027-01-01T02:06Z, byte-identical. Best valid public cost 732829487196577. Own searches reach our cost from nothing and from published starts, never below.
Disclosures for any package:
1. Correction. CLAIM.md says that seven starts of our search were "each from nothing", and PREREG.md and provenance/README.md say "from nothing" too. REPRODUCE and CRITERION found that the logs do not support this, and the lead agent confirmed from the program and its input that it is wrong: the program first evaluates a stored tree, decoded from our own earlier answer 731619153339515 (SPB-MaxSAT, 1500 s, seed 9332, from the file alone; 2026-12-07). Runs 0 to 3 continued from it, and the object comes from run 0. Runs 4 and 5 and the run of 2027-01-01 continued from their own fresh trees; two of these three reached 726263903181897. No published assignment was used. The object, its cost and the comparison do not change. The package must give the corrected account.
2. The lower number 726139624307754, printed without an assignment by a crashed MSE 2026 run, must stay prominent. All three reviewers examined it or its evidence; it was never checked against the hard clauses. That no valid assignment of that cost exists is not proved.
3. The cost is easy to reach with a search made for this problem (NOVELTY: 1 of 7 runs from nothing, 2 of 4 from the best published assignment, about 100 processor seconds each).
4. Downhill moves alone from the best published assignment reach 727515663330340 in this review, slightly better than the 727905299185567 in CLAIM.md; still above ours.
5. Version 1 of this claim was not passed by one reviewer because of a wrong file count (runs/2027-01-01-0300-maxsat-dna4, PROMISING). Disclosed in CLAIM.md.
6. The public description of pull request 1503 already states 726263903181897 as our own unclaimed answer.
7. Not read by the reviewers: MSE 2020 proceedings (bot protection), the PhISCS supplement (404). NOVELTY covered five solver-log collections by code search only.
8. The search program is not in claim/; it is in the package. PREREG.md calls the checker build/verify.py; it is code/verify.py (same sha256).
9. Before filing, fetch meta.db again.
status: CONFIRMED_SOLUTION
confirmed_scope: For the MaxSAT Evaluation instance with GBD hash 259e7a54b91f75603b7491788012096f (family single-cell-dna-sequencing), the supplied complete assignment satisfies all 7508608 hard clauses and has cost 726263903181897, strictly below the best_known_cost 732829487196577 listed in meta.db (optimal_cost unknown) as fetched on 2027-01-01; optimality is not claimed, and a lower number (726139624307754) printed without an assignment by a crashed MSE 2026 run is not counted as a published cost.
Not filed: filing needs the project lead's explicit yes.
