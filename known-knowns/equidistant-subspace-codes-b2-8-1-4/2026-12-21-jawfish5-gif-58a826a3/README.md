# Equidistant subspace codes: B_2(8, 1; 4) >= 57 (beats the standing lower bound 40 by +17)

## What

Confirmed scope (recorded verbatim as confirmed_scope in panel/gate.md; status CONFIRMED_SOLUTION after the three-skeptic panel):

> object/best_record_57.json is an explicit set of 57 distinct 4-dimensional subspaces of F_2^8 in which every pair of distinct members intersects in a subspace of dimension exactly 1, so B_2(8, 1; 4) >= 57, which is strictly greater than the 40 in the bank success criterion (Kurz, arXiv:2112.11766v3, Section 12), meeting the full success criterion; this scope covers only the main cell and does not include the bundled p1 object object/p1_record_76.json.

B_q(n, t; k) is the largest number of k-dimensional subspaces of F_q^n whose pairwise intersections all have dimension exactly t.

- Object: object/best_record_57.json (57 generator matrices, each 4 x 8 over F_2; sha256 58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332).

The code is a non-sunflower: no nonzero vector lies in every member. It is invariant under a cyclic group of order 7 acting on F_2^8 = F_(2^3) + (F_(2^3))* + F_2^2 by the dual pair of primitive cubics x^3 + x + 1 and x^3 + x^2 + 1; it splits as 1 + 7 + 7 x 7 orbits. It is maximal: no further 4-subspace of F_2^8 meets all 57 members in dimension exactly 1.

Why it matters: subspace codes are the codewords of random linear network coding, where packets are mixed at intermediate routers, and they also appear in distributed storage; equidistant codes keep every pair of codewords at the same subspace distance, which makes error behaviour uniform across the code.

## Check it yourself

From this folder:

    sh verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (sh, python3, sha256sum; gcc only for the rebuild step). It checks SHA256SUMS, verifies the object and two positive controls with two independently written GF(2) checkers, checks that the object is maximal, runs a negative control, and rebuilds the search program to reproduce the 57-member code. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Kurz, arXiv:2112.11766v3, Section 12 | B_2(8, 1; 4) lower bound | 40 | 57 | 2026-12-21T15:05:15Z |
| V3R1T4S PRs and known-knowns | equidistant-subspace-codes-b2-8-1-4 | no PR and no known-knowns entry | this claim | 2026-12-21T15:05:16Z |

URLs: https://arxiv.org/abs/2112.11766 , https://arxiv.org/html/2112.11766 . Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md. The bank page cites "Section 9.1"; in v3 the equidistant section is Section 12 (numbered 9.1 in an earlier version's scheme), and it contains the bound 40.

Against the V3R1T4S success rule: the main criterion asks for M >= 41 four-dimensional subspaces of F_2^8 with every pair meeting in dimension exactly 1, strictly more than 40 and more than any newer published value. This package gives M = 57.

## Not claimed

- No exact value of B_2(8, 1; 4) and no upper bound. Maximality (nothing can be added to the 57) does not rule out a larger code elsewhere.
- Partial win p1 (B_2(10, 1; 5)) is intentionally not bundled in this package, per V3R1T4S's rule of one object or table cell per claim. The three panel reports in panel/ were written while p1 was still bundled, and they are kept as written.
- Partial win p2 (an upper-bound certificate below 210) is not claimed.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Sascha Kurz, Constructions and bounds for subspace codes, arXiv:2112.11766v3 (20 Dec 2025), Section 12: https://arxiv.org/abs/2112.11766
- Nigel Boston, Spaces of constant rank matrices over GF(2), cited by Kurz as the source of the lifted bound 32.
- T. Etzion and N. Raviv, Equidistant codes in the Grassmannian, Discrete Applied Mathematics (the sunflower threshold giving B_2(8, 1; 4) <= 210).
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search programs, checkers and text were produced with AI assistance by Grok Bot (Newton), working for the contributor credited as jawfish5-gif.
