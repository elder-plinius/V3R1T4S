# MaxSAT Evaluation: 15 single-cell DNA sequencing instances below their best known cost

## What
For each of the 15 single-cell-dna-sequencing instances listed in claim/rows.csv, claim/object/ holds a complete assignment to the WCNF file with that GBD hash that satisfies every hard clause and has exactly the listed cost, which is strictly below the instance's meta.db best_known_cost (meta.db fetched 2026-12-14T20:00:58Z, unchanged at 2026-12-15T03:16:12Z) and strictly below every public cost listed for it in claim/rows.csv; optimality is not claimed.

These are 15 of the 16 instances of the family single-cell-dna-sequencing that the MaxSAT Evaluation's metadata lists as open with a best known cost (the 16th, 259e7a54b9, is left out; see Disclosures). Each file asks for the most
likely mutation tree behind a noisy table of cells and mutations. Every row stands on its own and can be accepted or rejected alone.

| instance (GBD hash) | best_known_cost | best public cost we know | ours | below best public |
|---|---:|---:|---:|---:|
| 26cbedb22db28755ff285c4cc3e95627 | 1,547,430,962,711,202 | 1,547,430,962,711,202 | **1,539,737,897,422,222** | 0.50% |
| 2d655dead8d472a826a3d0beaca771f9 | 825,303,004,422,848 | 822,716,631,543,200 | **816,233,900,111,282** | 0.79% |
| 3e7323d788387d9c137d2922120cf28e | 1,078,385,915,841,721 | 1,072,641,029,828,876 | **1,066,423,655,378,042** | 0.58% |
| 4a7a9159c65f3e5798472f6e15567fc4 | 4,572,868,207,305,600 | 4,572,868,207,305,600 | **4,530,584,396,253,753** | 0.92% |
| 525bb7b659d7ef92fb2012c3efa8e401 | 247,704,136,203,892 | 247,150,113,275,636 | **246,710,476,966,194** | 0.18% |
| 52abf84a0cc41563dc7cd2ae48e9124e | 1,933,421,698,075,122 | 1,617,717,848,907,654 | **1,605,773,820,147,507** | 0.74% |
| 719f76d24ff414271f36cfcc56b018a0 | 985,724,551,960,378 | 940,603,203,580,178 | **937,411,362,795,270** | 0.34% |
| 8fb439367ee96571e2dace1b9de4a0d6 | 8,412,990,598,493,466 | 2,047,186,186,893,526 | **2,040,820,415,489,524** | 0.31% |
| a14e900d278fcaa890b78d190b9c8fa4 | 384,590,591,060,481 | 383,767,157,932,528 | **382,943,724,804,575** | 0.21% |
| af8c165964391d43eb9ba6517d2094aa | 1,497,973,685,335,542 | 1,497,973,685,335,542 | **1,483,790,936,814,584** | 0.95% |
| b136c5b771c43aa64507cd269a3ff803 | 12,522,730,322,858,662 | 3,144,137,760,578,690 | **3,104,456,106,110,096** | 1.26% |
| b772801028f42047186a2873ac961b81 | 1,144,513,018,168,104 | 1,144,513,018,168,104 | **1,142,754,472,930,336** | 0.15% |
| df6db306efdafd2a85863f3c3dbe2e92 | 3,164,173,709,717,367 | 3,164,173,709,717,367 | **3,127,014,509,130,243** | 1.17% |
| ebbfbaaa3291afffe5551c8ad158f2d6 | 660,351,384,442,107 | 652,388,698,602,009 | **648,849,727,117,521** | 0.54% |
| fcb898bbb6c0c223a643f50bdd55b1d0 | 949,478,456,536,992 | 942,400,513,568,016 | **937,792,952,450,397** | 0.49% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 111 MB of instance files, which are not redistributed here. It takes roughly 5 to 15 minutes
on a laptop, depending on the connection; the largest files have 40 million clauses.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2026-12-14T20:00:58Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. All 15 rows have optimal_cost 'unknown' and are not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file; the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; anything about the biology behind the files beyond the cost of the given file; any search method as new.
The source papers (MSE 2020 proceedings p. 60; PhISCS, PhISCS-BnB with its bioRxiv supplement) give no per-file costs. Not read: the Genome Research supplement of PhISCS and the benchmark authors' data folder (both unreachable).

## Disclosures
- Bundling: the kit prefers one table cell per claim. This claim holds 15 cells of one family; each can be accepted or rejected alone. Earlier merged claims in this repository did the same (pull requests 868, 1081, 1229).
- RELAY (github.com/Abrar2652/RELAY) lists cost 0 for some files of this family in some runs. Cost 0 is impossible for all 15 files here: unit propagation breaks a hard clause (how-we-built-it/code/zero.py; its output for all 15 files is how-we-built-it/zero_check.txt).
- Compared with: MSE results 2017-2026 and best-cost lists, RELAY, SATLC, SGAT-MS, maxrr, and the solver logs in github.com/jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT and CheungYuyam/SCOPE-MaxSAT, and the costs in teemukoukkari/distributed-core-boosting commit 0ba1672 (2026-12-15).
- The MSE 2026 solver logs (logs.zip, Zenodo record 21358014) were compared too. On 525bb7b659 PX-TT-Open-WBO-Inc prints 245505954656682, below ours, in a 60 s run; its printed assignment breaks hard clauses and MSE marks it incorrect, so we do not count it.
- Left out: 259e7a54b9, the 16th open instance of the family. Our answer (726263903181897) is below its best_known_cost, but a crashed MSE 2026 run of the same solver printed 726139624307754 without an assignment, and we cannot rule that value out.
- Public assignments exist for six of these rows (MSE 2026). A local clean-up of the best of them (single cells and mutations moved to the best place in the same tree) gives the costs below; ours is lower on all six. For the other nine rows we found no public assignment, so this test could not be made.

| row | best public assignment after clean-up | ours |
|---|---:|---:|
| 26cbedb22d | 1541686076698357 | 1539737897422222 |
| 4a7a9159c6 | 4546952139369510 | 4530584396253753 |
| 525bb7b659 | 247264499894450 | 246710476966194 |
| af8c165964 | 1497208799335472 | 1483790936814584 |
| b772801028 | 1144513018168104 | 1142754472930336 |
| df6db306ef | 3142939880810439 | 3127014509130243 |

- Five instance files are in the old WCNF format (the frozen CLAIM.md says six; the CRITERION reviewer counted five, which is correct); their GBD hash is that of the same clauses in the new format.
- All answers come from exploratory searches; no answer started from a published assignment. The answers may not be optimal, and later results may be lower.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark authors: Farid Rashidi Mehrabadi, Salem Malikic and S. Cenk Sahinalp (MSE 2020 proceedings,
https://hdl.handle.net/10138/318451). Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist,
https://github.com/jmhmaxsat/HistLS, https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT,
https://github.com/teemukoukkari/distributed-core-boosting. Run with the V3R1T4S kit: Antigravity (search), Claude Code (lead agent: checks, clean-up pass, claim), and three
fresh reviewer subagents.
