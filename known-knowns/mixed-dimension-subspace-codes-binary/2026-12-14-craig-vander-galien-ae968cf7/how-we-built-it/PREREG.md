2026-12-14T01:54:39Z
Verification of an existing construction for A_2(8,3). The witness and proposed bound predate this replication. This registration governs only the fresh check.
Either (a) an explicit set of M subspaces of F_2^n (n in {6,7,8}; each subspace as a binary generator matrix of full row rank, dimensions 0..n allowed) with pairwise subspace distance >= d and M STRICTLY GREATER (direction: max) than the lower bound for (n,d) in Table 8.1 of arXiv 2112.11766 and any newer published value; or (b) a verifiable proof that A_2(n,d) <= U with U strictly below the Table 8.1 upper bound: an exact rational LP/SDP dual certificate or a VIPR-format ILP certificate checked by an independent checker.

p1 Raise the smallest open lower bound: a mixed dimension code in F_2^6 with 109 or more subspaces and minimum subspace distance >= 3.
p2 Raise A_2(8,5) above 263 or A_2(7,3) above 614 with an explicit code.

Reduce each generator matrix to RREF over F_2, assert distinctness, and for every pair compute d_S = rank(U) + rank(W) - 2(rank(U)+rank(W)-rank([U;W])) >= d. For upper bounds, re-check the dual certificate in exact rational arithmetic or run an independent VIPR checker. Re-read the survey and search for newer values before claiming.
Require exactly 6412 distinct full-rank matrices for A_2(8,3), above 5687, 5689, 5897 and all other known lower bounds and at most 9191. Compute every pair distance by span intersection and require at least three. Compare greedy orders, containment and duality.
Require a strict improvement and no prior equal or stronger record. Reject failed ranks, collisions, computational gaps and unstated assumptions.
null_test: not needed because this is an exact deterministic check of a fixed mathematical object against a published bound. No search success or statistical inference is claimed.
