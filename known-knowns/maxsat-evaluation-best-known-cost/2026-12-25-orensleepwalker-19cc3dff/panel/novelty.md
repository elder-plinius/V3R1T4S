# NOVELTY review: 2 bounded-treewidth-bayesian-networks rows (hailfinder 10000, width 2 and 3) below their best known cost
context: fresh subagent started for this claim only

Reviewer role: NOVELTY. Files are named relative to claim/. My scratch files (scripts, downloads, logs, assignments) are in the panel's work-novelty/ folder. Nothing under claim/ was changed.

## Verdict in short

Both rows stand. For each row, ours is strictly below every public cost I found, and also below everything my own local search reached in about 6 to 9 minutes per row.

| row | file | best public cost found (source) | best valid published assignment | my local search best | ours | ours strictly below? |
|---|---|---:|---:|---:|---:|---|
| 6e33df7fcb | TWBound_2 | 50247945691 (MSE 2019 incomplete 300 s, Open-WBO-ms; = meta.db) | none found | 50009603600 | 49978139691 | yes, by 269806000 below public and 31463909 below my search |
| 0c0a29fa05 | TWBound_3 | 49975317164 (MSE 2020 incomplete, TT-Open-WBO; = meta.db, 2020 and 2023 best-cost lists) | 49986819152 (agent-sat, best-solutions.bin; I checked it valid) | 49986819112 | 49898579768 | yes, by 76737396 below public and 88239344 below my search |

## 1. Status source (fetched once)

- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Time: 2026-12-25T05:15:07Z. HTTP 200, 13120574 bytes, one request, no retry.
- sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. This is byte-identical to data/meta.db and to the hash in PREREG.md, so the board has not moved since the claim was fetched.
- Rows (family, submitted_in, optimal_cost, best_known_cost, disqualified):
  - 6e33df7fcb2ffecd52a125a8d3a4fa2e: bounded-treewidth-bayesian-networks, 2015, unknown, 50247945691, no
  - 0c0a29fa0592bda0bdc60af531d271ae: bounded-treewidth-bayesian-networks, 2015, unknown, 49975317164, no
- Sister rows for the same data: the width-4 file a8f2daae61 has optimal_cost unknown and best_known 49933914284. The MSE 2022 and 2023 best-cost lists and RELAY give a lower 49927755584 for it.

## 2. Identity and validity (prerequisites for comparing)

