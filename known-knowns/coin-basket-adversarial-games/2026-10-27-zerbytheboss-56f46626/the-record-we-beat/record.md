Record Summary — coin-basket-adversarial-games

Primary Status Source:
URL: https://oeis.org/A392305
Fetched (UTC): 2026-10-28T00:31:14Z
HTTP Status: 200
SHA-256: ca6b94758a63e1b792855461b24cbc261a930f23b039cdcc1a1b8c3eb5d781ee

Secondary Status Source:
URL: https://oeis.org/A391538
Fetched (UTC): 2026-10-28T00:31:14Z
HTTP Status: 200
SHA-256: 9d84f8723dd470e74956d48af05dbfec0a8d25470bb3eb6a919da8cedb94a7cf

Extracted Cell Record:
| coin-basket-adversarial-games | A392305(17..18) | open | https://oeis.org/A392305 |

Published Status Metadata:
- Sequence A392305: Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair., by Ruediger Jehn.
- Published terms: n = 1..16: 1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6 (Revision #13, 20 Jan 2026).
- Terms beyond n=16 are open.
- Sequence A391538: Guaranteed win if opponent chooses one of three baskets and the player chooses the coins with values from 1 to n (see Comments for details)., by Ruediger Jehn (citing Game of Chests by Fabien Niessen and Silas Rathke).
- Published terms: n = 1..14: 1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44 (Revision #18, 30 Dec 2025). Conjectured formula a(n) = floor(n(n-1)/6) + n for n > 4.
- Partial win p2 resolution: A392305 confirmed for n=17, 18 as 7, 7 via two-sided decision-bracket minimax search (reproducing n=1..16) with two-sided placer and presenter strategy tables archived at doi:10.5281/zenodo.24733935; compiled Rust solvers also output A392305(19..20) = 8, 8 and A391538(15..21) = 50, 56, 62, 69, 76, 83, 91 matching the conjectured formula (no serialized strategy tables shipped for those ranges).
