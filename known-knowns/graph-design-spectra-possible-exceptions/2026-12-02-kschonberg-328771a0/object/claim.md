target_id: graph-design-spectra-possible-exceptions
status: PROMISING (unconfirmed candidate for independent review)

The supplied finite-state encoding and LRAT derivation assert that K_16 has no edge decomposition into twelve copies of the graph n6=G189 defined below.

Literal graph, vertices 0..5: edges {01,03,04,05,13,14,15,23,24,25}. Equivalently K3,3 on {0,1,2}|{3,4,5}, plus edge01. This is n6=G189 in Forbes and Griggs, Table1, https://arxiv.org/abs/2004.08963 . Host vertices are0..15 and a design would have12 injective six-vertex maps covering each host edge once. The exact candidate scope is only this graph and host order.

Binding full success criterion (verbatim):
Success means an explicit decomposition, for a pair (G,n) listed in (a), (b) or (c): (n3, n6 or n10, 16); (icosahedron, v in {21,141,156,201,261,276}); (one of the 54 graphs, 505). It is given as a list of n(n-1)/(2|E(G)|) injective maps V(G) -> {0..n-1} that together cover every edge of K_n exactly once. Two independent programs must verify it. At claim time the case must still be a possible exception, checked by a fresh search of Forbes' arXiv/ORCID lists, the Bryant-McCourt site and the literature.

Named partial win p2 (verbatim):
A machine-checked non-existence proof for K_16 into n3, n6 or n10, or for K_21 into 7 icosahedra, with a DRAT/LRAT certificate from an audited encoding.

The proposed certificate uses an exhaustive audited finite-state encoding. Its semantic axioms must be checked from the literal graph; LRAT validity alone is not sufficient. reduction.md is the mathematical proof object defining this encoding. proof/ holds the deterministic compressed certificate and semantic-event streams; aux/ holds authored finite objects required to reconstruct the exact inputs. No external graph census is required. verify/ holds supplied checkers; a reproducer should write an independent checker from the definition before inspecting those implementations. No prior panel verdict or author run report is supplied.

Current primary/status sources: https://arxiv.org/abs/2004.08963 ; https://arxiv.org/abs/2401.02846 ; http://g-designs.smp.uq.edu.au/ ; https://arxiv.org/search/math?searchtype=author&query=Forbes,+A+D ; https://pub.orcid.org/v3.0/0000-0003-3805-7056/works . The CDM endpoint and an earlier unrelated accepted-manuscript endpoint were blocked previously and must not be retried or bypassed. Saved honest fetch metadata is in source-records.json; novelty requires a fresh independent primary-record/literature/competing-work check.

Credit: KSchonberg. Prior mathematical source: A.D.Forbes and T.S.Griggs, Designs for graphs with six vertices and ten edges II. No claim about n3, n10, other host orders, arrays or icosahedra is bundled.
