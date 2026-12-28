# How we found it (contributor text, unverified)

The brief was partial win p1 of the V3R1T4S target equidistant-subspace-codes-b2-8-1-4: find at least 65 five-dimensional subspaces of F_2^10 that pairwise meet in exactly a 1-dimensional subspace, beating the standing lower bound 64.

Background from the main cell of the same target. For B_2(8, 1; 4), lifting Kurz's constant-rank codes and extending them exactly reproduced the standing 40 but never more, and large-neighbourhood search from those 40-member codes stayed at 40. What worked there was the bank's second suggestion: drop the lifting structure and search for codes that are unions of orbits under subgroups of the general linear group. That search used orbits on subspaces, kept the orbits that are equidistant by themselves, built the compatibility graph of those orbits, and solved a weighted max-clique with orbit sizes as weights.

For p1 we moved the same idea to F_2^10 = F_2^4 + (F_2^4)* + F_2^2 with the order-15 action from the dual primitive quartics x^4 + x + 1 and x^4 + x^3 + 1. Taking a fixed 5-space and equidistant C_15 orbits through a fixed intersection point gave 1 + 5 x 15 = 76 (how-we-built-it/code/hunt_p1_c15.c). Searches with the larger group C_15 : C_4 and with extra orbits (hunt_p1_frob.c, hunt_p1_filtered.c, hunt_p1_ext.c) reached 76 again but not more. Seen under C_15 : C_4, the 76-member code splits as 1 + 15 + 60.

Limits. The orbit search covers only the groups and orbit types we listed, and nothing here bounds B_2(10, 1; 5) from above.
