# Square-Grid Lattice Gas Exact OEIS Counts — Dated `A054759(16)` (`p1`, Verifying `a(1..16)`) & Verified Row 28 Tables

## What
Partial win `p1` (dated against the `2026-10-29T08:06:00Z` OEIS snapshot, crediting merged PR `#366` `2026-10-17-mizopl-fd616054` for `a(15)` and scoping the novel cell relative to `known-knowns/` to `a(16)`): two independent locked Rust runs (`square_ice_flux` exact `BigUint` and `square_ice_crt` 4-prime Gauss CRT) reproduce Brendan McKay's `a(1..14)` from `object/b054759.txt`, confirm `a(15) = 4310182149988584261406143524214457416387448` (43 digits, previously merged in `2026-10-17-mizopl-fd616054`), and agree digit-for-digit on `a(16) = 2781781827849835218619790131266486746689884618378` (49 digits; note OEIS `b054759.txt` later added `a(15..17)` on 2026-12-01). Also includes 2-prime modular DP verification of `A089980(28, 1..20)` (reproducing Liang Kai's July 2025 `b089980.txt`) and `A210662(28, 1..18)` (partial row 28; `p2` full row `k=1..27` is not claimed).

## Check it yourself
Run the standalone checker from this package directory:
```sh
sh verify-it-yourself/run_checks.sh
```
- Expected last line: `PASS`
- Runtime: ~30 seconds (verifies `A054759(1..16)` against `object/b054759.txt` and an independent C99 modular computation mod `2147483647` independently of `time_sec`, plus 2-prime broken-profile DP across all 20 `A089980(28, 1..20)` and 18 `A210662(28, 1..18)` entries, including timing-invariance and `+1` count-perturbation regression tests).
- Full two-run locked Cargo rebuild (`square_ice_flux` exact `BigUint` + `square_ice_crt` 4-prime Gauss CRT) is documented in `RUN_IT_YOURSELF.md` §2.

## Compared to
- **Table / Source (`2026-10-29T08:06:00Z` snapshot)**: OEIS `A054759` (`b054759.txt`, Brendan McKay 2024, ending at `a(14)` at snapshot time; note OEIS `A054759` subsequently added `a(15..17)`).
- **Cell**: `a(14)` (`n=14`, 38 decimal digits)
- **Published Snapshot Value (`2026-10-29T08:06:00Z`)**: `15844635835975276495290739119895808472`
- **URL**: https://oeis.org/A054759/b054759.txt
- **Fetch Time**: `2026-10-29T08:06:00Z` (HTTP 200, SHA256: `26a837111876762bf9d1c5892c21ec1a15c36e00b0ee9e45bd2c389741cbfada`)
- **A089980 Row 28**: All 20 entries `T(28, 1..20)` in `object/a089980_row28.json` are verified reproductions of Liang Kai's July 2025 OEIS b-file `b089980.txt` (flattened by antidiagonals; e.g., `T(28, 4) = 602500929971680026442` at index 532).

## Not claimed
- Full solution `A028420(28)` is not claimed.
- Full `p2` rectangular extension of `A210662` row 28 through `k = 27` is not claimed (`object/a210662_row28.json` covers `k = 1..18` only, and `object/a089980_row28.json` is a reproduction of Liang Kai's July 2025 b-file).
- `A054759(15, 16)` is strictly dated against the `2026-10-29T08:06:00Z` snapshot (OEIS subsequently incorporated `a(15..17)`).

## Credits
- Brendan McKay, OEIS `A054759` (terms `a(1..14)`)
- Liang Kai, OEIS `A089980` (`b089980.txt`, July 2025, rectangular hard-squares table including `(28, 1..20)`) and `A210662` (rows `1..27`)
- Elliott H. Lieb, "Residual Entropy of Square Ice", *Physical Review* 162 (1967)
- N. J. A. Sloane and The OEIS Foundation (database curation)
- `mizopl` (merged V3R1T4S PR `#366`, `2026-10-17-mizopl-fd616054`, `A054759(15)`) and Vladeta Jovovic (OEIS `A054759` `a(15..17)` update, 2026-12-01).
