# Construction

Contributor text, unverified.

We prescribed the cyclic group H of order 63 acting on GF(64) + GF(4) by multiplication by x modulo x^6 + x + 1 on the low 6 bits and by x modulo x^2 + x + 1 on the high 2 bits. Under H, the 10,795 two-dimensional subspaces of GF(2)^8 form 173 line orbits, and the 97,155 three-dimensional subspaces form 1,398 internally compatible plane orbits: 1,394 of length 63, one of length 9, and three of length 21.

We fixed the unique length-9 orbit and one length-21 orbit together (30 planes), leaving 1,257 compatible long orbits of length 63. Fixed-cardinality tabu search (`how-we-built-it/focus.cpp`, seed 133, mask 3, action 63) reached zero conflicting pairs for 21 long orbits at iteration index 7,841,057, giving 21 x 63 + 9 + 21 = 1,353 planes. The compact orbit representatives are recorded in `how-we-built-it/winner.orbits` and `how-we-built-it/certificate.py`, which regenerates `object/codewords.txt` byte for byte.

As context only, an exhaustive search shows 1,353 is the maximum for unions of orbits of this order-63 cyclic group; the unrestricted maximum for A_2(8,4;3) remains open.
