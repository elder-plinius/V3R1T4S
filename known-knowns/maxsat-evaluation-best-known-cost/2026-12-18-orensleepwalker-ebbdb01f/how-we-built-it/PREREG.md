Frozen UTC: 2026-12-15T12:06:13Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for the family large-graph-community-detection: 3 instances, each a separate full win. Four sister claims cover four other families (project lead, 2026-12-14: one claim per family).
Disclosure: the assignments were found earlier in exploratory searches and were checked before this plan was frozen. This plan fixes the objects, the checks and the counting rule. c11072a5d2 (DBLP): Charlie first reached 52750 with NuWLS; on 2026-12-15 he started from that answer, merged vertices with identical closed neighbourhoods, solved the small components exactly with CP-SAT, and lowered the large component with his own C++ local search and an exact local-ball search (CP-SAT), reaching 52331. 38a78b87e5 (YOUTUBE) from SPB-MaxSAT and 55c6173815 (AMAZON) from OR-Tools CP-SAT (both Andy, Claude Code).

Version 2. Version 1 (runs/2026-12-14-2000-maxsat-community, 3 rows) was not confirmed: public solver logs (jmhmaxsat/DeepDist, 52467; FurongYe/AAAI25-MaxSAT, 52708) are below our answer on c11072a5d2 (DBLP, 52750). Version 2 uses a new, lower answer for DBLP (52331, by Charlie, 2026-12-15) and compares every row with those collections; the other two answers are unchanged.

null_test: not needed because each result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Objects (fixed now, sha256):
e401e4188a7a5ffa52c42b9f0d14982007872448f3cc00593fe997d140c303b0  object/38a78b87e53c46614f478b00dd29f205.sol.xz  cost 79608
979e8dfac51f8cbf4da084d2e6bd91ff850434d8d637073deb0679758ae9dd2b  object/55c6173815781ffbb5a668ae3d5d5ae2.sol.xz  cost 48172
d722f7e091ade44c8ee6e33aed77f457303c500163ad8cc66184ba5070fb918a  object/c11072a5d2c67cb65c5c3abade10277f.sol.xz  cost 52331
Board: meta.db fetched 2026-12-14T20:00:58Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md), separately for each row: meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and a cost strictly below B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance (rows.csv, public_best and public_source). A row is dropped if any public source shows a cost at or below ours, or a proven optimum.
Counting rule: a row that fails any check is dropped and listed; the others stand on their own. Before filing, meta.db is fetched again and rows that moved are withdrawn.
Not claimed: optimality; partial wins p1 and p2; anything about the problem behind the files beyond the cost of the given file; any search method as new.
Known gaps: Not read (no open copy found): the IEEE BigData 2018 paper by the instance authors.
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
