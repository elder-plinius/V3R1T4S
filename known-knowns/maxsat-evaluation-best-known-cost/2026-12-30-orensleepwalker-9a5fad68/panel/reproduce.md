# REPRODUCE review: railway-timetabling, 10 MaxSAT instances below best_known_cost (claim version 9)
context: fresh subagent started for this claim only

## Scope and method

I read claim/CLAIM.md, claim/target.md and claim/REPRODUCE.md. Before I opened claim/code/verify.py, I wrote my own streaming checker in C++ (work-reproduce/mycheck.cpp). I wrote it from the definition in REPRODUCE.md steps 2-3, quoted here:

> "lines starting with 'c' are comments. New format: `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Old format: header `p wcnf <vars> <clauses> <top>`; a clause of weight >= top is hard. Literal l > 0 means variable l is true, l < 0 that it is false. Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal."
> "Object (<hash>.sol.xz): `v`, then one signed literal for each variable 1..n."

The target's success criterion asks for the same thing: a complete assignment that satisfies every hard clause and whose falsified soft weight is strictly below B.

How my checker works:
- It reads the whole object first. It rejects a non-integer token and any variable given twice.
- It then streams the WCNF through `xz -dc`. It needs every clause to end in 0, and it sums the weights in 128 bits.
- It sets n = max(the "nvars" in the std_wcnf header comment, the largest variable used in a clause). It requires every variable 1..n to be assigned exactly once and nothing above n.
- If a literal's variable is unassigned, the checker counts that and fails the object.

Every process ran alone under `nice -n 15`. Peak memory was about 30 MB.

## Results

| check | how | result |
|---|---|---|
| SHA256SUMS | `sha256sum -c SHA256SUMS` from inside claim/ | 177/177 OK. The folder has 178 files, which is these 177 plus SHA256SUMS itself. |
| rows.csv object_sha256 and instance_sha256 | hashlib against the listed files | 10/10 match. The paths are object/<hash>.sol.xz and data/inst/<hash>.wcnf.xz. |
| Identity | `gbdc.wcnfhash(data/inst/<hash>.wcnf.xz)` (research venv) | 10/10 return the row's hash |
| meta.db | loaded data/meta.db (SQL dump) into sqlite3 through Python, then `select family, disqualified, optimal_cost, best_known_cost from features where hash=?` | Each of the 10 rows has exactly 1 match: railway-timetabling, 'no', 'unknown', best_known_cost equal to the rows.csv value. No row is aes or aes-key-recovery. data/fetched_utc.txt says 2026-12-30T13:41:03Z. I did not re-fetch it, because that is the CRITERION/NOVELTY scope. |
| Objects (own checker) | mycheck on each instance and its object | 10/10: all variables assigned exactly once, 0 hard clauses broken, cost exactly equal to `ours`. The variable, hard and soft counts equal rows.csv `variables`, `hard_clauses` and `soft_clauses`. A second full run gave identical output (deterministic). |
| Inequalities | from rows.csv, with `ours` recomputed | 10/10: ours < public_best <= best_known_cost, ours < polish_best, ours < reviewer_best. The below_public, below_polish, below_reviewer and below_public_pct columns all match. |
| reviewer_best | I scored every evidence/reviewer_final/<hash>.sol.xz with mycheck | 10/10 are feasible and complete, and each cost equals rows.csv `reviewer_best`. I also scored evidence/reviewer_final_ils/: all are feasible and all are at or above reviewer_best, so the region-search answer is the minimum on every row. These ILS values match evidence/reviewer_final_ils_checks.txt. |
| Slot-list completion | compiled evidence/expand_raw.cpp, then `expand <inst> <slots> 0 1 <full>` on each evidence/reviewer_final_slots/ file | 10/10 completed answers are token-for-token identical to evidence/reviewer_final/, and their costs are the same. |
| polish_best | (a) min over evidence/polish_all.txt; (b) compiled evidence/polish2.cpp and ran `bash evidence/polish_check.sh` on the 30 kept logs | (a) 502 lines: 471 polished, 30 "no v-line", 1 "start infeasible" (f891f51339 PX-TT). The per-row minimum equals rows.csv `polish_best` on all 10 rows. (b) All 30 kept logs report viol=0 and "does not reach ours". The per-row minimum of my re-run equals `polish_best` on all 10 rows. |
| Authors' checker | `python3 code/verify.py <inst> <object> OURS BEST_KNOWN_COST` for every row, read after my checker was written | 10/10 PASS. Its hard, broken, soft and cost figures are identical to mine on every row. |
| Corrupted objects | 7 corruptions of the 4c1825b8c1 object (work-reproduce/corrupt/), run through both checkers | Both reject all 7 (details below). |

