Frozen UTC: 2026-12-15T12:03:41Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for the family xai-mindset: 9 instances, each a separate full win. Four sister claims cover four other families (project lead, 2026-12-14: one claim per family).
Disclosure: the assignments were found earlier in exploratory searches and were checked before this plan was frozen. This plan fixes the objects, the checks and the counting rule. Six rows came from OR-Tools CP-SAT on the plain file (Charlie), one (7ee244cc73) from a later CP-SAT run by Andy (Claude Code). The diabetes answer (2228134d6a, 498) came later (2026-12-15) from a per-class rule-set search by Charlie (large-neighbourhood search and CP-SAT), started from our own earlier answer (520). The heart-h answer (8fb8f6b553, 149) is our hungarian answer (a123bf38e6) mapped onto the renumbered file by Andy. Four rows (a123bf38e6, a5ca62b61a, baa25bdccc, e48e53446c) came from a tool by Charlie that splits a file into one rule-set problem per class and solves each with CP-SAT and large-neighbourhood search.

Version 2. Version 1 (runs/2026-12-14-2000-maxsat-xai, 11 rows) was not confirmed: a public list (teemukoukkari/distributed-core-boosting) is below our answers on 2228134d6a (diabetes) and 88a7c40956 (bupa); c621bcb28b (liver-disorder) is bupa with features and examples renumbered; and two other rows, 8fb8f6b553 (heart-h) and a123bf38e6 (hungarian), are also one problem renumbered, which version 1 did not say. Version 2 leaves out bupa and liver-disorder (no lower answer found; closed by the project lead), uses a new, lower answer for diabetes (498, by Charlie, 2026-12-15), and uses for heart-h our own hungarian answer carried over by the renumbering (149). The other six answers are unchanged.

null_test: not needed because each result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Objects (fixed now, sha256):
7bfaa456240d1c61676122446a6403a1e9af577c62d702b2d3de1ef8ae5ffb00  object/2228134d6a12f837aaf01e947cf3a9b7.sol.xz  cost 498
0c5e462564aa0e6f6f4f423e4242cba9cc04ed19269ba95873951ba3046735e8  object/288e384925e7207da8d6581d97af497f.sol.xz  cost 504
2b3948d819c35d76af36878e639178eed80147371cad39d9fd2e7b936838b6e7  object/2a041153d2a8cd5e225db6a0a8abce81.sol.xz  cost 179
9e993e4b4eb868f3a58eafe1e08840551d7ad911f3e0436fd16c9304546ba70c  object/7ee244cc7368c15b18195db3f955a922.sol.xz  cost 402
54c7e8fe20774d558012ea4e09f29aab2386b05cd90c27d4fc54fff2367cd566  object/8fb8f6b553c6e82b72e1ad36a8af192b.sol.xz  cost 149
d7abd635bf14a95d20d3dea54645f57b13f70de49ad41404ac71d4817eb6b0d3  object/a123bf38e6677c36d1b74356c03dcf43.sol.xz  cost 149
787e5dcbd7b5c9630e8835584b25950a23a85603a50c3d843ddb0140d722f74a  object/a5ca62b61a0f1255764b0e99e9b1a503.sol.xz  cost 129
e3a670cb8dcda49a042541f53f5b25d374274b4976960ad8a06cca881b965c12  object/baa25bdccc197bb2a693215446bdcdcf.sol.xz  cost 171
ddffe8110cdcfcae4234babad7337ecfe004ba283b83cb514fa9d771e212167e  object/e48e53446cd9d219df86ca511e812a05.sol.xz  cost 366
Board: meta.db fetched 2026-12-14T20:00:58Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md), separately for each row: meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and a cost strictly below B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance (rows.csv, public_best and public_source). A row is dropped if any public source shows a cost at or below ours, or a proven optimum.
Counting rule: a row that fails any check is dropped and listed; the others stand on their own. Before filing, meta.db is fetched again and rows that moved are withdrawn.
Not claimed: optimality; partial wins p1 and p2; anything about the problem behind the files beyond the cost of the given file; any search method as new.
Known gaps: The papers behind the files give no per-file costs.
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
