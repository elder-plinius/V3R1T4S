# NOVELTY review: atcoss claim version 2 (atcoss_mesat_15, atcoss_sugar_15)
context: fresh subagent started for this claim only

Role: NOVELTY. I read only claim/ (left unchanged) and public sources. Scratch files are in panel/work-novelty/.
I ran one process at a time, each started with `nice -n 15`.

## 1. Status source (one fetch, no retries)
- URL: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db
- Fetched 2026-12-21T23:31:23Z, HTTP 200, 13,120,574 bytes, sha256 68255bd6...cd32b4a. The bytes are identical to claim/data/meta.db.
- Rows (loaded into sqlite):
  - b95022969e00a1317f9cd318f05edaf7: family atcoss, disqualified no, optimal_cost unknown, best_known_cost **40**.
  - 0c4122e04221baafe839e46864b7cf9f: family atcoss, disqualified no, optimal_cost unknown, best_known_cost **28**.
  - Both rows meet the target's eligibility conditions. Upstream data repo head: 7b52058b, 2026-10-07.
- claim/data/mse-results/*.csv: all 56 files have the same git blob hash as upstream results/ (the only upstream file not copied is 2026-summary.md).
- MSE result rows, 2017-2026:
  - mesat_15: lowest cost column value 40 (Loandra 2020 and 2021, Satlike-ck 2021). Others: maxroster 70 (2017) and 60 (2018), 49 (2023), 100 (2021 at 60 s).
  - sugar_15: lowest 28 (2023: LOANDRA, NuWLS-c-FPS, tt-open-wbo-inc, NuWLS-c_band). Others: 30, 39, 40, 44, 49, 50, 76, 86.
  - Neither file appears in 2024 or 2026. Every exact-track run timed out.

## 2. What the family is and where it comes from
- I read Stojadinović's thesis (Univ. Belgrade 2016, phaidrabg.bg.ac.rs o:15317, open copy, ch. 4.1). The family is the ATCoSSP air-traffic-controller monthly shift schedules for Vršac airport.
  - Instances 1-18 are real; 19-22 are generated hard instances.
  - The thesis says the instances were given to the SAT Competition 2014 and to the MaxSAT evaluation.
  - Its Partial MaxSAT instances were produced with Sugar; meSAT is the author's own encoder.
  - So "mesat"/"sugar" most likely name the encoder of the same schedule instance.
- I could not confirm CLAIM.md's statement that the mesat files have five shift types and the sugar files four, "so mesat_15 and sugar_15 are different problems". Pairs with proven optima agree (01: 20/20, 06: 20/20, 10: 13/13, 11: 50/50, 12: 12/12). The wording is unsupported, but it does not change the verdict: if the two files encode one problem, mesat_15's best public cost carried over from sugar_15 would be 28, still above 20.
- The family is not a public library with its own record table, so the source-library pitfall reduces to the papers below.

## 3. Literature and papers on the same problem (other objective or unit)

**Thesis, Table 4.4 (600 min runs, thesis objective).** For instance 15 the values are:
- best 4, Yices; the caption marks optima in italics, and italics are lost in text extraction;
- 18, Sugar linear; 20, Sugar CSP; 42, clasp; 66, MiniSat.

Conversion to the file's cost: none is known, and the evidence shows the thesis objective is not the file's cost.
- Instance 5: thesis 6 against a proven file optimum of 10 (meta.db mesat_05, and 2014/2016 OPT runs).
- Instance 10: thesis 16 against a proven file optimum of 13.
- Instance 15: I reproduced that no file assignment of cost ≤ 9 exists (section 6), so the thesis's 4 cannot be a cost of either file.
- The thesis's 18 and 20 therefore do not carry over either. No schedule or assignment is published.

**Stojadinović, JITA 5(2015) 81-87 (open PDF), Table 2 (60 min runs, thesis model).** Instance 15: 102, 102 and 28. No value below 20; same caveat about the model.

**CP 2014 paper (Stojadinović).** Paywalled; I did not read it. It predates the thesis, and the thesis reports the later and better numbers.

Exact-name web search for "atcoss_sugar_15" and "atcoss_mesat_15": no hits. A search on the family and problem over the last 24 months found no later paper with per-instance values.

## 4. Public result repositories
- **RELAY** (Abrar2652/RELAY, shallow clone of head dd40426a, 2026-08-05; no releases).
  - best_known lists: 40 and 28.
  - Raw runs: inf for most solvers, but **0.0** for nuwls, nuwls_c and satlike on the 2022/2023 copies of both files (relay_bench_runs.csv, results/*/…raw.json).
  - Judged as artifacts, not costs:
    - the same solvers print 0.0 on about 2,300 run rows of 2022-2024 instances whose MSE best is > 0;
    - they print 0.0 on mes.atcoss_mesat_10 and sug.atcoss_sugar_10, whose proven optimum is 13;
    - a 0 on our files contradicts the cost ≤ 9 UNSAT result;
    - the dataset card says instances over 10,000 clauses were filtered out, and these files have 744k and 1.6M clauses.
