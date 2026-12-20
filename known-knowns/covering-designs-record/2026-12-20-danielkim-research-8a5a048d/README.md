# Covering seven-subsets of 79 points

## What

The supplied covering proves C(79,24,7) ≤ 35,570, improving the live Covering Repository count of 37,577 on 20 December 2026 by 2,007 blocks.

Each seven-set belongs to a hyperplane section of an 80-point set in PG(7,4). We pair small sections and use 28 blocks for each 32-point section. After removing point 80, reusing all 28 blocks in the 280 affected large sections wastes space. A local 24-block cover on 31 points saves 1,120 blocks.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the [package directory](https://github.com/danielkim-research/V3R1T4S/tree/claim/2026-12-20-danielkim-research-8a5a048d/known-knowns/covering-designs-record/2026-12-20-danielkim-research-8a5a048d). Allow a few minutes on a laptop. The last line should be `PASS`. The checker decodes the object, checks its digest, validates each row and exhaustively tests all 2,898,753,715 seven-subsets. Python 3.10+ and GCC with C++17 support are sufficient.

## Compared to

The [Covering Repository row](https://www.coveringrepository.com/history.aspx?id=117608) for v=79, k=24, t=m=7 listed 37,577 blocks by Dan M. Manual check recorded 2026-12-20T07:53:04Z under rule 5 after HTTP 403. The new list saves 2,007 blocks (5.34%). The comparison notes document the HTTP response and the human check separately.

## Not claimed

Optimality, historical priority and acceptance by the table maintainer remain open. The replication protocol was recorded after discovery and before the verification run.

## Credits

[danielkim-research](https://github.com/danielkim-research/covering-designs) initiated the project and requested prior-work checks. OpenAI Codex agents constructed the candidate and ran the verification and review. [Dan M](https://www.coveringrepository.com/history.aspx?id=117608) supplied the earlier entry in [Giovanni Acerbi's table](https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7). [Daniel Gordon's archive](https://zenodo.org/records/24119701) records A. West's earlier construction. The [method references](https://github.com/danielkim-research/covering-designs/blob/aaf4eb2ac0c9bfdeb30e6822c14be82d294f8ef3/proof.md#background) include Gordon, Kuperberg and Patashnik, Lavrauw and Van de Voorde, and Csajbók et al.
