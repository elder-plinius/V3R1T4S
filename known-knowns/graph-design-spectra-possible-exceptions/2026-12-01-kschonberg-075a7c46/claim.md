Claim: K_16 admits no decomposition into twelve copies of n10 (G178), via the attached finite-state encoding and LRAT certificate.

Target: graph-design-spectra-possible-exceptions

Binding partial win p2, verbatim:
A machine-checked non-existence proof for K_16 into n3, n6 or n10, or for K_21 into 7 icosahedra, with a DRAT/LRAT certificate from an audited encoding.

Full success criterion (construction alternative), verbatim:
Success means an explicit decomposition, for a pair (G,n) listed in (a), (b) or (c): (n3, n6 or n10, 16); (icosahedron, v in {21,141,156,201,261,276}); (one of the 54 graphs, 505). It is given as a list of n(n-1)/(2|E(G)|) injective maps V(G) -> {0..n-1} that together cover every edge of K_n exactly once. Two independent programs must verify it. At claim time the case must still be a possible exception, checked by a fresh search of Forbes' arXiv/ORCID lists, the Bryant-McCourt site and the literature.

Definition: host vertices 0..15; every host pair must occur exactly once. Graph n10 has zero-based edges {(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)}. Thus it is a K4 on roles 0..3, roof 4 adjacent to roles 1,2,3, and leaf 5 adjacent to role 0.

Status sources: https://arxiv.org/abs/2004.08963 ; https://arxiv.org/abs/2401.02846 ; http://g-designs.smp.uq.edu.au/ . The earlier CDM endpoint returned 403 and must not be retried or bypassed.
