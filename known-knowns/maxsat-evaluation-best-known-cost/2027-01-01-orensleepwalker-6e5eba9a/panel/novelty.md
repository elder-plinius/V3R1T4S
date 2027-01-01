# NOVELTY review: single-cell-dna-sequencing 259e7a54b91f75603b7491788012096f, cost 726263903181897
context: fresh subagent started for this claim only

Role: novelty. One row. File names are relative to claim/. My scratch files are in the panel's work-novelty folder.

## 1. Status source
- https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched once at 2027-01-01T02:06Z: HTTP 200, 13120574 bytes, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a, byte-identical to data/meta.db.
- Row: family single-cell-dna-sequencing, submitted_in 2020, optimal_cost unknown, best_known_cost **732829487196577**, disqualified no, file simNo_8-s_5-m_100-n_500-fp_0.01-fn_0.05.
- Used in: 2020 complete weighted, 2026 exact weighted, 2026 anytime weighted. So no cost for it can exist in the 2021-2024 result files or the incomplete-track best-cost lists. In 2020 all ten solvers timed out without a cost.

## 2. What the file encodes
I decoded it myself: 500 cells x 100 mutations, 39329 zeros, 8244 ones, 2427 missing entries. Changing 0 to 1 costs 820698001835, changing 1 to 0 costs 1251760148443. The hard clauses are the three-gamete rule (perfect phylogeny). Every solution is a mutation tree with each cell placed at its best node. Our cost is 345 changes of 0 to 1 and 354 changes of 1 to 0; this is the conversion to the unit of the PhISCS papers.

## 3. Object
With my own C++ checker object/ has 0 broken clauses of 7508608 and cost 726263903181897. It is strictly below the board value (by 6565584014680, 0.896%).

## 4. Published assignments (MSE 2026, Zenodo 21358014, logs.zip, range requests, only members for this hash)
All complete assignments found in the anytime and exact logs were checked against the instance. Best ones:

| run | broken hard clauses | cost |
|---|---:|---:|
| PASMaxSAT-c (60, 300, 1707 s) | 0 | **732829487196577** |
| NuWLS-c-2026 (60 s) | 0 | 732870913487958 |
| NuWLS-c-2026-UB (60 s) | 0 | 734081247345020 |
| Aperture-GBG | 0 | 734595162074390 |
| PX-TT-Open-WBO-Inc (60 s) | 363 | 730591323880775 (invalid) |

Best valid published cost: 732829487196577. Ours is strictly below it.

## 5. The lower printed number, 726139624307754
Judged from the log and the source, not from CLAIM.md alone.
- The 1707 s log of PX-TT-Open-WBO-Inc prints it directly after the line for a crossover child with that cost. No assignment follows; MSE records no-sol. The lowest value in that log that is not a crossover value is 733219123051804, so the run drops by about 7.08e12 in a single crossover step.
- I fetched code/MaxSAT.cc from the solver archive (sha256 75deb111..., as stated). The child gets its cost from computeCostModel, documented there as the sum of the unsatisfied soft clauses, and is saved and printed if that is lower. There is no hard-clause check in either crossover block.
- The same solver's 60 s value for this file came with an assignment, and that assignment breaks 363 hard clauses (my check). evidence/px_table.log shows all 20 judged crossover endings incorrect and three below a proven optimum. I read that table and did not rerun it.
- Judgement: this is an unverified internal value, not a published cost of a solution, and very probably an infeasible one. It does not defeat the row. Nobody, including me, has proved that no valid assignment has this cost (it would be 354 and 348 changes). The disclosure in CLAIM.md is fair and must stay.

## 6. Other public sources
- GitHub code search for the hash, the file name, the board value, our value and the disputed value. The hash or the board value occurs in MoonshotAI/TCSExam (reference 732829487196577) and Not-Faizyab/GlassMax (own best 840307326971366, reference 734595162074390). The full file name occurs only in the MSE 2020 table. Our value and the disputed value occur nowhere in the index.
- RELAY: its tree and the search hits hold other files of the family (the sister with fp_0.0001-fn_0.20 among them), not this one. nnarodytska/maxrr, whyte-yhy/SATLC, sotam2369/SGAT-MS, 0kenx/nixie, EvalMaxSAT2022 and pouyaardehkhani/MATT: only other files of the family.
- DeepDist, HistLS, AAAI25-MaxSAT, SCOPE-MaxSAT and distributed-core-boosting: no search hit for this file. I did not open their logs one by one. GitHub's index does not cover large or packed files.
- V3R1T4S: no MaxSAT entry in TROPHY_CASE.md, no known-knowns folder for this target; the pull requests on this target that my search found are all from the submitter, and PR 1503 (same family) leaves this row out. Its public description does state the same number, 726263903181897, as the submitter's own unclaimed answer. That is an earlier mention by the same submitter, not a competing result. No competing claim found.
- Zenodo's recent MaxSAT records (by title) and web searches for the last 24 months: no per-instance result for this file.

## 7. Source papers and sister files
- PhISCS and PhISCS-BnB: the PhISCS-BnB article (read through a page reader) gives running times and tree similarity, no per-file costs, and its main text has no 500-cell setting. The public code repositories hold no simNo files. Later papers found by search (linear phylogeny, EssentCell, WABI 2026) name no such file.
- Known gaps, tried once each: the Genome Research supplement returned 404; the MSE 2020 proceedings were behind a bot-protection page, which I did not bypass. So I could not confirm the statement about p. 60 myself. Neither gap makes the row doubtful: a later MSE database by the same community still lists the optimum as unknown, and ten solvers found no cost in 2020.
- Sister files: the other simNo_8, 500-cell files have different noise, so their costs do not carry over. Only one has a public cost (660351384442107, for fp_0.0001-fn_0.20), and no public assignment was found for it. None of the other family files in MSE 2026 is a simNo_8 file.

## 8. My own local search
Written from nothing (simulated annealing over mutation trees: move a subtree, swap labels, swap subtrees, reinsert one mutation), one process, about 100 processor seconds per run unless stated.

| start | runs | final costs |
|---|---:|---|
| best published assignment, downhill and equal moves only, 10 s each | 4 | 727515663330340 (2), 727905299185567 (2) |
| best published assignment, annealing | 4 | **726263903181897** (2), 726694965328505 (2) |
| the invalid PX 60 s assignment, made into a tree, annealing | 2 | **726263903181897**, 726694965328505 |
| nothing, annealing | 5 | **726263903181897**, 726653539037124 (3), 727043174892351 |
| nothing, one 300 s run | 1 | 726694965328505 |
| nothing, first 60 s test | 1 | 726777817911267 |
| the claimed object, annealing | 3 | 726263903181897 (3) |
| the claimed object, downhill | 1 | 726263903181897 |

- Runs reach the claimed cost exactly; **none goes below it**. These ties are my own unpublished reruns, not prior public results.
- Simple polishing of the published assignment does not reach ours. My downhill result (727515663330340) is a little better than the 727905299185567 quoted in CLAIM.md, and still above ours.
- The claimed matrix differs from the best published one in 139 entries, 77 cells and 38 mutations. The value is also reached from nothing, so it does not depend on a published object. I do not see it as a trivial edit.
- The row is easy for a purpose-built search, as CLAIM.md says. That limits how impressive it is, not whether it is new.

## 9. Verdict by row
| row | best valid public cost | ours | strictly below | doubtful |
|---|---:|---:|---|---|
| 259e7a54b91f75603b7491788012096f | 732829487196577 | 726263903181897 | yes | no, with the disclosure of section 5 kept |

pass: true
