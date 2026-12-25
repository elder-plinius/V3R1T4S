# REPRODUCE review: bounded-treewidth-bayesian-networks, 2 rows below best_known_cost
context: fresh subagent started for this claim only

Scope: I read CLAIM.md, target.md and REPRODUCE.md, then wrote my own checker before opening code/verify.py. All file names below are relative to claim/. Scratch files are in panel/work-reproduce/. Every process ran alone under `nice -n 15`. Peak memory was under 330 MB.

## 0. Integrity
- `sha256sum -c SHA256SUMS`: 84 of 84 OK. I ran it again after all other checks, and it was still all OK, so nothing under claim/ changed.
- The files SHA256SUMS lists are exactly the files in claim/ (SHA256SUMS itself aside). None is missing and none is extra.
- PREREG.sha256 matches PREREG.md.
- The object_sha256 and instance_sha256 columns of rows.csv match the actual files for both rows.

## 1. My own checker (panel/work-reproduce/mycheck.py), written from the definition
The definition, quoted from REPRODUCE.md steps 2-3: "lines starting with 'c' are comments. `h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w. Literal l > 0 means variable l is true, l < 0 that it is false. Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal." Object: "`v`, then one signed literal for each variable 1..n."

The checker is strict and streams the xz file. It rejects:
- an object that does not start with `v`;
- a second `v`;
- a malformed literal or weight;
- a variable assigned twice;
- an assigned set that is not exactly 1..n;
- a clause that uses a variable without a value;
- a clause line without its closing 0;
- n different from the header's nvars;
- any violated hard clause.

Results:

| row (hash) | vars assigned / header nvars / max var used | hard clauses | hard violated | soft clauses | soft falsified | cost (mine) | ours (rows.csv) | match |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 6e33df7fcb2ffecd52a125a8d3a4fa2e | 53868 / 53868 / 53868 | 456905 | 0 | 2260 | 56 | 49978139691 | 49978139691 | yes |
| 0c0a29fa0592bda0bdc60af531d271ae | 88116 / 88116 / 88116 | 630397 | 0 | 3768 | 56 | 49898579768 | 49898579768 | yes |

- The counts of variables, hard clauses and soft clauses equal the variables, hard_clauses and soft_clauses columns of rows.csv. Hard plus soft equals the header's ncls in both files.
- A second run gave byte-identical output, so the checker is deterministic.
- 56 falsified soft clauses means 56 chosen parent sets, one for each of the 56 network nodes.

