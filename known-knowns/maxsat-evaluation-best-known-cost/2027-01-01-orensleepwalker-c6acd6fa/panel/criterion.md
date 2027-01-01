# CRITERION review: planning-hplus instance 735478751bac6edd59e61ad4f24391d3, cost 1348
context: fresh subagent started for this claim only

Files read: target.md, CLAIM.md, PREREG.md, rows.csv, REPRODUCE.md, all of code/ and evidence/, provenance/README.md; the bank entry and the kit rules. The criterion, statement, partial wins and pitfalls in target.md agree with the bank entry.

## The criterion, clause by clause (one row)

| clause | what I did | result |
|---|---|---|
| meta.db re-fetched, row eligible | Fetched meta.db myself (2027-01-01T01:17:13Z, HTTP 200): byte-identical to data/meta.db (sha256 68255bd6...). Loaded the claim's copy in sqlite. | family planning-hplus, disqualified 'no', optimal_cost 'unknown', best_known_cost 1870, unsat 'no'. Met. |
| the exact standardised WCNF | gbdc.wcnfhash on data/inst/735478751bac6edd59e61ad4f24391d3.wcnf.xz; the file carries the standardised header. | hash equals the row's hash. Met; not a preprocessed or re-encoded file. |
| complete assignment | Own C++ checker, run on the original file and object/. | 649,656 literals, variables 1..649656 each once, none missing. Met. |
| every hard clause satisfied | Same checker. | 7,941,312 hard clauses, 0 falsified. Met. |
| cost strictly below B, independent checker | Same checker; code/verify.py agrees and prints PASS. | 165,790 soft clauses, falsified weight 1348 < 1870. Met. |
| no published optimum or lower cost elsewhere | Result tables in data/mse-results/; the MSE 2026 logs for this file (Zenodo 21358014, all tracks, cost lines only); the Zenodo metadata table; two web searches. The full search is the NOVELTY reviewer's. | Lowest scored cost 1870 (Aperture-KBG, 1707 s); every exact solver timed out; metadata says 1870/unknown. No published value for this task found. The MSE 2026 site says its solver and benchmark descriptions are not yet published, so there is none to contradict the claim. Met as far as I could check. |

SHA256SUMS and PREREG.sha256 verify. This is the full success criterion for one instance, not a partial win. There are no hidden quantifiers: the criterion asks for one instance and the claim has one. No null model is needed, because an explicit object is compared with a published number.

Pitfall "public library instance": the file encodes an IPC 2014 task. A real plan is also a relaxed plan, so by the bound below no valid plan of the task can cost less than 1348. The claim correctly says it is not a plan for the real task. A published h+ value equal to 1348 would be a published optimum; I found none, and CLAIM.md says openly which sources were read and that api.planning.domains could not be read.

## The lower bound: is it stated honestly?

- I fetched p09.pddl and regenerated evidence/p09.txt: same. All 764 directed roads are symmetric in length.
- I rechecked evidence/cert.json with my own code, reading the PDDL directly: every cut is valid, all weights are non-negative integers, no road is overloaded, and the sum is 1297.999688. Road cost is an integer, so it is at least 1298; 25 packages need at least 25 pick-ups and 25 drops. Total at least 1348.
- I read the argument in evidence/check_bound.py (merge each connected part of used roads under one truck, then weak duality over cuts) and find it sound. Leaving out truck capacity only weakens the bound, so it stays valid.
- evidence/decode.py reproduces evidence/decode.log exactly. My own replay of the listed actions on the PDDL: 81 drives with road total 1298, 25 pick-ups, 25 drops, all reachable, all goals met, one truck. All pick-up and drop weights in the file are 1.
- CLAIM.md calls this evidence about the planning task, says the step to the clauses rests on decoding and on the encoding being correct and is not a formal proof, and twice says p1 is not claimed. That is accurate. p1 could not apply anyway: it concerns the current best_known_cost (1870), and there is no VeriPB proof. The WCNF optimum must not be reported as proved.

## Gaps and disclosures

- The "o 1760" disclosure is accurate: the PASMaxSAT-c 1707 s log has 1760 followed by 2007, and MSE scored 2007. It is the only printed cost below 1870 in the logs of this file, and 1348 is below it too.
- PREREG.md says plainly that the object was found before the plan was frozen. This is acceptable for a deterministic check, and it must stay disclosed.
- Small remarks, not affecting the verdict: PREREG.md names the checker build/verify.py while the package has code/verify.py (same sha256). The search programs (hls.cpp, map.py, comp.cpp) are named but not included, so "from nothing", the run counts and the earlier answer of 1843 are the authors' statements, which I could not check. CLAIM.md could add that the MSE 2026 descriptions are not yet published.

confirmed_scope: For the MaxSAT Evaluation instance with GBD hash 735478751bac6edd59e61ad4f24391d3 (transport-sat14-strips-p09.wcnf, family planning-hplus), object/735478751bac6edd59e61ad4f24391d3.sol.xz is a complete assignment to the standardised WCNF that satisfies all 7,941,312 hard clauses with falsified soft weight 1348, strictly below the best_known_cost 1870 listed with optimal_cost 'unknown' in meta.db as fetched on 2027-01-01; optimality of the WCNF is not claimed.

pass: true
