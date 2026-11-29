# Adversarial Coin-Basket Games: Exact Minimax Solutions (`coin-basket-adversarial-games`)

## What
CONFIRMED_PARTIAL: The exact minimax values of OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.) for n = 17 and n = 18 are 7 and 7 under optimal play, confirmed by independent exhaustive decision-bracket minimax solvers while reproducing A392305 for n = 1..16 and A391538 for n = 1..14 bit-for-bit; serialized strategy-table files for n = 17..20 are not shipped in this package, and A392305(19..20) = (8, 8) and A391538(15..21) = (50, 56, 62, 69, 76, 83, 91) are reported as compiled-solver outputs without strategy-table certificates.

## Check It Yourself
Run from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output line: `PASS` (verifies in < 0.2 seconds using pure Python standard library; note that `verify-it-yourself/check_game.py` recomputes game minimax values from first principles only for $n = 1..6$ and checks $n \ge 7$ in `object/` against numbers hard-coded in the script and the conjectured A391538 formula. To recompute $n \ge 7$ from scratch, compile and run the Rust solvers in `how-we-built-it/code/`).

## Compared To
- Primary Status Source: `https://oeis.org/A392305` (fetched UTC `2026-10-28T00:31:14Z`, HTTP 200, SHA-256 `ca6b94758a63e1b792855461b24cbc261a930f23b039cdcc1a1b8c3eb5d781ee`).
- Secondary Status Source: `https://oeis.org/A391538` (fetched UTC `2026-10-28T00:31:14Z`, HTTP 200, SHA-256 `9d84f8723dd470e74956d48af05dbfec0a8d25470bb3eb6a919da8cedb94a7cf`).
- Literature Status:
  - OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair., by Ruediger Jehn) was known only through $n=16$ (`[1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6]`, Revision #13, 20 Jan 2026). All terms $n \ge 17$ were open.
  - OEIS A391538 (Guaranteed win if opponent chooses one of three baskets and the player chooses the coins with values from 1 to n (see Comments for details)., by Ruediger Jehn, referencing Game of Chests by Fabien Niessen and Silas Rathke) was known only through $n=14$ (`[1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44]`, Revision #18, 30 Dec 2025). The conjectured formula $a(n) = \lfloor n(n-1)/6 \rfloor + n$ for $n > 4$ was unproved and unverified for $n \ge 15$.
- This Work:
  - Computes and confirms $A392305(17) = 7$ and $A392305(18) = 7$ via exhaustive decision-bracket minimax search in two independent Rust solvers (also confirmed by independent review), reproducing $n = 1..16$ bit-for-bit.
  - Reports compiled Rust solver outputs $A392305(19) = 8$, $A392305(20) = 8$, and $A391538(15..21) = [50, 56, 62, 69, 76, 83, 91]$ matching $\lfloor n(n-1)/6 \rfloor + n$ (without serialized strategy tables).

## Not Claimed
- We do not ship serialized placer and presenter strategy tables for $n = 17..20$ in this package (the $n = 17$ tables alone exceed 7.8 million rules) and therefore do not claim strategy-table certificates for $n \ge 17$, nor full `CONFIRMED` or partial wins `p1`/`p2`.
- We do not claim an analytic closed-form formula for A392305; the confirmed values for $n = 17, 18$ are established via exhaustive minimax decision-bracket search in two independent compiled solvers.
- We do not claim a formal deductive proof of the A391538 formula for any infinite range; compiled Rust decision-bracket solvers match $\lfloor n(n-1)/6 \rfloor + n$ for $n = 5..21$ without counterexample.
- We make no submission to the OEIS; that action is reserved exclusively for human maintainers.

## Credits
- Fabien Niessen and Silas Rathke as authors of *Game of Chests* (`https://www.mathekalender.de/wp/calendar/challenges/2025-01-en/`).
- Ruediger Jehn as author of OEIS entries A392305 (`https://oeis.org/A392305`) and A391538 (`https://oeis.org/A391538`) and the online game *Fill your basket* (`https://ruedigerj.github.io/fill_your_basket/`).
- The Online Encyclopedia of Integer Sequences (OEIS) foundation.
- Contributor: `zerbytheboss` (GitHub account `HindsightWise` is the contributor's GitHub account corresponding to credit name `zerbytheboss`).