- **DeepDist and HistLS** (jmhmaxsat; heads of 2025-12-03; zip result archives read in place).
  - Most runs end with "c Error: hard clause … is not satisfied".
  - Only valid o-lines: sugar_15 at 42 and 46. None on mesat_15.
- **SCOPE-MaxSAT** (head 2026-09-08). sugar_15 best 28 or 30. No finite cost for mesat_15.
- **AAAI25-MaxSAT** (FurongYe, head 17d376c1). best_mse23-uw.csv: 40 and 28. best-found CSVs are empty for these files. The raw logs carry no o-lines for them.
- **SGAT-MS vba files** (head 2026-03-18):
  - mesat_15: 40 (2020), 100 (2021), 40 (2023);
  - sugar_15: 39 (2020), 28 (2022, 2023).
- **SATLC** (whyte-yhy): -1 (no solution) on every copy of both files.
- **distributed-core-boosting** (teemukoukkari, head 0ba16724, 2026-12-13): neither hash is in benchmarks/costs2026.csv, reference-costs.csv or the open lists, so it reports no result for these files. I did not unpack its 24 log tarballs.
- **This repo** (elder-plinius/V3R1T4S):
  - TROPHY_CASE.md: no MaxSAT or atcoss entry.
  - known-knowns/ (98 folders): none for MaxSAT.
  - 1,469 open and closed PRs: the MaxSAT claims are #1503, #1504 and #1522 (other families). PR/issue/code search for "atcoss" returns nothing.

## 5. The 2014 and 2016 evaluation tables (claim/evidence/old-evaluations)
I parsed the four tables myself (my own parser, panel/work-novelty/tcheck.py and atc.py).

The values the claim sets aside, all in timeout cells (S = N/A, T = TO, colour "Time Out"):
- 2014 Eva500a: 7 on mesat_15, 5 on sugar_15.
- 2016 maxino16-c10 and maxino16-dis: 10 on both files.

The table legend calls the O value "Best solution found". My judgement is that these are not published costs of answers:
- **Proven optima, whole table.** Against proven optima, timeout O values sit below the optimum 42 times for Eva500a, 26 for maxino16-c10 and 50 for maxino16-dis. They are above it 0 times. The claim's counts (50/28/50) differ slightly because I counted only T starting with "TO"; the conclusion is the same. A real answer can never cost less than the optimum.
- **Proven optima, inside atcoss itself.**
  - mesat_05: optimum 10, but Eva500a printed 6 (2014) and maxino16 printed 7 (2016).
  - sugar_10: optimum 13, but maxino16 printed 12.
  - mesat_10: maxino16-c10 timed out at 13, which equals the optimum maxino16-dis proved.
  - On every atcoss file with an MSE upper bound, the maxino16 value is at or below that bound (mesat_02/03 40/24 vs 50; mesat_04 20 vs 30; mesat_18 and sugar_18 10 vs 12).

  These numbers behave as lower bounds.
