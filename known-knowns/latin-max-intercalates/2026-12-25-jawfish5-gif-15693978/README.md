# Latin squares with many intercalates: an order-22 Latin square with 1,551 intercalates (live OEIS A092237 bound for n = 22: 1,497)

## What

Status: CONFIRMED_SOLUTION (main criterion). Three fresh skeptics each returned pass: true: panel/reproduce.md (REPRODUCE), panel/novelty.md (NOVELTY) and panel/criterion.md (CRITERION). The honesty gate, panel/gate.md, records status: CONFIRMED_SOLUTION. Its confirmed_scope, copied character for character from panel/criterion.md, is quoted verbatim here:

> confirmed_scope: object/square_n22_1551.txt is a Latin square of order 22 with 1,551 intercalates (2 x 2 Latin subsquares), which is strictly greater than 1,497, the largest lower bound listed for n = 22 in OEIS A092237 (comments and the proving lists a092237_2.txt and a092237_3.txt) and OEIS A307164 (comments and the proving list a307164_5.txt), as re-fetched on 2026-12-25 at 12:40:51Z-12:41:02Z.

An intercalate is a 2 x 2 Latin subsquare. OEIS A092237(n) is the maximum number of intercalates in a Latin square of order n.

- Object: object/square_n22_1551.txt, 22 rows of 22 symbols from 0 to 21, separated by spaces (sha256 15693978a2ede572a9c6adcc7767facf5268fbab76c08d7a61753862020e9d4b).
- Count: 1,551 intercalates, agreed by two independently written verifiers (C and Python), both of which count by exhaustive enumeration of row pairs and column pairs. The proven upper bound for even order is n^2(n-1)/4 = 2,541 (Heinrich and Wallis), so 1,551 is far below it.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: the order-23 square posted in a092237_3.txt (listed a(23) >= 2002) was reduced by reverse prolongation on symbol 8, which gave an order-22 Latin square with 1,515 intercalates. A randomized local search (how-we-built-it/code/ls_search.c) started from that square reached 1,551. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    sh verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh, has both verifiers accept the object with 1,551 > 1,497 and confirm that the standing baseline square has 1,497, and runs tightened negative controls on both verifiers: a non-Latin row swap, a single-cell corruption, the standing 1,497 baseline, and the object tested against its own count. Each rejection must exit with status 1 and print that checker's specific rejection message. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| OEIS A092237 comment (revision #75, approved Dec 24 2026) | a(22) >= | 1497 | 1551 | 2026-12-25T12:27:08Z |
| OEIS A092237/a092237_3.txt (current proving list, maximum intercalates) | n=22, a(22)>= | 1497 | 1551 | 2026-12-25T12:27:55Z |
| OEIS A092237/a092237_2.txt (older proving list cited by the bank) | n=22, a(22)>= | 1497 | 1551 | 2026-12-25T12:28:00Z |
| OEIS A307164 comment and A307164/a307164_5.txt (diagonal Latin squares) | a(22) >= | 887 | 1551 | 2026-12-25T12:27:12Z and 12:27:58Z |

The bar for the main criterion is the largest of these values, 1,497. URLs: https://oeis.org/A092237 , https://oeis.org/A092237/a092237_3.txt , https://oeis.org/A092237/a092237_2.txt , https://oeis.org/A307164 , https://oeis.org/A307164/a307164_5.txt . Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No exact value of A092237(22) and no upper bound other than the known 2,541.
- No claim that 1,551 is the best value this search method can reach; the local search is heuristic.
- The partial win p1 (a diagonal Latin square of order 22 with 1,069 intercalates, against the A307164 bound 887) is a separate claim in its own package, following the rule of one object or table cell per claim.
- No result for any other order n.
- Nothing beyond the confirmed_scope quoted under "## What"; the three-skeptic panel and the honesty gate passed that scope as CONFIRMED_SOLUTION.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Eduard I. Vatutin, author of the lower-bound comments and proving lists of OEIS A092237 and A307164, including the order-22 square with 1,497 intercalates (composite squares method 2x11, Jan 23 2024) and the order-23 square with 2,002 intercalates (LS N+1 -> N method, Sep 26 2026) that was reduced to the starting square: https://oeis.org/A092237 , https://oeis.org/A092237/a092237_3.txt
- Richard Bean, who started OEIS A092237 (Feb 17 2004) and computed the exact values for n <= 9.
- Katherine Heinrich and W. D. Wallis, The maximum number of intercalates in a Latin square, Combinatorial Mathematics VIII, 1980, 221-233 (the upper bounds).
- Mark T. Jacobson and Peter Matthews, Generating uniformly distributed random Latin squares, Journal of Combinatorial Designs 4 (1996) (the chain moves used in the local search).
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search programs, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).
