# REPRODUCE review: MaxSAT instance 735478751bac6edd59e61ad4f24391d3 (planning-hplus), cost 1348
context: fresh subagent started for this claim only

Files are named relative to claim/. My own scripts and corrupted copies are in the scratch folder work-reproduce/ next to this report. The claim has one row, and it passes every check.

## Definition used
From REPRODUCE.md: "`h l1 l2 ... 0` is a hard clause, `w l1 l2 ... 0` a soft clause of weight w"; "Cost = total weight of soft clauses without a true literal. The assignment is feasible when every hard clause has a true literal."
I wrote my checker (mycheck.py) from this before opening code/verify.py.

## The row
| check | result |
|---|---|
| object/735478751bac6edd59e61ad4f24391d3.sol.xz: each variable 1..n assigned exactly once | yes, n = 649,656 = highest variable in the file |
| hard clauses | 7,941,312 read, 0 violated |
| soft clauses | 165,790 read, total weight 205,573 |
| cost, my checker | **1348** = `ours` |
| `ours` < `public_best` <= `best_known_cost` | 1348 < 1870 <= 1870; difference 522 = 27.914% |
| data/meta.db row (loaded into sqlite; one row) | family planning-hplus, disqualified no, optimal_cost unknown, best_known_cost 1870, unsat no, file transport-sat14-strips-p09.wcnf |
| gbdc.wcnfhash of data/inst/735478751bac6edd59e61ad4f24391d3.wcnf.xz | equals the hash |
| SHA256SUMS | all 79 entries OK, and no unlisted file; hashes in rows.csv, PREREG.md and PREREG.sha256 match |
| code/verify.py (arguments of REPRODUCE.md) | hard 7941312 broken 0 soft 165790 cost 1348, PASS; same as mine |
| lowest number in data/mse-results for this hash | 1870 (2026 anytime weighted, 1707 s; PASMaxSAT-c has 2007 there) |

Corrupted objects given to my checker, all rejected: one chosen drive turned off (1 hard clause violated); one unused drive turned on (1 violated, cost 1365); last variable missing; a middle variable missing; one variable listed twice; all variables false (25 violated).

## Lower bound (evidence, not part of the claim)
- evidence/check_bound.py rerun: output identical to evidence/check_bound.log.
- My own certificate check (mycert.py, whole numbers): 936 valid cuts, no road overloaded for any truck, sum 1297999688/1000000, so road cost at least 1298 and total at least 1348. It rejects an increased weight and a cut containing the truck's start.
- The argument in the docstring, read step by step, is sound. (1) Everything a truck reaches is connected to its start by roads it paid for. (2) A package changes trucks only at a place both reached, so it stays in one connected part. (3) Road lengths are symmetric, so one truck starting in the part can cover it along a spanning tree at no greater cost; parts are disjoint, so no truck is used twice. (4) A truck serving package i must enter each of its cuts for i, so with the load check, weak duality gives the sum of the minima over trucks. (5) Road costs are whole numbers, so rounding up is valid. (6) Every package has origin different from destination and needs its own pick-up and drop, each costing 1. Ignoring capacity only lowers the bound.
- I downloaded p09.pddl from the address in REPRODUCE.md. evidence/pddl2txt.py (which asserts symmetric lengths) gives evidence/p09.txt up to line-end spaces. The public domain file has drive cost = road length and pick-up cost 1, as assumed.
- **The bound of 1348 holds for the relaxed planning task.** I did not rerun evidence/mkcert.py; the certificate is checked directly, so how it was made does not matter.

## Decoder: how well the task is tied to the clauses
- evidence/decode.py rerun: output identical to evidence/decode.log (131 actions, cost 1348, executable, all goals reached).
- Limits of decode.py: it matches drives by comparing colour multisets, not by comparing the mapped roads; it does not compare the full preconditions and effects of every pick-up and drop; and it does not read the 7,218,114 hard clauses on the ordering variables (numbers above 419,183), which should exclude circular support.
- I closed the first two gaps with my own script (mydecode.py). All 6,003 facts get distinct names. For each truck the drives equal the task's roads with exact lengths (748, 747, 747, 748; the omitted ones return to the start or to a place that must already have been visited). All 162,800 pick-up and drop actions equal the task's ground actions exactly, with cost 1. Two simplifications, both harmless without deletes: drops do not add the capacity back, and drops at a package's origin are omitted. Goals match.
- On the ordering clauses I checked only that each of the 247,390 supplier variables has as many of them as its action has preconditions. I did not prove that these clauses exclude every circular support.
- So the task is tied to the action part of the file exactly. That no assignment of the FILE costs less than 1348 still depends on the ordering part being a correct encoding. CLAIM.md says this itself ("rests on evidence/decode.py and on the encoding being correct, not on a formal proof") and does not claim p1.
- The object: one truck (truck 4), 81 drives of total length 1298, 50 pick-ups and drops, as CLAIM.md says.

## Statements in CLAIM.md
I found nothing wrong in what it says about the bound, the decoder or the plan. Small remark: "matches every drive" is slightly stronger than what decode.py tests, but it is true by my exact comparison.
Not checked in this role: the "o 1760" log line, the other repositories and papers, the earlier answer of 1843, the search history, and whether the live meta.db is unchanged since the saved copy.

## Verdict
The row is confirmed: a complete feasible assignment of cost 1348, strictly below 1870.

pass: true
