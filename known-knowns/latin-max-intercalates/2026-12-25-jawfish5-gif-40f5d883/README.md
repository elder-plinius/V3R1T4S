# Diagonal Latin squares with many intercalates (partial win p1): an order-22 diagonal Latin square with 1,069 intercalates (live OEIS A307164 bound for n = 22: 887)

## What

Status: CONFIRMED_PARTIAL (partial win p1). Three fresh skeptics each returned pass: true: panel/reproduce.md (REPRODUCE), panel/novelty.md (NOVELTY) and panel/criterion.md (CRITERION). The honesty gate, panel/gate.md, records status: CONFIRMED_PARTIAL. Its confirmed_scope, copied character for character from panel/criterion.md, is quoted verbatim here:

> confirmed_scope: object/square_n22_diag_1069.txt is a diagonal Latin square of order 22 (both the main diagonal and the antidiagonal are transversals) with 1,069 intercalates (2 x 2 Latin subsquares), which is strictly greater than 887, the lower bound listed for n = 22 in OEIS A307164 (comments and the proving list a307164_5.txt), as re-fetched on 2026-12-25 at 12:40:52Z-12:41:02Z; this meets partial win p1 for n = 22 only.

An intercalate is a 2 x 2 Latin subsquare. OEIS A307164(n) is the maximum number of intercalates in a diagonal Latin square of order n, that is, a Latin square whose main diagonal and antidiagonal each contain n distinct symbols. This is partial win p1 of the V3R1T4S target latin-max-intercalates.

- Object: object/square_n22_diag_1069.txt, 22 rows of 22 symbols from 0 to 21, separated by spaces (sha256 40f5d883243d27ecee46943f1ebb793969a07c0b2cf8f23dd1899b77b44ca847).
- Count: 1,069 intercalates, agreed by two independently written verifiers (C and Python), both of which check that the square is Latin and that both diagonals are transversals, and count intercalates by exhaustive enumeration of row pairs and column pairs.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: a randomized local search in diagonal mode (how-we-built-it/code/ls_search.c), started from the order-22 diagonal Latin square with 887 intercalates posted in a307164_5.txt, reached 1,069. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    sh verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh, has both verifiers accept the object as a diagonal Latin square with 1,069 > 887 and confirm that the standing baseline diagonal square has 887, and runs tightened negative controls on both verifiers: a non-Latin row swap, a single-cell corruption, a break of the main diagonal only, a break of the antidiagonal only, the standing 887 baseline, and the object tested against its own count. Each rejection must exit with status 1 and print that checker's specific rejection message. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| OEIS A307164 comment (revision #74, approved Oct 10 2025) | a(22) >= | 887 | 1069 | 2026-12-25T12:27:12Z |
| OEIS A307164/a307164_5.txt (proving list) | n=22, a(22)>= | 887 | 1069 | 2026-12-25T12:27:58Z |

URLs: https://oeis.org/A307164 , https://oeis.org/A307164/a307164_5.txt . Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No claim about the main criterion of latin-max-intercalates for general Latin squares. For comparison, the general bound for n = 22 in OEIS A092237 is 1,497, and the separate main-claim package gives a general Latin square of order 22 with 1,551 intercalates; neither is part of this claim.
- No exact value of A307164(22) and no upper bound.
- No claim that 1,069 is the best value this search method can reach; the local search is heuristic.
- No result for any other order n.
- Nothing beyond the confirmed_scope quoted under "## What"; the three-skeptic panel and the honesty gate passed that scope as CONFIRMED_PARTIAL.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Eduard I. Vatutin, who started OEIS A307164 (Mar 27 2019) and wrote its lower-bound comments and proving list a307164_5.txt, including the order-22 diagonal Latin square with 887 intercalates ("neighborhoods of special types of DLS", Feb 26 2025) used as the starting square: https://oeis.org/A307164 , https://oeis.org/A307164/a307164_5.txt
- Katherine Heinrich and W. D. Wallis, The maximum number of intercalates in a Latin square, Combinatorial Mathematics VIII, 1980, 221-233 (the upper bounds).
- Mark T. Jacobson and Peter Matthews, Generating uniformly distributed random Latin squares, Journal of Combinatorial Designs 4 (1996) (the chain moves used in the local search).
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search programs, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).