## 2. Inequalities: ours < public_best <= best_known_cost
- 6e33df7fcb: 49978139691 < 50247945691 <= 50247945691. True. The gap of 269806000 (0.5369%) matches rows.csv.
- 0c0a29fa05: 49898579768 < 49975317164 <= 49975317164. True. The gap of 76737396 (0.1536%) matches rows.csv.
- Extra check: across all bundled data/mse-results/*.csv rows for each hash, the lowest numeric cost is 50247945691 (6e33df7fcb) and 49975317164 (0c0a29fa05). These equal public_best, and the file names match file_name.

## 3. Board (data/meta.db, fetched 2026-12-21T14:28:50Z per data/fetched_utc.txt)
The sqlite3 command-line tool is not installed, so I loaded the SQL dump with Python's sqlite3 (panel/work-reproduce/board.py).

| hash | rows | family | disqualified | optimal_cost | best_known_cost | ok |
|---|---:|---|---|---|---:|---|
| 6e33df7fcb2ffecd52a125a8d3a4fa2e | 1 | bounded-treewidth-bayesian-networks | no | unknown | 50247945691 | yes |
| 0c0a29fa0592bda0bdc60af531d271ae | 1 | bounded-treewidth-bayesian-networks | no | unknown | 49975317164 | yes |

- For both rows the family equals rows.csv and is not aes/aes-key-recovery.
- best_known_cost is numeric and equals rows.csv.
- unsat is 'no' for both.

## 4. Identity
`gbdc.wcnfhash` (from .venv-research) returns the file's own hash for both files:
- data/inst/6e33df7fcb2ffecd52a125a8d3a4fa2e.wcnf.xz gives 6e33df7fcb2ffecd52a125a8d3a4fa2e;
- data/inst/0c0a29fa0592bda0bdc60af531d271ae.wcnf.xz gives 0c0a29fa0592bda0bdc60af531d271ae.

## 5. The authors' checker, code/verify.py (read only after step 1)
For each row I ran it twice: once with the bound set to best_known_cost and once with the bound set to public_best.
- 6e33df7fcb: `hard 456905 broken 0 soft 2260 cost 49978139691`, PASS in both runs.
- 0c0a29fa05: `hard 630397 broken 0 soft 3768 cost 49898579768`, PASS in both runs.

Its counts and costs agree exactly with my checker. Its logic matches the definition. It also checks that every variable is assigned exactly once and that the largest variable in the file equals n. One note: its docstring mentions decode.py for `.bits.xz` objects, and decode.py is not in claim/. That path is not used, because both objects are `.sol.xz`.

## 6. Corrupted objects
I made seven corrupted copies of object/6e33df7fcb...sol.xz (panel/work-reproduce/mkcorrupt.py, corrupt/). Both checkers rejected every one:

| corruption | my checker | verify.py |
|---|---|---|
| c1: first true variable flipped | REJECT, 1 hard clause violated | FAIL, broken 1 |
| c2: a middle true variable flipped | REJECT, 1 hard clause violated | FAIL, broken 1 |
| c3: variable 6 given twice | REJECT, assigned twice | INVALID, repeated |
| c4: last variable removed | REJECT, unassigned variable 53868 | INVALID, not in the object |
| c5: one token replaced by 'x' | REJECT, bad literal | INVALID |
| c6: leading 'v' removed | REJECT | INVALID |
| c7: every literal flipped | REJECT, 67744 hard clauses violated | FAIL, broken 67744 |

## 7. Evidence scripts (run as REPRODUCE.md steps 8-9 describe, one at a time)
**check_bound.py.** Output is identical to the saved logs:
- 6e33df7fcb: NO ASSIGNMENT COSTS LESS THAN 49383588273 (9 s);
- 0c0a29fa05: NO ASSIGNMENT COSTS LESS THAN 49075181227 (38 s).

I re-derived the argument behind the bound:
1. Each node has an at-least-one hard clause over its parent-set variables, which is how the groups are formed. At most one set per node is forced, and the script checks this by propagation.
2. Each chosen set forces its parents to earlier positions, so the chosen sets form an acyclic graph.
3. Because the graph is acyclic, every cluster C has at least one node whose chosen set has no parent in C.
4. Write the cost as the sum of the chosen r(x) plus, for each cluster C, q_C times the number of nodes in C that it serves. With q_C >= 0 and at least one such node per cluster, cost >= sum q + sum over nodes of min r.

The arithmetic is checked by the script's assertion `B == c['bound']`. The argument is sound, provided the parent relation that bnlib.load derives by unit propagation is correct. I did not re-implement that derivation independently.

This bound only supports the disclosure that the lower 2016 printouts (46-43 x 10^9) cannot be real costs. Both claimed costs lie above their bounds, which is consistent.

**width_test.py (40 s each):**
- 6e33df7fcb: our network keeps limit 2: True (limit 1: False). Wider random networks: 0 accepted, 631 rejected. Within the limit: 1670 accepted, 155 rejected.
- 0c0a29fa05: our network keeps limit 3: True (limit 2: False). Wider: 0 accepted, 137 rejected. Within: 914 accepted, 254 rejected.

These agree in kind with the saved logs. The counts differ because the number of networks tested depends on machine speed, as REPRODUCE.md says. This is context only, not part of the success criterion.

## Verdict per row
- 6e33df7fcb2ffecd52a125a8d3a4fa2e (TWBound_2): PASS. The assignment is complete with each variable exactly once. All 456905 hard clauses are satisfied. The cost is 49978139691, equal to ours, and below public_best = best_known_cost 50247945691. The meta.db row is eligible and the hash is confirmed.
- 0c0a29fa0592bda0bdc60af531d271ae (TWBound_3): PASS. The assignment is complete with each variable exactly once. All 630397 hard clauses are satisfied. The cost is 49898579768, equal to ours, and below public_best = best_known_cost 49975317164. The meta.db row is eligible and the hash is confirmed.

I found no mismatch, no missing object and no non-determinism. This review covers reproduction only. It does not cover the novelty search for published lower costs, which belongs to another reviewer.

pass: true