### Row by row

| hash | gbd | meta.db row | hard broken | cost (mine = verify.py) | ours | public_best | best_known | polish_best | reviewer_best (my score) | verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 4c1825b8c1… | ok | ok | 0 | 25417 | 25417 | 25426 | 25442 | 25442 | 25419 | pass |
| 6ad341a037… | ok | ok | 0 | 2014319 | 2014319 | 2015921 | 2015921 | 2015831 | 2014470 | pass |
| 7570163210… | ok | ok | 0 | 458602 | 458602 | 459027 | 459066 | 459052 | 458637 | pass |
| 7e0aa11845… | ok | ok | 0 | 1050282 | 1050282 | 1051060 | 1051060 | 1051023 | 1050340 | pass |
| 8e1a344085… | ok | ok | 0 | 73893 | 73893 | 73903 | 73906 | 73906 | 73897 | pass |
| aa5346e0ca… | ok | ok | 0 | 43906883 | 43906883 | 43941819 | 43961393 | 43951480 | 43912321 | pass |
| e261b085f6… | ok | ok | 0 | 152903 | 152903 | 152915 | 152915 | 152915 | 152907 | pass |
| f6b1ac2b4f… | ok | ok | 0 | 185401 | 185401 | 185424 | 185457 | 185456 | 185406 | pass |
| f891f51339… | ok | ok | 0 | 3628873 | 3628873 | 3633325 | 3635104 | 3633714 | 3628936 | pass |
| f980ce9d08… | ok | ok | 0 | 116333 | 116333 | 116348 | 116348 | 116348 | 116338 | pass |

### Corruption tests (4c1825b8c1, claimed cost 25417)

| corruption | mycheck | verify.py |
|---|---|---|
| c1: last variable dropped | INFEASIBLE (missing=1) | INVALID, FAIL |
| c2: a variable repeated with the opposite sign | FAIL, assigned twice | INVALID, FAIL |
| c3: every variable set true | INFEASIBLE (939083 hard broken) | FAIL (939083 broken) |
| c4: one kept slot set false | feasible but cost 25418 ≠ 25417, so rejected | FAIL (cost 25418) |
| c5: one dropped slot set true | INFEASIBLE (8 hard broken) | FAIL (8 broken) |
| c6: extra variable n+1 | INFEASIBLE (extra=1) | INVALID, FAIL |
| c7: non-integer token | FAIL | INVALID, FAIL |

## Remarks (none changes the verdict)

- The `ours` and `margin` columns of evidence/polish_best_per_row.txt are out of date. They show earlier objects: 7570163210 at 458663, 8e1a344085 at 73901, e261b085f6 at 152910, f6b1ac2b4f at 185422 and f980ce9d08 at 116343. Its `best_polished` column still equals rows.csv `polish_best`, and my re-run of polish_check.sh compares against the current objects.
- In evidence/polish_all.txt, the `ours=` values come from earlier object versions, which CLAIM.md discloses ("measured again against the version 6 objects"). The polished `final=` values do not depend on our object, and their per-row minimum is what rows.csv uses.
- I did not re-check public_best, novelty, or the literature against outside sources. Those belong to the other reviewers. I re-ran no searches (ILS or region search) beyond the completion-only expand step.

## Verdict

All 10 rows reproduce exactly:
- valid, complete assignments of the files with the stated GBD hashes;
- cost equal to `ours`;
- ours < public_best <= best_known_cost, ours < polish_best and ours < reviewer_best, with every reviewer answer scored by my own checker;
- meta.db rows as stated;
- SHA256SUMS intact;
- the authors' verify.py agrees with my checker on every row and on every corruption.

pass: true
