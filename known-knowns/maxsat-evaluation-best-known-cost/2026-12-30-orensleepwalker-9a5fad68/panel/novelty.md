# NOVELTY review: railway-timetabling, 10 MaxSAT Evaluation instances below best known cost (claim version 9)
context: fresh subagent started for this claim only

Role: NOVELTY. I read CLAIM.md, rows.csv, target.md, REPRODUCE.md, provenance/README.md, evidence/reviewer_search.md, evidence/distance_objects.txt, evidence/reviewer_final_checks.txt, evidence/reviewer_rounds_2026-12-29_30.txt, evidence/polish_all.txt, evidence/polish_best_per_row.txt, data/metadata.md and the code in evidence/reviewer_lns/. I modified nothing under claim/. Scratch files are in panel/work-novelty/. All times below are UTC.

## 1. Status source (fetched once)

- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Fetched 2026-12-30T13:56:19Z. HTTP 200, 13,120,574 bytes, one request, no retry.
- sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. This is byte-identical to data/meta.db, which was fetched 2026-12-30T13:41:03Z.
- I loaded it into sqlite. For all ten hashes the row has family railway-timetabling, disqualified 'no', optimal_cost 'unknown', and best_known_cost exactly as in rows.csv:

| hash | best_known_cost |
|---|---:|
| 4c1825b8c1 | 25442 |
| 6ad341a037 | 2015921 |
| 7570163210 | 459066 |
| 7e0aa11845 | 1051060 |
| 8e1a344085 | 73906 |
| aa5346e0ca | 43961393 |
| e261b085f6 | 152915 |
| f6b1ac2b4f | 185457 |
| f891f51339 | 3635104 |
| f980ce9d08 | 116348 |

## 2. What the family encodes, and where the files come from

- MSE 2020 proceedings, page 53 (Reisch and Großmann, "Railway Timetabling Benchmarks"): I fetched maxsat-evaluations.github.io/2020/mse20proc-draft.pdf and read the page.
  - Each file is a maximum (weight) independent set of freight-train slots from a column-generation run (Synoptics / DB network).
  - Every edge is a hard clause ¬v∨¬w and every slot is a unit soft clause, so cost = number (or weight) of slots left out.
  - The source is an industrial instance generator, not a public library with its own record tables. The target's pitfall about source libraries therefore does not apply.
- Authors' own upper bounds:
  - Table I (unweighted): SingleDay15 25507, MultiDay1 73903, MultiDay2 116350, MultiDay3 152915, MultiDay4 185424.
  - Table II (weighted): SingleDay15 3647369, SingleDay37 44038586, MultiDay2 460028, MultiDay3 1053071, MultiDay4 2018469.
  - All are above ours. The lower bounds (LP) are all below ours.
- Literature, last 24 months and earlier. I searched the web and the OpenAlex list of the 14 works citing the EJOR paper (DOI 10.1016/j.ejor.2021.01.006).
  - Citing works from 2024-2026 are on other problems: single-slot construction (SSRN 2026), high-speed passenger/freight coordination (2026), periodic timetabling (2025), train dispatching clique 0/1 programs (2025), traction power (2024).
  - The 2023 ASOC genetic-programming MIS paper uses 131 literature MIS instances, not these files.
  - I found no paper reporting a cost, optimum or bound on these MSE files below ours.
- EJOR preprint result for SingleDay15 (as reported in CLAIM.md): 5101 slots, i.e. cost 25528 on this file; upper bound 5118 slots (cost 25511). Both are above 25417.
  - I checked the arithmetic: the file has 30629 soft slots, so cost 25417 means 5212 slots kept.

## 3. Public result repositories and lists checked (each row's minimum value)

