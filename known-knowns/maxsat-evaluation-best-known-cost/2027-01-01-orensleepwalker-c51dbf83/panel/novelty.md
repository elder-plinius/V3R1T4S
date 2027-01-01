# NOVELTY review: gen_mult_4_6_9999.wcnf (0ed4e0889677022a393042654bb6e01d), cost 344
context: fresh subagent started for this claim only

Result: 344 is strictly below every public cost I found. The lowest genuine public cost is 346. My own search tied 344 (3 of 8 runs) but never went below it.

## Status source
- Fetched once: https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, 2027-01-01T01:44:53Z, HTTP 200. The file is byte-identical to data/meta.db (sha256 68255bd6...).
- Row: family approximately-propagation-complete, optimal_cost `unknown`, best_known_cost `348`, disqualified `no`.
- Object: my own checker, run on data/inst/ and object/, found 11561 variables each assigned once, 0 broken hard clauses and cost 344. gbdc.wcnfhash of the instance returns the claimed hash. SHA256SUMS all OK.

## What the file encodes, and the source paper
- The file comes from the tool optic (github.com/progirep/optic). Its generator builds a multiplier of two 4-bit inputs to the low 6 output bits, 14 variables and no auxiliary variables. "9999" means the call `--approx 99 99`, the column (inf, inf) of the paper.
- I read the authors' open copy of Ehlers and Palau Romero, SAT 2018 (https://www.ruediger-ehlers.de/papers/sat2018.pdf), and its erratum page, which changes only a caption. The table row "Multiplier, 4 to 6 bits" reads:

| column | clauses |
|---|---|
| (inf, inf), this file | timeout |
| (2, inf), (3, inf), (3, 3), (inf, 1) | timeout |
| Greedy | 375, quality (x, 10), so not shown to meet this file's requirement |
| (1, inf) | 4931 |
| GenPCE | 4936 |

- No published size is at or below 344. The optic repository has saved multiplier encodings only for 1_1, 1_2, 2_2, 2_4, 3_5 and 4_4, and none for 4_6.
- Later work: I searched the web and the papers OpenAlex lists as citing this one, and read Brain 2021 and the CEUR Vol-4289 multiplier paper. None gives a size for this encoding. A 2008 MiniSat list post reports 39 variables and 134 clauses for 4-bit multiplication; it has auxiliary variables and no such propagation requirement, so it does not carry over.
- Wording error in CLAIM.md (no effect on the cost): a propagation level of 99 exceeds the number of variables, so this file does not ask that unit propagation find every implied literal. It asks for full conflict propagation: every partial assignment that cannot be completed must trigger unit propagation or a conflict. Full propagation completeness is the (1, inf) column. CLAIM.md is right that the paper gives no size for this file, but the paper does give the three sizes above for the same multiplier under other settings.

## Sister files
gen_mult_4_6_991 (best 134) has a weaker requirement; its answer cannot satisfy this file, where at least 279 clauses are needed. gen_mult_4_6_299 (optimum 2424) is far larger. The 4_4, 4_5, 4_7 and 5_5 files encode other functions. I found no published answer that carries over at 344 or less.

## Public costs for this exact file
| source | lowest |
|---|---:|
| MSE 2018 / 2019 / 2020 | 355 / 353 / 353 |
| MSE 2023 best-cost list | 353 |
| MSE 2024 anytime (claim data and the site's own tables) | 348 |
| RELAY, commit dd40426a, all files naming the instance (zeros are failed runs) | 349 |
| DeepDist repository, 15 result archives: USW-LS | **346** |
| DeepDist repository, next best (DeepDist-alt1, alt2, MaxFPS, SPB-MaxSAT, SPB-MaxSAT-c-FPS) | 349 |
| SCOPE-MaxSAT | 348 |
| SATLC | 383 |
| SpinSAT (benchmark runs, not named in CLAIM.md) | 371 |
| SGAT-MS, Auto-MaxSAT, MSE 2024 best-cost list, RELAY best-known lists | 143 (see below), else 353 |

- HistLS (weighted files only), AAAI25-MaxSAT, distributed-core-boosting, agent-sat and nnarodytska/maxrr do not contain the file name or hash.
- **Best public cost: 346. Ours, 344, is strictly below it.**

## The value 143
It is not a published cost of this file.
- It appears in the MSE 2024 list 2024/results/anytime/best_costs.csv and in lists with the same value (SGAT-MS, Auto-MaxSAT, RELAY). No solver run or assignment reports it; the best run that year was 348.
- It is impossible. I read evidence/check_bound.py, found the argument sound (a whole-number dual bound) and ran it: every assignment costs at least 279.
- The list is unreliable in general: of the 959 entries I could match to a proven optimum in meta.db, 190 are below that optimum.

## This repository (github.com/elder-plinius/V3R1T4S)
TROPHY_CASE.md has no MaxSAT entry and known-knowns/ has no MaxSAT folder. The open and closed pull requests include ten MaxSAT claims (1503, 1504, 1522, 1531, 1532, 1569-1572, 1638); by title none is in this family, and searches for the hash and file name return nothing.

## Published assignments and my own search
- I found no published assignment. The instance was not used in MSE 2026: meta.db lists no 2026 use, and the file index of logs.zip (Zenodo 21358014, read by range request, 173781 members) has no member for this hash or name. The DeepDist logs, including the 346 run, print costs only. The 346 is therefore a printed cost that I could not check, and I had no published start.
- I wrote my own weighted swap local search for the covering problem, with my own reduction (108459 requirements, 7920 candidates), started from nothing: 8 seeds of 240 s, 32 minutes in total. A planned 12-seed batch was stopped after these 8.

| seed | 7000 | 7001 | 7002 | 7003 | 7004 | 7005 | 7006 | 7007 |
|---|---|---|---|---|---|---|---|---|
| best | 344 | 344 | 346 | 344 | 345 | 346 | 345 | 345 |

- An earlier 60 s trial of the same search ended at 347, and a slower first version at 361 after 30 s.
- Three runs tie 344 and none goes lower. My separate checker confirmed the three answers on the original file. They share 185 to 200 of 344 chosen clauses with the object, so 344 is reached at quite different places.
- This tie is my own unpublished work, not a prior public result. It shows that 344 is easy for a dedicated covering search, as CLAIM.md discloses. It does not show that 344 is optimal.
- The object is not a small edit of a published one, because no published assignment exists to edit.

## Gaps
- Not proved optimal (bound 279). This does not affect novelty.
- The source paper, named as a gap in CLAIM.md, has an open copy. I read its results table and definitions, and they leave no doubt about the row.
- I did not read the MSE 2018 proceedings entry for the family: the link returned a web page, not the document. The same author's paper gives no size for this file, so I do not consider the row doubtful on this account.
- The margin is small (2 clauses), and an unpublished or unindexed lower value cannot be excluded.

## Row verdict
0ed4e0889677022a393042654bb6e01d: best public 346, ours 344, strictly below. Novel as far as public sources show.

pass: true
