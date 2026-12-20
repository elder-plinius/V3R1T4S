# REPRODUCE review: 3 large-graph-community-detection instances below best known cost

context: fresh subagent started for this claim only

Role: REPRODUCE. I read CLAIM.md, target.md and REPRODUCE.md. I wrote my own checker before opening code/verify.py. Everything under claim/ was read-only. Scratch files and logs are in panel/work-reproduce/. Each heavy job ran on its own under `nice -n 15` and used less than 30 MB of memory.

## Definition used (quoted)

REPRODUCE.md step 2: "lines starting with 'c' are comments. New format: `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Old format: header `p wcnf <vars> <clauses> <top>`; a clause of weight >= top is hard. Literal l > 0 means variable l is true, l < 0 that it is false. Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal."
Step 3: "Object (<hash>.sol.xz): `v`, then one signed literal for each variable 1..n."
target.md success_criterion: "a complete assignment to the standardised WCNF ... that satisfies every hard clause and whose total weight of falsified soft clauses is strictly less than B".

## My checker (panel/work-reproduce/mycheck.cpp, C++, streaming through `xz -dc`)

- It reads both formats. Clauses must end in 0, with no tokens after the 0. Weights must be positive, and the sum uses 128-bit integers.
- Object: only `v` lines are allowed, and any other line causes a rejection. It counts duplicate variables, unassigned variables in 1..n, variables above n, and literals in the instance whose variable has no value. Here n = max(the largest variable in the instance, the variable count in the p line).
- It accepts (FEASIBLE) only when every variable 1..n is assigned exactly once, nothing beyond n is assigned, no hard clause is falsified, every clause is well formed and xz exits cleanly. It prints the cost.

## Results row by row

| row (hash) | format | n (instance = object) | hard / soft (matches rows.csv) | hard violated | my cost | ours | public_best | best_known (meta.db) | ours < public_best <= best_known |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 38a78b87e53c46614f478b00dd29f205 | new | 261730 = 261730 | 3056286 / 261730 yes | 0 | 79608 | 79608 | 80130 | 81439 | yes |
| 55c6173815781ffbb5a668ae3d5d5ae2 | new | 265088 = 265088 | 1694408 / 265088 yes | 0 | 48172 | 48172 | 48829 | 49131 | yes |
| c11072a5d2c67cb65c5c3abade10277f | new | 269181 = 269181 | 2222629 / 269181 yes | 0 | 52331 | 52331 | 52467 | 53010 | yes |

For every row: no duplicates, no unassigned variables, no extra variables, no `0` tokens in the object, one `v` line, and no lines of any other kind. The variable and clause counts also match the std_wcnf header in each instance file (nvars, nhards, nsofts). My checker's costs are exactly equal to `ours` for all three rows. I recomputed below_public and below_public_pct from the rows (522 / 0.6514, 657 / 1.3455, 136 / 0.2592), and they match.

### Board (meta.db)
I loaded data/meta.db, an SQL dump, into sqlite and ran `select family, disqualified, optimal_cost, best_known_cost from features where hash=?`:
- 38a78b87...: large-graph-community-detection, no, unknown, 81439
- 55c61738...: large-graph-community-detection, no, unknown, 49131
- c11072a5...: large-graph-community-detection, no, unknown, 53010

All three are eligible: disqualified is 'no', optimal_cost is 'unknown', best_known_cost is numeric, and the family is not aes. The same dump gives 793 eligible rows overall, which matches target.md.

### Identity
`gbdc.wcnfhash(data/inst/<hash>.wcnf.xz)`, run with the research venv, returned exactly the row's hash for all 3 instances.

### Integrity
- `sha256sum -c SHA256SUMS`: 75/75 OK. SHA256SUMS lists every file in claim/ except itself.
- The object_sha256 and instance_sha256 values in rows.csv match the files.
- PREREG.sha256 matches PREREG.md. PREREG.md fixes the same three object sha256 values and costs, the same meta.db sha256, and checker sha256 50061f19..., which equals the sha256 of code/verify.py. This agrees with the disclosure that the file is code/verify.py here rather than build/verify.py.

### Authors' checker (code/verify.py, read only after the steps above)
`python3 code/verify.py data/inst/<h>.wcnf.xz object/<h>.sol.xz OURS PUBLIC_BEST` printed:
- 38a78b87...: hard 3056286, broken 0, soft 261730, cost 79608, PASS
- 55c61738...: hard 1694408, broken 0, soft 265088, cost 48172, PASS
- c11072a5...: hard 2222629, broken 0, soft 269181, cost 52331, PASS

These agree exactly with my checker. Because public_best <= best_known_cost, passing the stricter bound also implies PASS against best_known_cost.

### Corrupted objects (built from object/55c6...sol.xz)
| corruption | my checker | verify.py |
|---|---|---|
| last variable dropped | REJECT (1 unassigned, 2 hard violated) | FAIL (INVALID) |
| var 1 repeated with the opposite sign | REJECT (dup=1, 4 hard violated) | FAIL (INVALID) |
| all literals flipped | REJECT (830382 hard violated, cost 216916) | FAIL |
| extra variable n+1 | REJECT (extra var) | FAIL (INVALID) |
| one flip (var 4), cost drops to 48171 | REJECT (13 hard violated) | FAIL |
| junk "s ..." line appended | REJECT (non-v line) | FAIL (INVALID) |
| 55c6 object checked against the c110 instance | REJECT (51074 literal occurrences unassigned, 161919 hard violated) | not run |

Both checkers reject every corruption.

### Extra checks
- Cost 0 disclosure (RELAY): in each instance every variable has exactly one unit soft clause of weight 1. So the only assignment with cost 0 is "every soft literal true". I built that assignment and ran my checker on it. It breaks 261730, 265088 and 269181 hard clauses for the three rows, so cost 0 is impossible. This confirms the disclosure independently. I did not run code/zero.py.
- The lowest cost in any `*_cost` column of data/mse-results/*.csv for these hashes is 109363, 52408 and 58599. Each is above `ours`.
- Out of scope for this role: whether the cited public_best values (RELAY, AAAI25-MaxSAT, DeepDist) are really the lowest published costs. I did not fetch any web source.

## Verdict
Every row passes every check that falls to REPRODUCE: SHA256SUMS, the meta.db row, gbdc identity, complete and unique assignment, zero falsified hard clauses, cost equal to `ours`, and ours < public_best <= best_known_cost. My independent checker and code/verify.py agree exactly. Both are deterministic stream checks, and the run was exhaustive over every clause, not a sample.

pass: true
