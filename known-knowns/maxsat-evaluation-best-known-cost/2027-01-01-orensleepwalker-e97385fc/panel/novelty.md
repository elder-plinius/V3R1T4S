# NOVELTY review: planning-hplus, transport-sat14-strips-p09 (735478751bac6edd59e61ad4f24391d3)
context: fresh subagent started for this claim only

**Result.** 1348 is strictly below every public cost I found, and I found no public source with 1348. But the claim's "best public" number is wrong. A public repository lists **1380** for this exact task, not 1870. The margin over the best public cost is 32 (2.32 %), not 522 (27.91 %).

| row | board best_known_cost | best public cost found | ours | strictly below? |
|---|---:|---:|---:|---|
| 735478751bac6edd59e61ad4f24391d3 | 1870 | **1380** (MIPxHPLUS) | 1348 | yes, by 32 |

## Corrections needed before filing
1. rows.csv (`public_best` 1870, `below_public` 522, 27.9144 %), the CLAIM.md table, and the sentence "All other public numbers we know for this file are 1870 or more". The best public cost is 1380. The gap to the board value (1870) is still 522.
2. "Known gaps" and "Compared with" in CLAIM.md must name MIPxHPLUS and the 1380.
3. CLAIM.md should say that p07.pddl and p09.pddl are byte-identical, so p07's published values are values for this task too (p07 is also listed at 1380).
4. The MSE 2026 proceedings are public and should be cited (see below). claim/data/metadata.md has no entry for the family.

These correct the comparison. They do not change the object or the order 1348 < 1380 < 1870.

## Status source (fetched once)
- https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, 2027-01-01T01:15:12Z, HTTP 200, sha256 68255bd6...32b4a, byte-identical to data/meta.db.
- Row: family planning-hplus, optimal_cost `unknown`, best_known_cost `1870`, author masood-feyzbakhsh-rankooh, file transport-sat14-strips-p09.wcnf, disqualified `no`.
- I ran code/verify.py with the limit 1380 instead of 1870: hard 7941312, broken 0, cost 1348, PASS. gbdc.wcnfhash returns the claimed hash.

## The 1380
- Source: https://github.com/Zanzibarr/MIPxHPLUS, results/best_known.csv (columns Instance,Bound,Incumbent): `transport-sat14-strips-p09,1011.4585556711538,1380.0`. Read 2027-01-01 from the main branch; file last changed 2026-11-26.
- It is the code repository of papers by Zanella and Salvagnin on integer programming for h+. I read the file's whole git history: p09 has been 1380 since 2025-06-10, and only the bound has moved (to 1011.46). No commit, branch or tag shows a lower value.
- Same quantity and unit: for the 50 files of the MSE family, every optimum in meta.db equals the repository's value. Its p05 is listed as solved at 928, and my own search on p05.pddl, in the claim's units, also ends at 928. No conversion is needed.
- No plan is published with it, so 1380 is a printed number that I could not check against the file. I count it as the best public cost anyway.
- The listed lower bound 1011.46 is consistent with 1348. The task is listed as open there.

## Other places searched
- **Family source:** MSE 2026 proceedings (helda.helsinki.fi, mse26proc.pdf, p. 60, Feyzbakhsh Rankooh, Niskanen, Jarvisalo): the encoding computes h+; p01-p10 of transport-sat14 from AI-Planning/classical-domains were used. No costs given.
- **Encoder code** (bitbucket.org/coreo-group/opth, named in the proceedings): no mention of transport-sat14, no results.
- **Papers:** text search of the KR 2025 paper, and of the thesis, workshop paper, slides and poster of MIPxHPLUS: no value for this task. Not every paper on h+ was read.
- **MSE results in data/mse-results:** only the 2026 files contain the hash; best 1870 (Aperture-KBG, 1707 s). All exact solvers timed out.
- **MSE 2026 logs** (Zenodo 21358014, logs.zip, range requests, members of this hash only): lowest printed costs are 1760 (PASMaxSAT-c, 1707 s; its final assignment costs 2007) and "0" (PX-TT-Open-WBO-Inc, all three time limits; not credible: cost 0 is impossible by the bound below, and its 1707 s assignment breaks 100430 hard clauses). No assignment of cost 1760 is printed.
- **RELAY:** every csv and json file under dataset/ and results/ outside the instance folder: no hit for the hash, "hplus" or "transport-sat". DeepDist, HistLS, AAAI25-MaxSAT, SCOPE-MaxSAT, agent-sat, distributed-core-boosting: no hit in file names or code search.
- **MoonshotAI/TCSExam** uses this instance with renamed variables (ex174.wcnf): reference value 1870 from MSE, other listed values 5256 and above.
- **Real plans** (each is also a relaxed plan): 5629 (fickert/fast-downward-xes, cost_bounds_satisficing.json) and 6030 (paumartin2407/ap_portfolio). Far above 1348.
- **V3R1T4S:** TROPHY_CASE.md and known-knowns/ have nothing on this target. Open and closed pull requests for it cover other instances; none mentions this hash or family.
- **Sister files:** p07 is the same task (above). No other task in the set p01-p10 was found to carry over; only p07 and p08 were compared directly.

## Can the cost be lower than 1348?
I read the argument in evidence/check_bound.py and agree with it: roads are symmetric (764 directed roads, 0 mismatches in p09.pddl), so one truck per connected part, using each road once, is never dearer. I then wrote my own certificate check, which reads roads, trucks and packages from p09.pddl. It confirms road cost >= 1297.999688, so total >= 1348. So no correct public value can be below 1348; the only threat to novelty is a tie. I found none. The step from the task to the clauses rests on evidence/decode.py, as CLAIM.md says.

## Local search from published assignments
- I checked the final printed assignments of the 1707 s runs, and some of the 300 s and 60 s runs, against the original file. The best valid one is Aperture-KBG, 1707 s: 0 hard clauses broken, cost 1870.
- I decoded it with evidence/decode.py (trucks 2, 3 and 4 used) and wrote my own annealing search over the truck of each package and the key places of each truck's road tree.
- From that assignment: 4 of 4 runs (one of 60 s, three of 80 s) end at 1348. From nothing: 3 of 3 runs (80 s) end at 1348. None goes below. These are costs of plans on the road network; I did not turn them into assignments.
- So **my runs tie the claim, and do so within a minute**. The value is easy to reach once the file is read as a road-network problem. This is not a prior publication, and 1348 is the optimum, so a tie is the most any search can do. It does mean somebody else could publish the same value soon: repeat the check of MIPxHPLUS and meta.db at filing time.

## Is it a trivial edit of a published object?
The provenance says the search started from nothing, and my runs from nothing reach 1348 too, so no published object is needed. The published 1870 assignment uses three trucks, and the claimed plan uses one. No plan is published for 1380. I do not see it as a small polish of a published object.

## Known gaps
- api.planning.domains: one try, HTTP 500. It would list costs of real plans, which cannot be below 1348 and are in the thousands where I found them. This does not make the row doubtful.
- Unpublished run logs behind the 1380, and h+ papers I did not open, could hold a 1348. I have no sign of one.

## Verdict
The row strictly beats everything public that I found (1348 < 1380 < 1870). The pass is for that fact. It does not endorse the 1870 "best public" figure or the 27.9 % margin, which must be corrected as listed above.

pass: true
