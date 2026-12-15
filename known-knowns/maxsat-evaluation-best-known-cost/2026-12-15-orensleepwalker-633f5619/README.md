# MaxSAT Evaluation: 9 xai-mindset instances below their best known cost

## What
For each of 9 xai-mindset MaxSAT Evaluation instances (GBD hashes 2228134d6a12f837aaf01e947cf3a9b7, 288e384925e7207da8d6581d97af497f, 2a041153d2a8cd5e225db6a0a8abce81, 7ee244cc7368c15b18195db3f955a922, 8fb8f6b553c6e82b72e1ad36a8af192b, a123bf38e6677c36d1b74356c03dcf43, a5ca62b61a0f1255764b0e99e9b1a503, baa25bdccc197bb2a693215446bdcdcf, e48e53446cd9d219df86ca511e812a05; two of them, 8fb8f6b553 and a123bf38e6, are the same problem renumbered, so 8 distinct problems), the file in claim/object/ is a complete assignment to that exact file that satisfies every hard clause and has falsified-soft-clause cost 498, 504, 179, 402, 149, 149, 129, 171 and 366 respectively, each strictly below that instance's meta.db best_known_cost (unchanged at 2026-12-15T13:14:01Z) and below the lowest public cost listed in claim/rows.csv, with no claim of optimality.

These are 9 of the 11 instances of the family xai-mindset that the MaxSAT Evaluation's metadata lists as open with a best known cost (bupa and liver-disorder, which are one problem, are left out; see Disclosures).
Each file asks for a smallest decision set (a set of rules) that classifies a small data set within the allowed errors; the cost is the number of soft constraints the rules break. Every row stands on its own and can be accepted
or rejected alone. Two rows, heart-h and hungarian, are the same problem with features and examples renumbered, so the 9 rows are 8 distinct problems.

| instance (GBD hash) | data set | best_known_cost | best public cost we know | ours | below best public |
|---|---|---:|---:|---:|---:|
| 2228134d6a12f837aaf01e947cf3a9b7 | diabetes | 555 | 513 | **498** | 2.92% |
| 288e384925e7207da8d6581d97af497f | ecoli | 510 | 510 | **504** | 1.18% |
| 2a041153d2a8cd5e225db6a0a8abce81 | heart-statlog | 185 | 185 | **179** | 3.24% |
| 7ee244cc7368c15b18195db3f955a922 | cleveland | 535 | 412 | **402** | 2.43% |
| 8fb8f6b553c6e82b72e1ad36a8af192b | heart-h | 172 | 167 | **149** | 10.78% |
| a123bf38e6677c36d1b74356c03dcf43 | hungarian | 183 | 167 | **149** | 10.78% |
| a5ca62b61a0f1255764b0e99e9b1a503 | colic | 137 | 137 | **129** | 5.84% |
| baa25bdccc197bb2a693215446bdcdcf | soybean | 179 | 179 | **171** | 4.47% |
| e48e53446cd9d219df86ca511e812a05 | haberman | 371 | 371 | **366** | 1.35% |

## Check it yourself
    sh verify-it-yourself/run_checks.sh
Expected last line: PASS. It needs Python 3 (standard library only) and downloads about 4 MB of instance files, which are not redistributed here. It takes a few minutes on a laptop.

## Compared to
best_known_cost in https://raw.githubusercontent.com/maxsat-evaluations/data/main/meta.db, fetched 2026-12-14T20:00:58Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a. All 9 rows have optimal_cost 'unknown' and are not disqualified. "Best public cost we know" is the lowest cost we
found anywhere else for the same file (for heart-h and hungarian, the lower of the pair); the source of each is in the-record-we-beat/best_public.csv.

## Not claimed
Optimality; partial wins p1 or p2; anything about the data sets or classifiers beyond the cost of the given file; any search method as new.
The papers behind the files (MSE 2018 proceedings p. 43; Ignatiev, Pereira, Narodytska and Marques-Silva, IJCAR 2018) give no per-file costs.

## Disclosures
- Bundling: the kit prefers one table cell per claim. This claim holds 9 cells of one family; each can be accepted or rejected alone. Earlier merged claims in this repository did the same (pull requests 868, 1081, 1229).
- RELAY (github.com/Abrar2652/RELAY) also lists cost 0 for 5 of these instances (288e384925, 7ee244cc73, 8fb8f6b553, a5ca62b61a, baa25bdccc), in some runs. They are failed or misparsed runs, not answers: cost 0 is impossible because a hard clause would already be broken (how-we-built-it/code/zero.py; its output for all 9 files is how-we-built-it/zero_check.txt).
- Compared with: MSE results 2017-2026 and best-cost lists, RELAY, SATLC, SGAT-MS, maxrr, and the solver logs in github.com/jmhmaxsat/DeepDist, jmhmaxsat/HistLS, FurongYe/AAAI25-MaxSAT and CheungYuyam/SCOPE-MaxSAT, and the costs in teemukoukkari/distributed-core-boosting commit 0ba1672 (2026-12-15).
- Two rows are one problem: 8fb8f6b553 (heart-h) and a123bf38e6 (hungarian) hold the same data with features and examples renumbered. The 9 rows are therefore 8 distinct problems. Our answer for heart-h is our hungarian answer mapped through the renumbering; both cost 149. For both rows, best public is the lower of the pair: 167 (CheungYuyam/SCOPE-MaxSAT, on heart-h). A third file of this kind, liver-disorder, is bupa renumbered; both are left out of this claim.
- Provenance wording: how-we-built-it/PREREG.md and PROVENANCE.md (frozen text, carried over from version 1) say six rows came from CP-SAT on the plain file. In this version that holds for three rows (288e384925, 2a041153d2, 7ee244cc73); four came from the per-class tool, diabetes from a later per-class search, and heart-h from the renumbering (how-we-built-it/COMMANDS.md). Provenance is not evidence; every answer is checked on its own.

## Credits
MaxSAT Evaluations, their metadata, results and solver logs (https://github.com/maxsat-evaluations/data; https://maxsat-evaluations.github.io). Global Benchmark Database
(https://benchmark-database.de) for instance files and hashes. Benchmark authors: Alexey Ignatiev and Joao Marques-Silva (MSE 2018 proceedings, https://hdl.handle.net/10138/237139).
Public results compared against: https://github.com/Abrar2652/RELAY, https://github.com/jmhmaxsat/DeepDist, https://github.com/jmhmaxsat/HistLS,
https://github.com/FurongYe/AAAI25-MaxSAT, https://github.com/CheungYuyam/SCOPE-MaxSAT, https://github.com/teemukoukkari/distributed-core-boosting.
Run with the V3R1T4S kit: Antigravity (search), Claude Code (lead agent: checks, one search, claim), and three fresh reviewer subagents.