| source (fetched 2026-12-30) | what I did | result |
|---|---|---|
| RELAY (Abrar2652/RELAY) | Head still dd40426 (2026-08-05), no releases. Downloaded dataset/full/relay_bench_runs.csv and all 327 result/log/json/csv files under results/ and dataset/full/; scanned every record naming a railway instance. | Positive minima: MultiDay_2_weighted 459027 (spb 300 s 2021, the claim's best public for 7570163210), MultiDay_1(_weighted) 73920, MultiDay_3 153017, MultiDay_3_weighted 1051325, MultiDay_4 185588, MultiDay_4_weighted 2016063, SingleDay_15 25462, SingleDay_15_weighted 3635294, SingleDay_37_weighted 44007442. The cost-0 runs are failed runs, as CLAIM.md says. |
| FurongYe/AAAI25-MaxSAT | Head 17d376c, no releases. Downloaded processed/best-found*, raw_info*, best_f_and_t*, and all 8 raw zips; took the min "o" line in every railway log. | SingleDay_15 25426, SingleDay_15_weighted 3633325, SingleDay_37_weighted 43941819 (all MaxFPS), matching rows.csv. MultiDay minima are all above best_known_cost. |
| nnarodytska/maxrr | Downloaded isle/results_wt.txt, run_wt.txt, solved_guropy lists. | Only RC2 bounds (e.g. MultiDay_2_weighted LB 431095 / UB 541007); every upper bound is above ours. The railway files are in its "unsolved" lists. |
| whyte-yhy/SATLC, sotam2369/SGAT-MS vba files | Fetched and scanned. | No value below best_known_cost. |
| MSE site best-cost lists | 2020 (unweighted/weighted), 2022 (unweighted/weighted), 2023, 2024. | Railway values all above best_known_cost (e.g. unw.SingleDay_15 25541, wei.MultiDay_2_weighted 464813). The hashes are not in 2023/2024. |
| claim/data/mse-results/ (2017-2026) | For every row with our hash, took the minimum value ≥ half of ours. Columns in 2017-2021 are scores or times, so values below that are ignored. | The minimum equals best_known_cost on every row; it comes from a 2026 anytime track. |
| Kept MSE 2026 logs (evidence/mselogs/) | Minimum "o" line per log. | Never below best_known_cost; no crashed lower value. |
| DeepDist, HistLS, distributed-core-boosting, SCOPE-MaxSAT | Latest commit and releases. | No commit after the claim's comparison (4d89978, 725aa6a, 0ba1672, 22c7803); no release assets. |
| maxsat-evaluations/data | Latest commit. | 7b52058, 2026-10-07. |
| GitHub code search | Searched the instance names and two hashes. | Only the repositories above, plus DietVds/CertifiedMaxSAT, which lists file names only (pushed 2025-01). |
| V3R1T4S repository | TROPHY_CASE.md: no MaxSAT or railway entry. known-knowns/: no maxsat folder. All 1574 pull requests (open, closed, merged): no railway or railway-timetabling claim; PR search for the hashes, SingleDay and MultiDay returned nothing. The MaxSAT claims are the sister claims named in CLAIM.md (1503, 1504, 1522, 1531, 1532) and unrelated families (1569-1572). | No conflict. |

I did not re-download the Zenodo logs.zip myself. I relied on the claim's polish of all 502 logs (evidence/polish_all.txt) and on the 30 kept logs, which I checked as above.

## 4. My own search on published-derived answers (the key test)

### Method

I wrote my own small local-improvement program (panel/work-novelty/scripts/lns2.py, about 120 lines). It is different from evidence/reviewer_lns/lns.py:

- Exact CP-SAT crossover: it re-solves each part of the slots where two published-derived answers differ, plus a one-step ring of neighbours.
- Much larger regions: 1500 to 10000 slots, grown half the time from 1-tight slots (slots outside the answer with exactly one conflicting slot inside it).
- CP-SAT limits of 15 to 30 s per region instead of 3 s.

The graphs come from evidence/reviewer_lns/dump.cpp, which I built myself. Every run started from evidence/reviewer_final_slots/<hash> (the final reviewer answer, which descends from published MSE 2026 assignments), took under 10 minutes on one core at nice 15, and stayed under 2 GB.

### Results

| row | runs | start | end | ours |
|---|---|---:|---:|---:|
| f980ce9d08 | (a) crossover with reviewer_final_ils, reviewer_final_v8 and the best MSE log (BouMS 1707 s), then regions 800-3000 / 10 s, 1151 regions; (b) regions 1500-5000 / 15 s, 1531 regions | 116338 | 116338 (no gain) | 116333 |
| 8e1a344085 | regions 2000-6000 / 15 s, 537 regions | 73897 | 73897 | 73893 |
| e261b085f6 | regions 1500-5000 / 15 s, 1678 regions | 152907 | 152907 | 152903 |
| f6b1ac2b4f | regions 1500-5000 / 15 s, 2626 regions | 185406 | 185406 | 185401 |
| 4c1825b8c1 | crossover with reviewer_final_ils (4302 differing slots), then regions 3000-10000 / 30 s, 34 regions | 25419 | 25419 | 25417 |

Every crossover gave no gain. No run reached ours or lower on any row.

I also re-scored the five objects on the conflict graph: 25417, 73893, 152903, 116333 and 185401, with 0 conflicts, all equal to rows.csv.

I did not run my own search on the five rows with large margins: 7570163210 (35), 7e0aa11845 (58), f891f51339 (63), 6ad341a037 (151) and aa5346e0ca (5438). For those I rely on the claim's round log (evidence/reviewer_rounds_2026-12-29_30.txt), which ends with a no-gain round on each.

### Adequacy

The evidence (polish of all 471 published assignments, hours of the iterated local search, and region-search rounds until a full round gave no gain, including 200-1200-slot regions on the near rows) plus my own different neighbourhood find nothing at or below ours.

The objects that descend from reviewer answers name their seeds (CLAIM.md Disclosures, provenance/README.md, evidence/distance_objects.txt). They beat what trivial edits of the seeds give:

- Best polish is 25 to 44597 above ours.
- The objects differ from the nearest published assignment in 3 to 11% of variables and from the final reviewer answer in 2 to 10.6%.

So, under the kit's rule, they are not trivial edits of a published object. The margins over the reviewer search are thin (2-5 on five rows), and a longer or different search could go lower. But nothing public, and nothing a short search of mine reached, is at or below ours.

## 5. Per row: best public cost found and verdict

| row | best_known_cost | best public I found | best polish / reviewer search (claim) | my search | ours | ours strictly below everything known? |
|---|---:|---:|---:|---:|---:|---|
| 4c1825b8c1 (SingleDay_15) | 25442 | 25426 (AAAI25 MaxFPS); EJOR preprint 25528, authors' bound 25507 | 25442 / 25419 | 25419 | 25417 | yes (by 9 public, by 2 reviewer) |
| 6ad341a037 (MultiDay_4_weighted) | 2015921 | 2015921 (MSE 2026); authors' bound 2018469; RELAY 2016063 | 2015831 / 2014470 | not run | 2014319 | yes |
| 7570163210 (MultiDay_2_weighted) | 459066 | 459027 (RELAY spb) | 459052 / 458637 | not run | 458602 | yes |
| 7e0aa11845 (MultiDay_3_weighted) | 1051060 | 1051060 (MSE 2026); RELAY 1051325 | 1051023 / 1050340 | not run | 1050282 | yes |
| 8e1a344085 (MultiDay_1) | 73906 | 73903 (authors' bound, MSE 2020 p.53); RELAY 73920 | 73906 / 73897 | 73897 | 73893 | yes (by 10 / 4) |
| aa5346e0ca (SingleDay_37_weighted) | 43961393 | 43941819 (AAAI25 MaxFPS) | 43951480 / 43912321 | not run | 43906883 | yes |
| e261b085f6 (MultiDay_3) | 152915 | 152915 (MSE 2026 and authors' bound) | 152915 / 152907 | 152907 | 152903 | yes (by 12 / 4) |
| f6b1ac2b4f (MultiDay_4) | 185457 | 185424 (authors' bound) | 185456 / 185406 | 185406 | 185401 | yes (by 23 / 5) |
| f891f51339 (SingleDay_15_weighted) | 3635104 | 3633325 (AAAI25 MaxFPS) | 3633714 / 3628936 | not run | 3628873 | yes |
| f980ce9d08 (MultiDay_2) | 116348 | 116348 (MSE 2026); authors' bound 116350 | 116348 / 116338 | 116338 | 116333 | yes (by 15 / 5) |

None is a tie. No row fails NOVELTY.

## 6. Known gaps in CLAIM.md

I made one attempt to find an open copy of each: an OpenAlex open-access lookup.

- **EJOR 2021, published version.** It is listed only as a Refubium green copy (doi 10.17169/refubium-27602, the accepted/submitted version); I found no open copy of the publisher version.
  - Its benchmark table covers unweighted SingleDay2/3/12/15/37 on graphs that, by the paper's own upper bound (5118 slots), are not this file: ours keeps 5212.
  - It has no MultiDay or weighted graph.
  - Not doubtful for any row. The most it could touch is 4c1825b8c1, and a cost below 25417 on a graph whose printed bound is 5118 slots is not possible.
- **KI 2020 "Stable Resolving" (LNCS 12325).** OpenAlex reports it closed (no open copy). It uses MSE 2019 instances, which predate this family's submission in 2020, and the dissertation chapter with the same title gives no railway-timetabling cost. Not doubtful.
- **Dissertation chapters 4, 8, 9 and 10.** These are not in the online copy. By title and abstract they cover other subjects (couplings and brakes, delay propagation, simulation). Not doubtful. A small residual risk remains and should stay disclosed.
- **MoonshotAI/TCSExam.** I did not check it independently. The claim says its reference costs equal best_known_cost.

## Verdict

All ten rows are strictly below every public cost I found: the meta.db best_known_cost, the MSE 2020-2026 results and best-cost lists, the authors' bounds, RELAY, AAAI25-MaxSAT, maxrr, SATLC, SGAT-MS and the EJOR preprint. They are also below polish of the published assignments and below the claim's reviewer searches. My own, different short searches from the published-derived reviewer answers did not reach ours on any of the five thin rows. The known gaps do not make any row doubtful. The margins over the reviewer search are thin (2-5 on 4c1825b8c1, 8e1a344085, e261b085f6, f6b1ac2b4f, f980ce9d08) and should remain disclosed.

pass: true
