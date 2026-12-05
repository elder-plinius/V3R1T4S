# Adversarial Coin-Basket Games: Exact Minimax Solutions (`coin-basket-adversarial-games`)

## What
CONFIRMED_PARTIAL (partial win p2: A392305(17) and A392305(18) only, with the two-sided certificate and calibration): For OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.), A392305(17) = 7 and A392305(18) = 7, with two-sided placer and presenter strategy-table certificates archived at doi:10.5281/zenodo.24733935 (https://doi.org/10.5281/zenodo.24733935) and exact calibration reproducing A392305 for n = 1..16 (while A392305(19..20) = (8, 8) and A391538(15..21) = (50, 56, 62, 69, 76, 83, 91) are reported as uncertified solver outputs without strategy tables).

## Check It Yourself
Run from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
Expected output line: `PASS` (verifies in < 0.2 seconds using pure Python standard library; note that `verify-it-yourself/check_game.py` recomputes game minimax values from first principles only for $n = 1..6$ and checks $n \ge 7$ in `object/` and the archived strategy-table metadata against constants hard-coded in the script and the conjectured A391538 formula).

### Archived Strategy Tables (`n = 17, 18` — Partial Win `p2`)
Because the presenter strategy tables for $n = 17$ and $n = 18$ exceed the repository's 1 MB per-file and 50 MB package size limits, all four compressed binary strategy tables are published in the public Zenodo archive [`doi:10.5281/zenodo.24733935`](https://doi.org/10.5281/zenodo.24733935) (`https://zenodo.org/records/24733935`):

| File | Size (bytes) | Rules | SHA-256 |
|---|---:|---:|---|
| `a392305_n17_placer.bin.gz` | `257944` | `99496` | `64b4d2f344fa8901c893c856668b28a8e9094501cfc78a75481d71b6eb7164ad` |
| `a392305_n17_presenter.bin.gz` | `18813820` | `7701820` | `0c287d1cdfd6e0a2ca30f310e17e425f4fe148f10563802881e5887d7b7e5ced` |
| `a392305_n18_placer.bin.gz` | `642184` | `241387` | `d41618b67931d5a61e2eacc830291f1706c99c9a2bd07329c9e27047ada4b2e6` |
| `a392305_n18_presenter.bin.gz` | `64115454` | `25985878` | `3b45d7e2de86b01d09e2b2d30a0e826c17864005b65a1776d8950cad081bcf8d` |

To verify the downloaded tables across all reachable game-graph states (`n = 17, 18`, ~112 seconds total):
```sh
gzip -dk a392305_n*.bin.gz
rustc -O how-we-built-it/code/verify_bin_tables.rs -o verify_bin_tables
./verify_bin_tables .
```

## Compared To
- Primary Status Source: `https://oeis.org/A392305` (fetched UTC `2026-10-28T00:31:14Z`, HTTP 200, SHA-256 `ca6b94758a63e1b792855461b24cbc261a930f23b039cdcc1a1b8c3eb5d781ee`).
- Secondary Status Source: `https://oeis.org/A391538` (fetched UTC `2026-10-28T00:31:14Z`, HTTP 200, SHA-256 `9d84f8723dd470e74956d48af05dbfec0a8d25470bb3eb6a919da8cedb94a7cf`).
- Literature Status:
  - OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair., by Ruediger Jehn) was known only through $n=16$ (`[1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6]`, Revision #13, 20 Jan 2026). All terms $n \ge 17$ were open.
  - OEIS A391538 (Guaranteed win if opponent chooses one of three baskets and the player chooses the coins with values from 1 to n (see Comments for details)., by Ruediger Jehn, referencing Game of Chests by Fabien Niessen and Silas Rathke) was known only through $n=14$ (`[1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44]`, Revision #18, 30 Dec 2025). The conjectured formula $a(n) = \lfloor n(n-1)/6 \rfloor + n$ for $n > 4$ was unproved and unverified for $n \ge 15$.
- This Work:
  - Claims partial win **p2** (`A392305(17) = 7` and `A392305(18) = 7` only, with two-sided placer and presenter strategy-table certificates archived at [`doi:10.5281/zenodo.24733935`](https://doi.org/10.5281/zenodo.24733935) and exact calibration reproducing $n = 1..16$ bit-for-bit, independently confirmed).
  - Reports compiled Rust solver outputs $A392305(19) = 8$, $A392305(20) = 8$, and $A391538(15..21) = [50, 56, 62, 69, 76, 83, 91]$ matching $\lfloor n(n-1)/6 \rfloor + n$ (without serialized strategy tables).

## Not Claimed
- We do not ship or archive serialized placer and presenter strategy tables for $A392305(19..20)$ or $A391538(15..22)$ and therefore do not claim full `CONFIRMED` ($n = 17..20$) or partial win `p1` ($A391538(15..22)$); this submission claims partial win `p2` only.
- We do not claim an analytic closed-form formula for A392305; the confirmed values for $n = 17, 18$ are established via two-sided minimax search and verified two-sided strategy tables.
- We do not claim a formal deductive proof of the A391538 formula for any infinite range; compiled Rust decision-bracket solvers match $\lfloor n(n-1)/6 \rfloor + n$ for $n = 5..21$ without counterexample.
- We make no submission to the OEIS; that action is reserved exclusively for human maintainers.

## Credits
- Fabien Niessen and Silas Rathke as authors of *Game of Chests* (`https://www.mathekalender.de/wp/calendar/challenges/2025-01-en/`).
- Ruediger Jehn as author of OEIS entries A392305 (`https://oeis.org/A392305`) and A391538 (`https://oeis.org/A391538`) and the online game *Fill your basket* (`https://ruedigerj.github.io/fill_your_basket/`).
- The Online Encyclopedia of Integer Sequences (OEIS) foundation.
- Contributor: `zerbytheboss` (GitHub account `HindsightWise` is the contributor's GitHub account corresponding to credit name `zerbytheboss`).
