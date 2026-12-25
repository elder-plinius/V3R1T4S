# How we found it (contributor text, unverified)

The brief was partial win p1 of the V3R1T4S target full-flag-codes-binary-a2f-5-2: a set of at least 225 full flags of F_2^6 with pairwise injection distance at least 6, beating the published lower bound A^f_2(6, 6) >= 224 of Kurz (arXiv:2005.04768).

What came before. The main target, A^f_2(5, 2), was searched with large-neighbourhood CP-SAT, orbit restrictions and several symmetry groups; it stayed at 3,120, matching the published lower bound. That work is not part of this claim.

What worked for p1. Kurz's lower bound 224 came from an ILP with a prescribed cyclic group, so we looked at unions of orbits of the Singer cycle C_63 of GL(6, 2). We enumerated the 615,195 full flags of F_2^6, split them into the 9,765 orbits of C_63, kept the full-size orbits with no internal pair below distance 6, built the compatibility graph of those orbits, and ran an exact maximum-clique search. It returned a clique of 6 orbits, that is 6 x 63 = 378 flags. Two independently written checkers, one in C and one in Python, confirm that the 378 flags are distinct full flags with minimum injection distance 6.

Limits. 378 is the largest code that is a union of C_63-orbits; larger codes without this symmetry are not excluded. The published upper bound is 567.
