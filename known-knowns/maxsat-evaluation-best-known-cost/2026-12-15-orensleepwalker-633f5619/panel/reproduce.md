# REPRODUCE review: 9 xai-mindset MaxSAT Evaluation instances below their best known cost
context: fresh subagent started for this claim only

Reviewer role: REPRODUCE. I read only claim/ (CLAIM.md, target.md, REPRODUCE.md, rows.csv, then the code). Nothing under claim/ was modified. Scratch files are in panel/work-reproduce/. One process at a time, all heavy steps under `nice -n 15`; no solver started; no web access used.

## Definition used (quoted from claim/REPRODUCE.md, step 2-3)
"lines starting with 'c' are comments. New format: `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Old format: header `p wcnf <vars> <clauses> <top>`; a clause of weight >= top is hard. Literal l > 0 means variable l is true, l < 0 that it is false. Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal." Object: "`v`, then one signed literal for each variable 1..n."
The success criterion in claim/target.md adds: meta.db row with disqualified 'no', optimal_cost 'unknown', numeric best_known_cost B, family not aes/aes-key-recovery, GBD hash equal to the row hash, and cost strictly below B.

## What I did
1. `sha256sum -c SHA256SUMS`: all 87 entries OK; the set of files listed equals the set of files present in claim/ (apart from SHA256SUMS itself): no missing or unlisted file.
2. Own checker (panel/work-reproduce/mycheck.py), written from the definition above BEFORE opening code/verify.py. It streams the xz file, handles both formats, rejects: an object not starting with `v`, non-integer tokens, literal 0 or out of range, a variable assigned twice, a variable left unassigned, an assignment whose length differs from the largest variable in the clauses or from the header's nvars, a clause line not ended by 0. It counts hard/soft clauses, violated hard clauses and the cost.
   All 9 instance files are in the old format (`p wcnf n m top`, top = number of soft clauses + 1, soft weights 1); hard + soft clause counts equal the header m in every file.
3. Board: data/meta.db (SQL dump) loaded into an in-memory sqlite database (Python sqlite3; the sqlite3 CLI is not installed), query `select family, disqualified, optimal_cost, best_known_cost from features where hash=?` (panel/work-reproduce/board.py). Also checked ours < public_best <= best_known_cost, and the below_public and below_public_pct columns.
4. Identity: `gbdc.wcnfhash(data/inst/<hash>.wcnf.xz)` with the research venv; sha256 of every object and instance compared with rows.csv's object_sha256 and instance_sha256; paths in rows.csv match the hash.
5. Then read code/verify.py (and code/zero.py, provenance/README.md) and ran verify.py on every row, both against best_known_cost and against public_best.
6. Negative controls on 2a041153d2 (made by me) through both checkers.

## Row-by-row results
Variables / hard / soft counts from my checker equal rows.csv in every row. meta.db: family xai-mindset, disqualified 'no', optimal_cost 'unknown' in every row.

| row (hash) | meta.db best_known_cost (= rows.csv) | public_best | ours (rows.csv) | my checker: cost, hard broken, var issues | gbdc hash | sha256 obj/inst | verify.py | verdict |
|---|---:|---:|---:|---|---|---|---|---|
| 2228134d6a | 555 | 513 | 498 | 498, 0, none | match | match/match | PASS (498) | ok |
| 288e384925 | 510 | 510 | 504 | 504, 0, none | match | match/match | PASS (504) | ok |
| 2a041153d2 | 185 | 185 | 179 | 179, 0, none | match | match/match | PASS (179) | ok |
| 7ee244cc73 | 535 | 412 | 402 | 402, 0, none | match | match/match | PASS (402) | ok |
| 8fb8f6b553 | 172 | 167 | 149 | 149, 0, none | match | match/match | PASS (149) | ok |
| a123bf38e6 | 183 | 167 | 149 | 149, 0, none | match | match/match | PASS (149) | ok |
| a5ca62b61a | 137 | 137 | 129 | 129, 0, none | match | match/match | PASS (129) | ok |
| baa25bdccc | 179 | 179 | 171 | 171, 0, none | match | match/match | PASS (171) | ok |
| e48e53446c | 371 | 371 | 366 | 366, 0, none | match | match/match | PASS (366) | ok |

In every row: each variable 1..n is assigned exactly once (n equals the header nvars and the largest variable used), every hard clause is satisfied, the cost equals 'ours' exactly, and ours < public_best <= best_known_cost holds; below_public and below_public_pct are arithmetically correct. verify.py also prints PASS with public_best as the bound. My checker and verify.py agree on hard/soft counts and cost in all 9 rows. A repeated run of my checker gave identical output (deterministic).

Twin rows 8fb8f6b553 / a123bf38e6 (disclosed as the same problem renumbered): the two files have distinct GBD hashes and distinct objects, each checked against its own file. As a sanity check, the a123bf38e6 object applied unmapped to the 8fb8f6b553 file breaks 5,269 hard clauses, so the 8fb8f6b553 object really is a separate (mapped) assignment, not a copy.

## Negative controls (instance 2a041153d2)
| corruption | my checker | verify.py |
|---|---|---|
| last literal dropped | rejected (variable 18664 not in assignment) | INVALID, FAIL |
| variable 5 assigned twice, another missing | rejected (assigned twice) | INVALID, FAIL |
| extra duplicate literal for variable 1 | rejected | INVALID, FAIL |
| all literals of a 381-literal hard clause set false | 112 hard clauses broken, rejected | broken 112, FAIL |
| variable 1 flipped | 3 hard clauses broken, rejected | broken 3, FAIL |
| out-of-range literal 18669 | rejected | INVALID, FAIL |
| correct object, claimed cost 178 | (cost 179) | FAIL |
| correct object, bound 179 (not strictly below) | n/a | FAIL |
| object of another instance (e48e53446c) | rejected (length mismatch, 6,977 hard broken) | n/a |

## Not checked by me
- Novelty of the costs against literature and other public sources (public_best values and the RELAY cost-0 disclosure) is outside the REPRODUCE role; I only checked the arithmetic between the columns. I did not run code/zero.py or code/fetch.py (no network fetch made); identity rests on gbdc.wcnfhash of the saved files, which matches.
- meta.db is the saved copy (data/meta.db, fetched 2026-12-14T20:00:58Z per CLAIM.md), not re-fetched.

## Conclusion
All 9 rows reproduce exactly from the saved files with an independent checker and with the authors' checker; no mismatch, missing object or non-determinism found.

pass: true
