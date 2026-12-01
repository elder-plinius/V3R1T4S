# The Record We Beat — `coin-basket-adversarial-games`

## Status Sources
1. **OEIS A392305**:
   - URL: `https://oeis.org/A392305`
   - Entry Name: Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.
   - Author: Ruediger Jehn
   - Fetched: 2026-10-28T00:31:14Z (HTTP 200, SHA-256 `ca6b94758a63e1b792855461b24cbc261a930f23b039cdcc1a1b8c3eb5d781ee`)
   - Previous record: Published through $n = 16$ only ($1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6$). All values for $n \ge 17$ were open.

2. **OEIS A391538**:
   - URL: `https://oeis.org/A391538`
   - Entry Name: Guaranteed win if opponent chooses one of three baskets and the player chooses the coins with values from 1 to n (see Comments for details).
   - Author: Ruediger Jehn (citing *Game of Chests* by Fabien Niessen and Silas Rathke)
   - Fetched: 2026-10-28T00:31:14Z (HTTP 200, SHA-256 `9d84f8723dd470e74956d48af05dbfec0a8d25470bb3eb6a919da8cedb94a7cf`)
   - Previous record: Published through $n = 14$ ($1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44$). The conjectured formula $a(n) = \lfloor n(n-1)/6 \rfloor + n$ for $n > 4$ was unproved and unverified for $n \ge 15$.

## New Frontier Established
- $A392305$: Partial win `p2` confirmed for $a(17) = 7$ and $a(18) = 7$ via two-sided decision-bracket minimax search in two independent Rust solvers (also confirmed by independent review), reproducing $n = 1..16$, with two-sided placer and presenter strategy tables archived at `doi:10.5281/zenodo.24733935`. Compiled Rust solver outputs also give $a(19) = 8$ and $a(20) = 8$ (no serialized strategy tables archived).
- $A391538$: Compiled Rust decision-bracket minimax solvers yield $a(15..21) = 50, 56, 62, 69, 76, 83, 91$, matching the conjectured formula $\lfloor n(n-1)/6 \rfloor + n$ across $n = 5..21$ while reproducing $n = 1..14$ (no serialized strategy tables archived).
