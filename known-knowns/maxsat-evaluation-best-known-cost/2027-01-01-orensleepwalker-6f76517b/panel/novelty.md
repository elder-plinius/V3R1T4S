# NOVELTY review: oblique_dt_heart_d3 (8e7208ff4ec100e231c2eafa0c3bdc7d), claimed cost 75
context: fresh subagent started for this claim only

Files are named relative to claim/. "Errors" means misclassified rows out of 1025, which is the cost of this file.

## Result
| row | best public cost for this file | best published tree, same data and depth | ours | strictly below both |
|---|---:|---:|---:|---|
| 8e7208ff... | 125 (MSE 2026, solver HWS, anytime 1707 s) | about 116 (88.7%, IAI, IJCAI 2025 Table 2) | 75 | yes |

No published value at or below 75 was found. My own search from the best published assignment did not reach 75 (best 78). My search from random trees tied 75 once and never went below it. That tie is my own work, not a published result.

## Status source
- https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched once at 2027-01-01T01:44:55Z, HTTP 200. Its sha256 is 68255bd6...2b4a, identical to data/meta.db.
- Row: family oblique-decision-trees, submitted in 2026, optimal_cost 'unknown', best_known_cost '125', disqualified 'no'.

## The object
- SHA256SUMS: all files OK. code/verify.py prints 10610998 hard, 0 broken, 8200 soft, cost 75, PASS.
- My own streaming checker, which tests all assignments together, also gives 0 broken and cost 75.
- evidence/eval_tree.py on the author's heart.csv (sha256 ddb2996b..., as stated) gives 75 errors.
- I decoded the patient sides from the clauses with my own script. The tree makes 75 errors, and my line finder confirms that each of the 7 splits can be made by a line in two features.

## What the file is and where it comes from
- The family's submitter is Florent Avellaneda. It encodes the method of "Learning Optimal Oblique Decision Trees with (Max)SAT", IJCAI 2025, pages 2558-2565: a fixed-depth tree, two features per split, minimum training errors.
- The data come from the paper's repository (InferOptimalObliqueDT): 1025 rows, of which 302 are distinct, with no contradictory duplicates.
- That repository has no releases, and its file list shows no result files or stored trees.

## Published values
- **MSE 2026 results (data/mse-results/):** the lowest costs are 125 (1707 s), 143 (300 s) and 160 (60 s). No exact solver finished. The file was new in 2026, so there are no earlier results.
- **IJCAI 2025 paper, Table 2, Heart d=3 (read in the PDF):** HHCART 82.0% (about 185 errors), IAI 88.7% (about 116), NuWLS 85.6% (about 148) and 85.9% (about 145). The optimal axis-parallel and exact columns are empty at this depth. At d=2 the best is 85.2% (about 152), and at d=1 78.4% (221, equal to the MSE optimum). CLAIM.md quotes the d=3 row correctly.
- **Public MaxSAT collections, cloned and searched for the hash and the family name:** RELAY, DeepDist, HistLS, AAAI25-MaxSAT, SCOPE-MaxSAT and agent-sat have no hit. I also searched inside the result zips of DeepDist and HistLS: no hit. distributed-core-boosting has the file, with its own costs 143 to 526 and the reference value 125. Its log archives have no member named with this hash.
- **GitHub code search:** no other repository mentions the hash, the file name or the source repository.
- **Later literature:** I checked the four papers that Semantic Scholar lists as citing the source paper (titles only), the arXiv listing for oblique and bivariate decision trees (titles), and searched the text of arXiv 2503.01455, 2509.12057 and 2505.05402. None gives a result for this data at depth 3. OpenAlex refused the query (rate limit), so it was not used.
- **V3R1T4S repository:** TROPHY_CASE.md has no MaxSAT entry. Pull request searches for the hash, "oblique", "maxsat" and "decision tree" show no claim on this file. The open MaxSAT claims concern other instances.

## Sister files
- heart_d1 has optimum 221, and heart_d2 has no known cost. Neither helps.
- heart_60+ is exactly the 309 rows with age 60 or more. Its depth-3 tree with 0 errors would need a fourth level to be used here. Its depth-2 answer (29 errors) could be one branch under a root split on age.
- I fixed that root and optimised the other six splits for 90 s. The best was 110 errors. This is a heuristic value, but it is far above 75.

## Published assignments and my own search
- I read only the members for this hash in logs.zip (Zenodo 21358014), by range requests. 46 complete assignments could be extracted. All satisfy every hard clause, and each recomputed cost equals the lowest cost printed in its log. The best is HWS, 1707 s, at 125.
- I wrote a local search that finds the best line for one split at a time over all 78 feature pairs, with annealed restarts. One process ran at a time, at low priority.

| start | time | runs | best | reached 75 or less? |
|---|---:|---:|---:|---|
| HWS 125, plain descent only | seconds | 80 | 106 | no |
| HWS 125, annealed (4 batches) | about 35 min | 58 | 78 | no |
| random trees | 15 min | 15 | 75 (once) | tie, never below |
| the claimed tree | 1 min | 2 | 75 | no improvement |

- In the 15 min batch from random trees the other 14 runs ended between 79 and 89.
- The tie from random trees has the same root partition and nearly the same leaves as the claimed tree, so an independent search found the same region.
- The claimed tree is not a small edit of the published one. All seven feature pairs differ at their positions, and the two root splits agree on only 554 of 1025 rows, about what chance gives. Plain polishing of the published tree stops at 106.
- Near-axis trees in a side test did not go below 101. That test is not a proof for axis-parallel trees.

## Known gaps
- **Not proved optimal:** correctly stated. A lower cost may exist. This does not affect novelty.
- **MSE 2026 descriptions:** one web search found no open copy. Results and logs are public and were checked, so this does not make the row doubtful.
- **Wording:** rows.csv and the table give "best public" 125, which is right for this exact file. The lowest published number for the same data and depth is IAI's about 116, which CLAIM.md discloses. Against 116 the margin is 41 errors, not 50. I advise stating this next to the table.
- **Ease:** the claim openly says that low costs are easy with a search made for trees, and my runs confirm it. That limits how impressive the result is, not whether it is new.

## Disclosure about this review
One of my shell commands used too wide a file pattern and displayed two log lines from another job in the workspace. They concerned a different instance and had no effect on this review.

pass: true
