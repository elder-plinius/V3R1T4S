# Covering seven-subsets of 80 points

## What

The supplied covering proves C(80,24,7) ≤ 36,690, improving the live Covering Repository count of 41,691 on 20 December 2026 by 5,001 blocks.

Each seven-set belongs to a hyperplane section of an 80-point set in PG(7,4). We pair small sections and use 28 blocks for each 32-point section. Padding every small section individually would use more blocks. A matching pairs all 8,100 nonconstant sections of size 16.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the [package directory](https://github.com/danielkim-research/V3R1T4S/tree/claim/2026-12-20-danielkim-research-4efe790c/known-knowns/covering-designs-record/2026-12-20-danielkim-research-4efe790c). Allow a few minutes on a laptop. The last line should be `PASS`. The checker decodes the object, checks its digest, validates each row and exhaustively tests all 3,176,716,400 seven-subsets. Python 3.10+ and GCC with C++17 support are sufficient.

## Compared to

The [Covering Repository row](https://www.coveringrepository.com/history.aspx?id=117609) for v=80, k=24, t=m=7 listed 41,691 blocks by Dan M. Manual check recorded 2026-12-20T07:53:04Z under rule 5 after HTTP 403. The new list saves 5,001 blocks (12.00%). The comparison notes document the HTTP response and the human check separately.

## Not claimed

Optimality, historical priority and acceptance by the table maintainer remain open. The replication protocol was recorded after discovery and before the verification run.

## Credits

[danielkim-research](https://github.com/danielkim-research/covering-designs) initiated the project and requested prior-work checks. OpenAI Codex agents constructed the candidate and ran the verification and review. [Dan M](https://www.coveringrepository.com/history.aspx?id=117609) supplied the earlier entry in [Giovanni Acerbi's table](https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7). [Daniel Gordon's archive](https://zenodo.org/records/24119701) records A. West's earlier construction. The [method references](https://github.com/danielkim-research/covering-designs/blob/aaf4eb2ac0c9bfdeb30e6822c14be82d294f8ef3/proof.md#background) include Gordon, Kuperberg and Patashnik, Lavrauw and Van de Voorde, and Csajbók et al.
