# Panel review (REPRODUCE): atcoss claim, version 2: 2 MaxSAT instances below best known cost
context: fresh subagent started for this claim only

Scope: I read only claim/ (CLAIM.md, target.md, REPRODUCE.md, rows.csv, data/, object/, code/, evidence/, provenance/). Scratch files are in panel/work-reproduce/. Nothing under claim/ was modified. Each process ran alone under `nice -n 15`; peak memory was about 340 MB.

## 1. My own checker, written before I opened code/verify.py
I worked from the definition in REPRODUCE.md, steps 2 and 3:
> "lines starting with 'c' are comments. New format: `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Old format: header `p wcnf <vars> <clauses> <top>`; a clause of weight >= top is hard. Literal l > 0 means variable l is true, l < 0 that it is false. Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal."
> "Object (<hash>.sol.xz): `v`, then one signed literal for each variable 1..n."

work-reproduce/chk.cpp (C++) streams the instance from `xz -dc`. It rejects the object if any of these holds: a variable is assigned twice; a variable that appears in the instance is unassigned; a variable is assigned beyond the instance's largest variable; a token is not an integer; a clause has no closing 0; a soft weight is not positive; any hard clause has no true literal. It also checks that the number of variables equals the `variables` column of rows.csv, and it prints the cost.

| row (hash) | assigned / expected vars | duplicates | missing | hard clauses (rows.csv) | hard broken | soft clauses (rows.csv) | my cost | ours |
|---|---|---|---|---|---|---|---|---|
| b95022969e00a1317f9cd318f05edaf7 (atcoss_mesat_15) | 465243 / 465243 | 0 | 0 | 1600126 (1600126) | 0 | 301 (301) | **20** | 20 |
| 0c4122e04221baafe839e46864b7cf9f (atcoss_sugar_15) | 55429 / 55429 | 0 | 0 | 743965 (743965) | 0 | 300 (300) | **20** | 20 |

Every soft clause in both files is a unit clause of weight 1 (total soft weight 301 and 300), as CLAIM.md says.

### My checker rejects corrupted objects I made myself
All of these used the sugar_15 instance.

| corruption | my checker | code/verify.py |
|---|---|---|
| flip var 1, the only true literal of some hard clause | REJECT (8 hard broken, cost 19) | FAIL (broken 8) |
| drop the last literal | REJECT (1 missing) | FAIL (INVALID, var 55429 not in object) |
| repeat a literal | REJECT (duplicate) | FAIL (INVALID, repeated) |
| repeat a literal with the opposite sign | REJECT (duplicate, 8 hard broken) | not run |
| flip the variable of a satisfied soft unit | REJECT (7 hard broken, cost 21) | FAIL |
| add an extra variable 55430 | REJECT (extra) | FAIL (INVALID, 55430 vs 55429) |
| non-integer token in the v line | REJECT (junk token) | not run |
| instance plus one hard clause the object falsifies | REJECT | not run |
| instance plus soft clause `3 <falsified lit> 0` | cost 23 (≠ 20, so the row check fails) | not run |

## 2. Per-row conditions (rows.csv)
| row | ours | public_best | best_known_cost | ours < public_best ≤ best_known_cost | below_public / pct |
|---|---|---|---|---|---|
| mesat_15 | 20 | 40 | 40 | 20 < 40 ≤ 40: yes | 20 / 50.0000% (recomputed) |
| sugar_15 | 20 | 28 | 28 | 20 < 28 ≤ 28: yes | 8 / 28.5714% (recomputed) |

## 3. meta.db row
I loaded data/meta.db (SQL dump) into sqlite with Python's sqlite3 module, because the sqlite3 command-line tool is not installed. Each hash has exactly one row in `features`:
- b95022969e…: family atcoss, disqualified no, optimal_cost unknown, best_known_cost 40 (unsat no). Matches.
- 0c4122e042…: family atcoss, disqualified no, optimal_cost unknown, best_known_cost 28 (unsat no). Matches.

The family is not aes or aes-key-recovery. In `used_in`, both hashes are listed for 2014-, 2015- and 2016-pms-industrial and for later tracks. data/fetched_utc.txt says 2026-12-21T11:22:22Z, which matches CLAIM.md. I did not re-fetch meta.db from the web.

