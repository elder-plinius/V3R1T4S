Frozen before L completion evaluation; clock read in the accompanying tool call.

SKETCH: an exact unlabeled-L completion model

For a fixed H skeleton, an L host is represented by disjoint block-index sets A and B. A is allowed only in blocks whose third A host is not in H. The signature has |A|+|B|=5. Its H neighborhood is the disjoint union of B_H(e) for e in A and pair(e) union third_A_H(e) for e in B. Require this union to cover each H host exactly once.

Every L host of a design has such a signature: its host degree is fifteen, every appearance has degree three, and every H-L edge occurs once. No valid signature has A empty, because five B appearances alone give at least ten H incidences and cannot partition the eight H hosts.

Two signatures (A_i,B_i),(A_j,B_j) may coexist exactly when |A_i intersect B_j|+|A_j intersect B_i|=1. This expression is exactly the number of L-L edges between those two hosts in the block system. In particular a signature cannot coexist with an identical signature, because A and B are disjoint.

Choose eight distinct, pairwise compatible signatures. Require each third-A-in-L block to belong to exactly one selected A, and each block e to belong to exactly 3-|B_H(e)| selected B sets. These conditions are necessary and sufficient for a completion of the skeleton: assign distinct L host labels to the eight signatures, reconstruct the twelve injective blocks, and check each H-H, H-L and L-L edge exactly once. Every block has one third A and three B hosts by the exact capacities.

Enumeration plan

Generate every signature by choosing its five used blocks and the A/B role for each, rejecting only the literal constraints above. An equivalent optimized generator chooses B first: its H neighborhoods must be disjoint, then choose 5-|B| A blocks whose B_H neighborhoods fill the residual H vertices. B size is at most four. Record every pattern's A_mask, B_mask and literal H-neighborhood audit.

Branch deterministically on an uncovered A block. Each full solution contains exactly one new signature covering that block; branch on every currently compatible signature which covers it, with unused A slots and residual B capacities. Give the new L host its label in selection order. This order removes label permutations but does not restrict the set of possible unlabeled completions. A signature may cover several A blocks. Every selected signature has nonempty A, so all A slots covered before eight selections is a contradiction; at eight selections all A and B capacities must be exact. Pairwise compatibility rejects all duplicated or missing L-L edges. No empirical score or random controls apply.

Semantic tree

Emit the same open/branch/dead/close event style as the H tree, using signature ids instead of local row ids. An open node records selected signature ids, A-used mask and B-use counts. A branch records its chosen A block and all eligible signature ids. Leaves give explicit reasons: an empty candidate list; fewer unfilled A slots than remaining L hosts; no A slot with fewer than eight selected hosts; eight hosts but capacity mismatch; or a full design witness. A full audit regenerates the signatures from literal H blocks and recomputes every branch and contradiction.

Full checkpoints must include active skeleton index and record hash, complete signature-generation iterator or completed signature list/hash, every DFS frame and cursor, all selected signatures/capacities, output offsets/hashes, and the immutable H input hashes. No complete-search assertion is made while any H or L frontier is pending. The eventual CNF uses one variable per signature, exact A/B capacities, exactly eight signatures and pairwise incompatibility; an audited symmetry/coverage argument connects it to the original host-labeled problem. Semantic dead branches can be turned into LRAT blocking clauses only after that encoding audit.

This representation is proposed, single-context and unpanelled. It is not a DRAT/LRAT certificate or a bank win.
