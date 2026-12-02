Candidate scope: n6/G189 at order sixteen only. Status remains unconfirmed pending the required checked certificate and three actual fresh skeptical contexts. This is a coverage argument for an audited finite-state encoding, not a direct graph-row-variable SAT encoding.

Graph and host types

The literal graph has high pair vertices p,q, third A vertex r and B triple S, and edges pq together with {p,q,r} cross S. The two pair roles have degree four; all four remaining roles have degree three. In a decomposition of the complete host graph, the degree at a host gives 4h+3l=15. Its only nonnegative solutions are (h,l)=(3,1) and (0,5). Twelve copies contain twenty-four high-role incidences, so exactly eight hosts are of the first type, called H. The remaining eight are L.

Each high pair is an edge on H. Pair edges cannot repeat in an exact decomposition. Each H host is in three pairs, so the pairs form a simple cubic graph F on H. Every H host has exactly one remaining low-role occurrence, either third A or B. Every L host has exactly five low-role occurrences.

Cubic graph coverage

Relabel H so vertex zero has neighbors one, two and three. Recursive degree filling on increasing unfinished vertices generates every such simple cubic graph exactly once: all edges from the current vertex to prior vertices are already fixed, and the algorithm tries every subset of later unfinished vertices of the required degree. The only early rejection is negative degree, odd remaining sum, or a remaining degree greater than the number of other unfinished vertices; all are necessary impossibility conditions.

Every graph is canonicalized over all choices of a root, every ordering of its three neighbors, and every ordering of its four nonneighbors. These are exactly the relabelings placing some root neighborhood in the normalized form. Thus isomorphic normalized graphs have identical canonical representatives, and every original cubic graph is covered. The independent audit regenerates this census and checks isomorphism literally, without relying on a published graph census.

H projections

For each pair e={p,q}, choose R empty or a single third-A host from H excluding p,q, and B_H a subset of at most three H hosts excluding p,q and R. Its residual H edges are ({p,q} union R) cross B_H. The local row generator tries every such choice, retaining precisely rows with those edges outside F. Columns require one row per F edge, one low occurrence per H host and exactly one occurrence of every H edge outside F. Consequently every design induces a generated exact-cover solution. Conversely an H solution is only a necessary projection, never itself a design.

If t is the number of nonempty R and y_e=|B_H(e)|, H low-role counting gives sum y_e=8-t. Residual H edges give sum(2+|R_e|)y_e=16, hence sum |R_e|y_e=2t. Since this sum is at most 8-t, t<=2. The enumerator does not prune using this bound: it audits the identity for every complete H solution. In particular third A is not restricted to L.

L signature equivalence

For a fixed H skeleton, let A and B be the sets of blocks in which a particular L host occurs in the third A role and in a B role. They are disjoint and |A|+|B|=5. A is allowed only where R is empty. The H neighbors of this host contributed in an A occurrence are exactly B_H(e). In a B occurrence they are exactly pair(e) union R(e). These neighborhood sets must be disjoint and partition H.

Conversely every disjoint five-role assignment with that exact H partition is a possible single-host signature. The generator enumerates all five-block subsets and every A/B assignment, reconstructing those literal neighborhoods. A signature with A empty is impossible: five B occurrences each contribute at least two H incidences, giving at least ten incidences, whereas exact H coverage permits only eight. The parent's independent generator nevertheless includes zero-A choices before rejecting them by the literal partition condition.

For two signatures i,j, the number of edges between the corresponding L hosts is |A_i intersect B_j|+|A_j intersect B_i|. Require this to equal one. An identical pair of signatures has value zero, so no duplicate signature can occur in a completion. Select eight pairwise compatible signatures, use each A block exactly once, and use each B block exactly 3-|B_H(e)| times. The resulting blocks have exactly one third A and three B hosts, are injective, and cover all H-H, H-L and L-L edges exactly once. Thus these conditions are necessary and sufficient for an L completion.

L branching and dead-state lemmas

Each selected signature consumes at least one A slot. Choose any uncovered A block and branch on every signature which covers it, has no already-used A slot, fits the remaining B capacities and is compatible with all selected signatures. Every completion has exactly one as-yet-unselected signature covering that A block, so all completions are covered. Give L labels in selection order. This removes labeling duplicates without losing any unlabeled completion.

An empty branch domain is impossible to complete because the chosen A block must have a signature. If fewer A slots remain than the number of L hosts still required, completion is impossible because each remaining host has nonempty A and A slots cannot be shared. At eight selected hosts, every A and B capacity must be exact; a mismatch is a contradiction. These are all semantic dead-state reasons used by the L search. Candidate filtering rejects precisely an A-capacity collision, B-capacity excess or pair cross-count different from one. The full independent audit regenerates signatures, every branch domain and each dead-state reason.

Finite-state CNF and LRAT

For each audited H or L state, introduce a variable meaning a completion exists through that state. A branch state has the implication from that variable to the disjunction of every child variable. A semantically impossible leaf has its variable false. Each full H projection leaf implies its corresponding L root variable. At least one of the six H roots is asserted. If a design existed, the coverage arguments above would give a true root and a true child at every branch, eventually requiring a true impossible leaf. Thus every design induces a satisfying assignment of this finite-state CNF, while complete refutation of the CNF rules out a design.

The compiler writes one implication clause per state and one root-disjunction clause. It processes L states before H states and each tree in postorder. Once all child variables have checked negative units, the state's implication yields its negative unit by reverse unit propagation. The final root clause and all negative root units yield the empty clause. These positive-hint LRAT steps establish the CNF refutation only; they do not replace the independent semantic audit of every initial clause. A fresh criterion skeptic must judge this exact audited finite-state encoding against the binding DRAT/LRAT criterion.

Public artifacts can use deterministic gzip chunks whose uncompressed sizes are at most five hundred KiB, reassembled and hash-checked in a fresh temporary directory. Raw trees and original checkpoints remain preserved in the private workspace evidence. No output is a confirmed scientific claim until the complete required gates pass.
