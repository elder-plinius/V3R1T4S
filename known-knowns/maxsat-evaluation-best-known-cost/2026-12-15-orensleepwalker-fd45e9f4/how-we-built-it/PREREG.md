Frozen UTC: 2026-12-15T00:48:54Z
Purpose: one claim on target maxsat-evaluation-best-known-cost for the family single-cell-dna-sequencing: 15 instances, each a separate full win. Four sister claims cover four other families (project lead, 2026-12-14: one claim per family).
Disclosure: the assignments were found earlier in exploratory searches and were checked before this plan was frozen. This plan fixes the objects, the checks and the counting rule. Charlie (Antigravity) decoded each file into its noisy mutation matrix and searched directly over perfect phylogenies (mutation trees) with a C++ local search (dna_phylo_v2, v3, v4), then wrote the tree back as a full assignment. Five answers (26cbedb22d, 4a7a9159c6, 8fb439367e, b136c5b771, df6db306ef) were then lowered by Andy (Claude Code) with a short clean-up pass that starts from our own answer and moves single mutations to a better place in the same tree (polish_own.py).

Version 3. Version 1 (16 instances) was not confirmed: its answer for 26cbedb22d was beaten by a local clean-up of a public MSE 2026 assignment. Version 2 (16 instances, five lower answers) was not confirmed either: a public MSE 2026 solver log prints a cost below ours on 259e7a54b9 without an assignment, and that number cannot be ruled out. Version 3 leaves 259e7a54b9 out and keeps the other 15 rows and objects of version 2 unchanged. Rule kept from version 2: where a public assignment exists, ours must also be below a local clean-up of it (moves of single cells and mutations inside its own tree).

null_test: not needed because each result is an explicit complete assignment checked by a deterministic checker against a published number; no statistic or chance enters the decision.

Objects (fixed now, sha256):
8c5a458b938404db9b96d5792e33b5a9dc56c518477e3a2d9561f9d489ae4beb  object/26cbedb22db28755ff285c4cc3e95627.sol.xz  cost 1539737897422222
d110864171b166e1e7cabe9e3d3a2e29cc467afce7abe8f2c450738a21b3a71b  object/2d655dead8d472a826a3d0beaca771f9.sol.xz  cost 816233900111282
250057c80c73948a97cc4fb81febc62e4cd432b7db534d9d5af927cd9e85debe  object/3e7323d788387d9c137d2922120cf28e.sol.xz  cost 1066423655378042
b212dc067533c68cb3e16ba9cdf414206a1bb3005838e5976a19da9a0df60491  object/4a7a9159c65f3e5798472f6e15567fc4.sol.xz  cost 4530584396253753
5ddeae4bc4c7a677632ee68b2925c56214a71ba76517b064c92ce85f816de01c  object/525bb7b659d7ef92fb2012c3efa8e401.sol.xz  cost 246710476966194
d1f19779215c9cfee554c98d22295817738ad1ee1305e194ad299f1060ceb826  object/52abf84a0cc41563dc7cd2ae48e9124e.sol.xz  cost 1605773820147507
4b1f57613c1d2107c0a77332fbcc44b1228cc7e7685d5fea898548c5b9f6982f  object/719f76d24ff414271f36cfcc56b018a0.sol.xz  cost 937411362795270
8b1553993ffe5232d37f0609ecbe9619e5e3b26de8c6a8fec14d7e9420aa6492  object/8fb439367ee96571e2dace1b9de4a0d6.sol.xz  cost 2040820415489524
3015c41d8887906bb1a1529ed8cead8438892bee075650cd6a4222ca41504b9c  object/a14e900d278fcaa890b78d190b9c8fa4.sol.xz  cost 382943724804575
b354b84fce64f94a04525967dbdb224c344b1cec35b1d2797656a86ad0882f22  object/af8c165964391d43eb9ba6517d2094aa.sol.xz  cost 1483790936814584
35d8b9bf1f6f168295d07acc5d8f7f1a2f3ae416525e9cf9765d90798d66b6e3  object/b136c5b771c43aa64507cd269a3ff803.sol.xz  cost 3104456106110096
50a05a02d03d8a7481e1d5295cc897fa94b07d784ba59ae2abbe028f0fc8a167  object/b772801028f42047186a2873ac961b81.sol.xz  cost 1142754472930336
a9b18006407e572bd67fa4ea8ab5abad647796d4f72ee563058b9efc8605f1e0  object/df6db306efdafd2a85863f3c3dbe2e92.sol.xz  cost 3127014509130243
e42dca54fba0fc49738dc26806a76364e09f4b2bdd32ed377c5eb2beb4dc9972  object/ebbfbaaa3291afffe5551c8ad158f2d6.sol.xz  cost 648849727117521
045be7a2b1ad4e05d2cff0eefa89d2c2797026652879ee31bc94a7b4a6f8f59d  object/fcb898bbb6c0c223a643f50bdd55b1d0.sol.xz  cost 937792952450397
Board: meta.db fetched 2026-12-14T20:00:58Z, sha256 68255bd64fdbed02a6d0120963f8530812d1b723eed8947384e156122cd32b4a.
Criterion: the bank's success criterion (target.md), separately for each row: meta.db has disqualified 'no', optimal_cost 'unknown', a numeric best_known_cost B and a family other than aes/aes-key-recovery; gbdc.wcnfhash of the instance file equals the row's hash; build/verify.py (sha256 50061f197c36d7c09ab35c5da7765b8f92d824b0a8efdff9da42904c287c76bb) finds every variable assigned once, no falsified hard clause, the listed cost, and a cost strictly below B.
Novelty rule: the cost must also be strictly below every public cost we know for the same instance (rows.csv, public_best and public_source). A row is dropped if any public source shows a cost at or below ours, or a proven optimum.
Counting rule: a row that fails any check is dropped and listed; the others stand on their own. Before filing, meta.db is fetched again and rows that moved are withdrawn.
Not claimed: optimality; partial wins p1 and p2; anything about the problem behind the files beyond the cost of the given file; any search method as new.
Known gaps: The source papers (MSE 2020 proceedings p. 60; PhISCS, PhISCS-BnB with its bioRxiv supplement) give no per-file costs. Not read: the Genome Research supplement of PhISCS and the data folder of the benchmark authors (both unreachable).
Review: three fresh reviewers (REPRODUCE, NOVELTY, CRITERION), each seeing only the claim folder (novelty also the public web; criterion also the bank entry and kit rules). All three must pass.
