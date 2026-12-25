# Full flag codes over F_2 (partial win p1): 378 full flags of F_2^6 with pairwise injection distance at least 6 (published lower bound A^f_2(6, 6) >= 224)

## What

Status: CONFIRMED_PARTIAL (partial win p1). Three fresh skeptics each returned pass: true: panel/reproduce.md (REPRODUCE), panel/novelty.md (NOVELTY) and panel/criterion.md (CRITERION). The honesty gate, panel/gate.md, records status: CONFIRMED_PARTIAL. Its confirmed_scope, copied character for character from panel/criterion.md, is quoted verbatim here:

> confirmed_scope: Partial win p1 only: object/p1_solution_378.txt lists 378 distinct full flags of F_2^6 whose pairwise injection (Grassmann) distances sum_{i=1..5} (dim W_i - dim(W_i cap W'_i)) are all at least 6, so A^f_2(6, 6) >= 378, strictly above the published lower bound 224 of Kurz (arXiv:2005.04768); this is not the main target A^f_2(5, 2), not partial win p2, and not an exact value, upper bound or optimality claim for A^f_2(6, 6).

A full flag of F_2^6 is a chain W1 < W2 < W3 < W4 < W5 with dim W_i = i. A^f_2(6, 6) is the largest number of full flags of F_2^6 with pairwise injection distance at least 6.

- Object: object/p1_solution_378.txt, a count line followed by 378 lines of five decimal subspace masks (sha256 19c606f7d80d86833d5474d036da145029f8135dc2369c790f93bd06d8c2da49), and object/p1_solution_378_bases.txt, the same flags as ordered bases b1..b5 with W_k = span(b1..bk) (sha256 e037046c4f701be3333cc199f3222e40d938f8c1a5bd4a95ede31aad9dddbbd3). Formats: object/FORMAT.md.
- Check: two independently written verifiers (C and Python) confirm 378 distinct full flags, minimum injection distance 6, and that the bases generate exactly the listed subspaces.
- Structure: the 378 flags are the union of 6 orbits of 63 flags each under the Singer cycle C_63.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: an exact maximum-clique search on the compatibility graph of the C_63-orbits of full flags (how-we-built-it/solve_p1_c63.c). See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    sh verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh, has both verifiers accept the two object files, and runs tightened negative controls on both verifiers: a duplicate flag, a non-subspace, a broken nesting, and a flag at injection distance below 6. Each rejection must exit with status 1 and print that checker's exact rejection string. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Kurz, Bounds for flag codes, arXiv:2005.04768v3 | A^f_2(6, 6) >= | 224 | 378 | 2026-12-25T14:04:38Z |
| Kurz, Constructions and bounds for subspace codes, arXiv:2112.11766v4 (21 Dec 2026) | Section 9.2, A^f_2(6, 6) | lower bound not raised above 224 (upper bound 567) | 378 | 2026-12-25T14:04:37Z |

Fetch record and literature sweep: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No claim about the main target A^f_2(5, 2) or about partial win p2.
- No exact value of A^f_2(6, 6) and no new upper bound; the published upper bound is 567.
- No claim that 378 is the largest possible code; it is the largest union of C_63-orbits with minimum injection distance at least 6.
- No result for any other q, n or d.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Sascha Kurz, Bounds for flag codes, Designs, Codes and Cryptography 89 (2021) 2759-2785, arXiv:2005.04768: the lower bound 224 and the upper bound 567 for A^f_2(6, 6).
- Sascha Kurz, Constructions and bounds for subspace codes, arXiv:2112.11766: the survey whose Section 9.2 records the flag-code bounds.
- D. Liebhold, G. Nebe and A. Vazquez-Castro, Network coding with flags, Designs, Codes and Cryptography 86 (2018) 269-284: flag codes and the flag distance.
- R. Kumar and S. K. Singh; J. Jia and Y. Chang; C. Alonso-Gonzalez and M. A. Navarro-Perez: authors of the 2025-2026 flag-code papers checked in the literature sweep.
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).