I also grepped every data/mse-results/*.csv for both hashes. The lowest cost printed is 40 for mesat_15 (2020 and 2021 incomplete tracks) and 28 for sugar_15 (2023 anytime, 300 s). No value is at or below 20. This matches public_best.

## 4. Identity and checksums
- `gbdc.wcnfhash(data/inst/<hash>.wcnf.xz)` returns b95022969e00a1317f9cd318f05edaf7 and 0c4122e04221baafe839e46864b7cf9f, equal to the file names and the rows. I did not use code/fetch.py, so I did not re-download fresh copies.
- `sha256sum -c SHA256SUMS`: 86 entries, all OK, none failed.
- The sha256 of the objects and instances equals rows.csv `object_sha256` and `instance_sha256` for both rows.
- PREREG.md matches PREREG.sha256.

## 5. The authors' checker, code/verify.py (read after section 1)
| row | output | agrees with mine |
|---|---|---|
| mesat_15 `... 20 40` | hard 1600126 broken 0 soft 301 cost 20, PASS (exit 0) | yes |
| sugar_15 `... 20 28` | hard 743965 broken 0 soft 300 cost 20, PASS (exit 0) | yes |

Negative control: the same objects with an expected cost of 19 give FAIL on both rows. Its results on the corrupted objects are in the table in section 1. It is deterministic: plain streaming arithmetic.

## 6. Bound evidence, evidence/bound.py (rerun; the only solver I started)
| file | K | result (my run) | saved log |
|---|---|---|---|
| sugar_15 | 9 | UNSAT (112 s) | UNSAT (48 s) |
| mesat_15 | 9 | UNSAT (77 s) | UNSAT (47 s) |
| sugar_15 | 20, object assumed | SAT, cost of model 20 | same |
| sugar_15 | 19, object assumed | UNSAT | same |
| mesat_15 | 20, object assumed | SAT, cost of model 20 | same |
| mesat_15 | 19, object assumed | UNSAT | same |

I read the encoding. It asserts that every soft clause is a weight-1 unit. It adds `CardEnc.atmost` over the negated soft literals with bound K (sequential counter), so at most K soft clauses are falsified. It uses only the original hard clauses, and the file is identified by gbdc hash. This is a correct encoding of "cost ≤ K". These verdicts rest on CaDiCaL with no proof certificate, as CLAIM.md says. I did not rerun the second encoding (CaDiCaL 3.0.0, bounds 5 to 9) or the 45-minute runs at K=10; those exist only as statements in CLAIM.md.

## 7. Older-evaluation disclosure (evidence/timeouts.py)
- `python3 evidence/timeouts.py` printed output byte-identical to evidence/timeouts.txt.
- Values printed for the two files (2014: Eva500a 7 and 5; 2016: maxino16-c10 and maxino16-dis 10 and 10; the rest 75 or more) match the table in CLAIM.md.
- The counts check out: Eva500a 50 below, maxino16-c10 28, maxino16-dis 50, so 128 below. There are 42 solver entries; leaving out those 3 gives 39. CCLS2akms is below the optimum 4 times out of 494 + 527 = 1021 entries.
- I wrote my own parser of the 2016 table (work-reproduce/mytab.py), using only the optima proved inside that table. Result: maxino16-c10 26 below and 2 equal; maxino16-dis 50 below and 2 equal; neither is ever above the optimum. CCLS2akms is 3 below. My numbers differ slightly from timeouts.txt (26 vs 28 for c10) because timeouts.py pools proved optima from the 2014 and 2016 tables (556 files). The direction agrees: maxino's timeout "O" values are never above a proved optimum, so in those cases they cannot be costs of real answers.
- A caveat the reader must weigh: the 2016 table's own legend labels column O as "Best solution found". The claim's reasons for not counting maxino16's 10 as a published cost are strong evidence, but not proof, and cost 10 is not excluded. CLAIM.md says this openly ("A reader who counts maxino16's 10 as a published cost should reject both rows"). This affects novelty only, and identically for both rows. It does not affect anything I reproduced.

## Verdict
Both rows reproduce exactly:
- the objects are complete assignments, each variable assigned once;
- every hard clause is satisfied;
- the cost is 20, equal to 'ours', and below public_best = best_known_cost (40 and 28);
- the meta.db rows match;
- the gbdc hashes and SHA256SUMS match;
- verify.py agrees with my independent checker;
- the bound.py controls and the K=9 runs reproduce.

I found no mismatch, missing object or non-determinism. The open question about maxino16's printed 10 is disclosed and is a novelty judgement for the other reviewers. It is not a reproduction failure.

pass: true
