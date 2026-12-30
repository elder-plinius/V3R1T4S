# Record We Beat — `square-grid-lattice-gas-exact-counts-oeis`

target_id: square-grid-lattice-gas-exact-counts-oeis
table_url: https://oeis.org/A054759/b054759.txt
reverified_utc: 2026-12-30T00:40:41Z
reverified_http_status: 200
reverified_page_sha256: 01d22ea8c5877010cc0f84e509bdaeab641d355429830ac040fd56b87dfc3820
fetch_time: 2026-10-29T08:06:00Z
http_status: 200
page_sha256: 26a837111876762bf9d1c5892c21ec1a15c36e00b0ee9e45bd2c389741cbfada

## Published Incumbent Status
- Primary Reference: Brendan McKay, OEIS A054759: "Number of Eulerian orientations of the n X n torus grid graph; or number of configurations in square ice model on n X n torus with periodic boundary conditions at ice point" (18 Apr 2024).
- Status Source: OEIS b-file b054759.txt retrieved 2026-10-29T08:06:00Z (HTTP 200).
- Published Record:
  - Sequence previously computed through $n = 14$:
    $a(14) = 15844635835975276495290739119895808472$ (38 decimal digits).
  - Terms for $n \ge 15$ were open.
- Resolution: This package delivers:
  1. Partial Win `p1` (dated against the `2026-10-29T08:06:00Z` snapshot; merged PR `#366` `2026-10-17-mizopl-fd616054` already holds `a(15)` in `known-knowns/`, leaving `a(16)` as the novel cell relative to merged `known-knowns/`, and live OEIS `b054759.txt` subsequently added `a(15..17)` on 2026-12-01): exact reproduction of $a(1..14)$ and two-run verification (`square_ice_flux` exact `BigUint` + `square_ice_crt` 4-prime Gauss CRT) of:
     - $a(15) = 4310182149988584261406143524214457416387448$ (43 decimal digits)
     - $a(16) = 2781781827849835218619790131266486746689884618378$ (49 decimal digits)
     with per-site growth constants $W_{15} \approx 1.5469869$ and $W_{16} \approx 1.5460931$ converging monotonically to Lieb's square ice entropy constant $(4/3)^{1.5} \approx 1.5396007$.
  2. Verified Row 28 tables (`p2` full row `k=1..27` is not claimed): 2-prime modular DP verification of `A089980(28, 1..20)` (reproducing Liang Kai's July 2025 `b089980.txt`) and partial `A210662(28, 1..18)`.
