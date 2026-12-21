# How we found it (contributor text, unverified)

The brief was the V3R1T4S target equidistant-subspace-codes-b2-8-1-4: find more than 40 four-dimensional subspaces of F_2^8 that pairwise meet in exactly a 1-dimensional subspace.

What failed or plateaued. The lifted route reproduced the published numbers and no more. Lifting Kurz's 5-dimensional 4 x 4 constant-rank-3 code gave 32 members, and its exact max-clique extension over all 200787 4-subspaces gave 36. Sampling 3000 random 5-dimensional constant-rank-3 spaces and extending each exactly reproduced the standing 40 (195 of them reached 40) but never more. Large-neighbourhood search from those 40-member codes stayed at 40.

What worked. We followed the bank's second suggestion and dropped the lifting structure, searching for codes that are unions of orbits under subgroups of GL(8, 2). For each subgroup we listed its orbits on 4-subspaces, kept the orbits that are equidistant by themselves, built the compatibility graph of those orbits, and solved a weighted max-clique with orbit sizes as weights. A first sweep over 30 or so cyclic, dihedral, Frobenius and 2-group actions found 49 under the order-7 action on F_2^3 + (F_2^3)* + F_2^2 that uses the two dual primitive cubics. That run had kept only the 2048 heaviest of 5307 equidistant orbits. Rerunning the full orbit graph gave 57, and the same code appeared under the order-21 group C_7 : C_3. An unrestricted scan showed the 57-member code is maximal, and 1500 large-neighbourhood-search iterations did not improve it.

Limits. The orbit search covers only the subgroups we listed, and the local searches are heuristic. Nothing here bounds B_2(8, 1; 4) from above.