- `sha256sum -c SHA256SUMS`: all OK.
- gbdc.wcnfhash of data/inst/*.wcnf.xz returns both row hashes.
- I wrote my own streaming checker (work-novelty/mycheck.py) before looking at code/verify.py. It found every variable assigned exactly once (53868 and 88116 variables) and 0 falsified hard clauses. Costs: 49978139691 (6e33df7fcb) and 49898579768 (0c0a29fa05), equal to rows.csv.
- I ran evidence/check_bound.py as REPRODUCE.md describes, then evidence/width_test.py, one at a time with nice.
  - check_bound.py printed "NO ASSIGNMENT COSTS LESS THAN 49383588273" (width 2) and "49075181227" (width 3), as in the logs.
  - width_test.py found that our networks keep limits 2 and 3 but not limits 1 and 2. No random network wider than the limit was accepted (width 2: 0 of 615; width 3: 0 of 114). The files rejected 153 of 1776 and 200 of 910 networks that are within the limit.

## 3. What the family encodes and where the files come from

- Per CLAIM.md and the file names, the encoding is BTW-BNSL by Berg, Järvisalo and Malone (AISTATS 2014), submitted to MSE 2015 by Jeremias Berg. Each node chooses one parent set (unit soft clauses, cost = -BDe x 100000). Hard clauses impose acyclicity through an order and a treewidth bound on the moral graph.
- My own checks of the score tables (extracted with evidence/bnlib.py):
  - 56 nodes.
  - Width 2: 2260 parent sets of size at most 2.
  - Width 3: 3768 parent sets of size at most 3.
  - The width-2 table equals the part of the width-3 table with at most 2 parents, with identical weights. CLAIM.md's statement is confirmed.
  - In every group the empty parent set has the highest cost (a pruned table).
- The data are hailfinder with 10000 samples, as in Parviainen, Shahrabi Farahani and Lagergren, AISTATS 2014. I read Table 1 of https://proceedings.mlr.press/v33/parviainen14.pdf myself. The hailfinder 10000 row gives BDe -502771.20 (k=2, gap 0.01), -500480.17 (k=3, gap 0.01) and -497651.87 (unbounded optimum). Times -100000 these are 50277120000, 50048017000 and 49765187000. The conversion is the one the files use: the empty network costs 69749725570, which is BDe -697497.3. Ours is below the k=2 and k=3 values.
- The family has no proceedings entry in data/metadata.md (MSE 2015 had no benchmark proceedings).

## 4. Comparison sources, row by row

Lowest value found in each source, for 6e33df7fcb (W2) and 0c0a29fa05 (W3):

- **data/mse-results**: I grepped all 2017-2026 files by hash and file name.
  - W2 appears only in 2019. Lowest cost is 50247945691 (Open-WBO-ms, 300 s); the complete track timed out.
  - W3 appears in 2017, 2018, 2020 and 2024. Lowest costs by year: 2017 52802369103 (SAT4J; the score columns were ignored), 2018 52875201949, 2020 49975317164 (TT-Open-WBO, both 60 s and 300 s), 2024 50007681202 (Loandra 300 s; the exact track FAILED for every solver).
  - Neither file is in the 2026 tracks.
- **MSE site best-cost lists** (maxsat-evaluations.github.io, fetched): W3 in 2020 and 2023 at 49975317164, and in 2024 at 50007681202. W2 is in none of the lists. The width-4 sister file is at 49927755584 in the 2022 and 2023 lists.
- **MSE 2026, Zenodo record 21358014**:
  - benchmark-metadata.csv (1216 rows) has neither hash and no BTBNSL row.
  - I read the central directory of logs.zip with HTTP range requests (173781 members, about 25 MB of directory, no full download). No member name contains either hash, so there are no 2026 logs or assignments for these rows.
- **2016 tables** (evidence/old-evaluations; I parsed them):
  - Incomplete track: lowest values are W2 52899277080 and W3 52466936580, both above ours.
  - Complete track, runs that timed out: W2 prints 46344517510 and 46664249900; W3 prints 43322155490 and 44644755290. All others are at or above 55.7 billion.
  - **My judgment: the four low values are not costs of any assignment.** All four are below the proved lower bounds I reproduced (49383588273 and 49075181227).
  - I also read check_bound.py. It is a cluster-constraint bound (sum of q plus the sum of minimum reduced costs). Each claimed parent-child order is checked against the original clauses by unit propagation. If a parent were missing from the extracted table, that would only weaken the bound, not make it unsound.
  - So these values are not published costs at or below ours.
- **RELAY** (github.com/Abrar2652/RELAY; shallow clone of HEAD dd40426, 2026-08-05; no releases):
  - Only the width-3 and width-4 files appear. Lowest positive W3 run cost is 50959516680. The 0.0 entries are parse failures (the logs show "could not convert string to float: 'h'").
  - best_known.json and mse_official_best_known.json give 50007681202 for W3.
  - No W2 entry.
- **agent-sat** (github.com/iliazintchenko/agent-sat; not listed in CLAIM.md):
  - Its README claims W3 at 49,986,819,152.
  - best-solutions.bin holds the assignment. I decoded it with my own decoder and checked it with my own checker: valid on 0c0a29fa05, cost 49986819152. This is the best valid published assignment I found for W3. It is above both the MSE 2020 value and ours.
  - No W2 entry.
  - **Disclosure gap**: CLAIM.md does not list this source. This is not material, because 49975317164 is lower anyway.
- **Other repositories**: I shallow-cloned and grepped SCOPE-MaxSAT, AAAI25-MaxSAT, SGAT-MS, DeepDist, HistLS, distributed-core-boosting and Master-Graduation-design. None has releases.
  - SCOPE-MaxSAT: lowest W3 value 50098930145.
  - AAAI25-MaxSAT: only the width-4 file (52067952316).
  - SGAT-MS vba files: 49975317164 (2020) and 50007681202 (2024).
  - SATLC: W2 65720192730 and W3 67821681960.
  - DeepDist, HistLS, distributed-core-boosting: no match.
  - Master-Graduation-design: only a manifest.
  - The maxsat-evaluation-2024 log found by GitHub code search shows a WMaxCDCL timeout with no cost.
  - The MaxSLIM supplement (Zenodo 12516816; CP 2024) has no BTBNSL rows. The CP 2025 SLS-Loandra supplement (Zenodo 15584837; zip directory read by range requests) has no result files.
- **GitHub code search**: searching for "hailfinder_10000_1_3" and both full hashes found only the sources above.
- **Literature** (last 24 months and the source papers):
  - I read the text of Berg et al. 2014; Parviainen et al. 2014; Nie et al. arXiv 1406.1411; Scanagatta et al. arXiv 1605.03392 and 1802.02468; Peruvemba Ramaswamy and Szeider arXiv 2006.13843 (AAAI 2021); and Peruvemba Ramaswamy and Szeider NeurIPS 2021.
  - Only Parviainen et al. report hailfinder 10000.
  - Web searches for 2024-2026 work on treewidth-bounded BN learning and on these MaxSAT files found no other per-instance score for this data.
  - Scores from other samples of hailfinder (other data) are not the same objective and cannot be converted.
  - An arXiv API listing query returned HTTP 429 and was not retried.
- **V3R1T4S repository** (github.com/elder-plinius/V3R1T4S, via gh):
  - TROPHY_CASE.md has no MaxSAT entry.
  - known-knowns/ (14213 tree entries) has no maxsat, bayes or treewidth family.
  - known-unknowns/optimization-benchmarks/maxsat-evaluation-best-known-cost.md has no mention of hailfinder, BTBNSL or either hash.
  - Of 1508 PRs (all states), the MaxSAT claims are #1503, #1504, #1522, #1531, #1532, #1569 and #1570. Searching PRs and issues for hailfinder, both hash prefixes, BTWBNSL and "bayesian-networks" finds nothing. No PR claims these rows.

## 5. Values CLAIM.md sets aside, and sister files

- **Unbounded score 49765187000 (Parviainen)**: it is below ours on both rows, but it is the optimum without a width limit.
  - My judgment: it is not a published cost of these files. No network is published. Their own k=3 ILP reported only -500480.17. Both files rejected every network wider than the limit in the claim's tests and in my reruns.
  - It could be a cost of the width-3 file only if the unbounded optimum had moral treewidth at most 3 and the file accepted it. Nothing public shows this, and the authors' k=3 result argues against it.
  - A small residual doubt remains for W3 only, and it is not checkable from public data. It does not change the comparison: the target compares against published costs of the file.
  - My own unbounded-width search (90 s) reached only 49939177079, so I could not test this further.
- **Sister files**:
  - Width-2 to width-3 (a W2 network is valid for W3): best public W2 50247945691 is above ours for W3.
  - Width-3 to width-2: a W3 network does not carry over unless it has width at most 2. The published W3 cost below our W2 cost (49975317164 vs 49978139691) has no published assignment. The agent-sat W3 assignment (49986819152) is above our W2 cost anyway.
  - Width-4 (49927755584 public): it is a looser limit and does not carry to W2 or W3.
  - The 1000- and 100-sample files use other data.
- **Seeding**: provenance says the starts were the team's own Loandra and CP-SAT answers, not published objects.
  - Our W3 network differs from the agent-sat network on 40 of 56 nodes' parent sets (41 of 74 arcs shared).
  - It differs from my best W3 on 41 of 56 nodes.
  - Our W2 network differs from my best W2 on 45 of 56 nodes.
  - Neither is a trivial edit (deletion, restriction, relabelling or local polish) of any published object I found.

## 6. Known gap: the 2015 per-file tables

- I made one attempt each:
  - Wayback CDX query for maxsat.udl.cat/15/*: HTTP 503, "Internet Archive services are temporarily offline".
  - The live site www.maxsat.udl.cat/15/index.html: HTTP 503.
- No open copy was found.
- My judgment: this leaves a small unverifiable residue, but it does not make either row doubtful in my view. Every later evaluation (2016-2024, with much stronger anytime solvers) stays at or above 49975317164 (W3) and 50247945691 (W2). The 2016 complete track timed out on both files.
- I state the gap plainly: a 2015 value below ours cannot be excluded by a document, only judged implausible.

## 7. Own local search

- **What I wrote**: my own simulated annealing (work-novelty/sa_net.py).
  - The state is one parent set per node. Moves replace one node's parent set.
  - Feasibility is checked first by my own acyclicity test and my own exact treewidth test (at most K) of the moral graph.
  - Then the **original file** is the arbiter: the hard clauses run in glucose4, with the 56 choice literals as assumptions. Two modes: (a) only new bests are sent to the file; (b) every move must be accepted by the file.
  - Every result below was rechecked with my own checker against data/inst. All are valid.
- **How I ran it**: one process at a time, nice 15, under 2 GB.
- **W2 (6e33df7fcb)**: no published assignment exists (none in RELAY, agent-sat, the 2026 logs or any other repository), so I started from the empty network. Time about 6 min.
  - A, structure mode, 120 s: 50012004452.
  - B, file mode from A, 120 s: **50009603600**.
  - C, file mode from empty, 120 s: 50132557510.
  - Best 50009603600 is above ours (49978139691). No run reached ours. These runs beat the board value 50247945691 within minutes, so that value is weak, but the claimed cost is lower still.
- **W3 (0c0a29fa05)**: total about 10 min.
  - From empty:
    - A, 120 s: 50029412221.
    - B, file mode from A, 120 s: 50015072625.
    - C, file mode, 120 s: 50026658235.
  - From the best valid published assignment (agent-sat, 49986819152):
    - D, file mode, 150 s: no improvement.
    - E, structure mode, 120 s: its structure-only best of 49.924 billion was **rejected by the file every time** (148999 rejections). The file-accepted best stayed at 49986819152.
    - F, file mode from D, 120 s: **49986819112**, 40 below the published assignment.
  - No run reached ours (49898579768).
- The file's extra strictness (it rejects many networks within the limit) is what blocked my structure-only searches. The claim discloses this property.

## 8. Row verdicts

- **6e33df7fcb2ffecd52a125a8d3a4fa2e (TWBound_2): PASS.**
  - Best public cost is 50247945691; ours 49978139691 is strictly below it.
  - No published cost, optimum or assignment at or below ours exists. The 2016 complete-track numbers are below the proved bound, so they are not costs.
  - My search reached only 50009603600.
  - Caveat: the 2015 tables are unavailable.
- **0c0a29fa0592bda0bdc60af531d271ae (TWBound_3): PASS.**
  - Best public cost is 49975317164. The best valid published assignment is 49986819152 (agent-sat). Ours 49898579768 is strictly below both.
  - The 2016 low values are below the proved bound. The unbounded Parviainen score belongs to a different problem and has no published network.
  - My search, started from the agent-sat assignment, reached only 49986819112.
  - Caveats: the 2015 tables are unavailable, and the agent-sat source is missing from CLAIM.md's list (not material).

Overall, for the claim as submitted: both rows strictly beat everything I could find. No tie, and no trivial edit of a published object.

pass: true