- **Bound check.** 5 and 7 are impossible on these files: I reproduced cost ≤ 9 UNSAT (section 6).
- **What 10 means.** It equals the lower bound and is not excluded as an optimum, but no assignment behind it is published. It is a lower bound, not a cost at or below ours.
- **Other values for the two files:** 75, 124, 136, 157, 301 and 2000 (2000 also exceeds the number of soft clauses, so it is not a cost). All are above 20.
- **Incomplete tracks 2014 and 2016:** no values.

## 6. My own checks
- `sha256sum -c SHA256SUMS`: all OK.
- My own streaming checker (work-novelty/mycheck.py), run on both objects against data/inst:
  - 0c4122e042: all 55,429 vars assigned, 743,965 hard clauses, 0 violated, **cost 20**.
  - b95022969e: all 465,243 vars assigned, 1,600,126 hard clauses, 0 violated, **cost 20**.
- evidence/bound.py with K = 9 (I read the code first; its GBD-hash assertion passed):
  - sugar_15: UNSAT in 64 s, 183 MB.
  - mesat_15: UNSAT in 67 s, 341 MB.
  - Logs: work-novelty/bound_*_k9.log.
  - This is a solver verdict with no checked proof file, as CLAIM.md says.

## 7. Known gaps named in CLAIM.md
- **2015 evaluation per-file tables.** I made one try on 2026-12-21T23:37Z:
  - Wayback CDX for www.maxsat.udl.cat/15/detailed/complete-pms-industrial-table.html and incomplete-pms-industrial-table.html returned no captures;
  - a wildcard query returned "Internet Archive: Temporarily Offline".
  - I found no open copy, so the 2015 values remain unknown.

  I judge this a residual risk, not enough to make a row doubtful. Across 2014, 2016 and every MSE 2017-2023 run, no solver produced an actual answer below 28 (sugar_15) or 40 (mesat_15). The only numbers below 20 behave as lower bounds.
- **Cost 10 not excluded.** This does not affect novelty: no published answer costs 10.
- **Bound on 9 rests on unchecked SAT verdicts.** I reproduced it with the same solver. It matters only for dismissing 5, 7 and the thesis's 4. Even without it, those numbers are not costs of answers: the 5 and 7 behave as lower bounds by the statistics above, and the thesis's objective is shown to differ from the file's cost by instances 5 and 10.

## 8. Row by row
| row | best public cost found | ours | strictly below? |
|---|---:|---:|---|
| b95022969e (atcoss_mesat_15) | 40 (MSE 2020/2021/2023; meta.db); 28 if sugar_15's cost is carried over as the same problem | 20 | yes (by 20; by 8 against the carry-over) |
| 0c4122e042 (atcoss_sugar_15) | 28 (MSE 2023; meta.db; SCOPE; AAAI25) | 20 | yes (by 8) |

Numbers below 20 that I judged not to be answer costs:
- 2014/2016 timeout values 5, 7 and 10 (lower bounds);
- RELAY 0.0 (parser artifact);
- thesis values 4 and 18 (a different objective, no conversion, no assignment published).

Neither object is seeded from a published object: the provenance says starts were the authors' own. In any case there is no published assignment for these files to polish. Neither row is a tie.

## Verdict
Both rows strictly beat every public cost of an answer I could find for these exact files and their sister file.

Risks that remain:
- the unarchived 2015 tables;
- one could read the 2016 "Best solution found" column literally. As CLAIM.md itself says, a reader who counts maxino16's 10 as a cost must reject both rows. I do not count it, because the evidence above shows those cells are lower bounds.

CLAIM.md's explanation of the mesat/sugar difference (shift types) is unsupported and should be reworded, but it does not affect novelty.

pass: true
