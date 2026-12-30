# Novelty Skeptic Report — `square-grid-lattice-gas-exact-counts-oeis`

context: independent novelty verifier (dated 2026-10-29 A054759(16) vs PR #366 and Dec 1 OEIS)
target_id: square-grid-lattice-gas-exact-counts-oeis
review_utc: 2026-12-30T00:59:32Z

## 1. Claim Scope and Attribution Check
- `README.md`, `panel/gate.md`, `INDEX.csv`, and `the-record-we-beat/record.md` explicitly date partial win `p1` against the `2026-10-29T08:06:00Z` OEIS snapshot (`https://oeis.org/A054759/b054759.txt`, HTTP `200`, `sha256: 26a837111876762bf9d1c5892c21ec1a15c36e00b0ee9e45bd2c389741cbfada`, ending at Brendan McKay's `a(14) = 15844635835975276495290739119895808472`).
- The package credits merged PR `#366` (`known-knowns/square-grid-lattice-gas-exact-counts-oeis/2026-10-17-mizopl-fd616054`, merged `2026-10-21`) for `A054759(15) = 4310182149988584261406143524214457416387448`, records `a(15)` as `table_value` in `INDEX.csv`, and narrows the novel cell relative to merged `known-knowns/` to `p1_a054759_16_dated_2026_10_29` (`A054759(16) = 2781781827849835218619790131266486746689884618378`, `object/a054759_results.json`, `sha256: 80eae7e4f7d07c7bf6f0411151cae9f50a9b05555b92dbc9177e66b948cd1acd`).
- The package discloses the subsequent `2026-12-01` OEIS addition of `a(15..17)` across `README.md`, `panel/gate.md`, and `the-record-we-beat/record.md`.
- Secondary tables are honestly attributed: `A089980(28, 1..20)` (`object/a089980_row28.json`) is credited as a verified reproduction of Liang Kai's July 2025 `b089980.txt` (including `T(28, 4) = 602500929971680026442` at index `532`), and `A210662(28, 1..18)` (`object/a210662_row28.json`) is marked partial, explicitly disclaiming full `p2` (`k = 1..27`) and `A028420(28)`.

## 2. Dated OEIS Snapshot vs. Live OEIS (`2026-12-30`)
- **Original snapshot (`2026-10-29T08:06:00Z`)**: `object/b054759.txt` (`sha256: 26a837111876762bf9d1c5892c21ec1a15c36e00b0ee9e45bd2c389741cbfada`) matches byte-for-byte the OEIS b-file recorded in merged PR `#366` (`the-record-we-beat/snapshot.md`) and ends at `a(14)`. Neither `a(15)` nor `a(16)` was published in OEIS when PR `#832` was opened (`2026-10-29T18:00:38Z`).
- **Live OEIS (`2026-12-30T00:40:00Z`, HTTP `200`)**: `https://oeis.org/A054759/b054759.txt` (`sha256: 01d22ea8c5877010cc0f84e509bdaeab641d355429830ac040fd56b87dfc3820`, also recorded in `the-record-we-beat/record.md`) now lists `a(1..17)`, with `a(15..17)` added on `2026-12-01` by Vladeta Jovovic — 33 days after PR `#832` was filed. Accordingly, `A054759(16)` is no longer unpublished against live OEIS on `2026-12-30`, and stands strictly as a dated `2026-10-29T08:06:00Z` snapshot claim per the maintainer reviews on PR `#832` (`2026-12-27` and `2026-12-29`).

## 3. Repository, Literature, and Pull Request Audit
- **`TROPHY_CASE.md`**: zero rows for `square-grid-lattice-gas-exact-counts-oeis` or `A054759`.
- **Merged `known-knowns/square-grid-lattice-gas-exact-counts-oeis/`**:
  - `2026-10-17-mizopl-fd616054` (PR `#366`, merged `2026-10-21`): holds `A054759(15) = 4310182149988584261406143524214457416387448` (`object/a054759_15.txt`, `sha256: fd616054f7567327589dd9720fd91599613b6a0285484f1c49587a63651f484c`) only; no `a(16)`.
  - `2026-10-18-mizopl-918a1787` (PR `#462`, merged `2026-12-07`): holds `A089980` antidiagonal `d = 79` (`n = 3160..3239`, `p2`); does not cover `A054759`.
  - No merged package in `known-knowns/` holds `A054759(16)`.
- **Closed and open V3R1T4S PRs**:
  - Closed PRs `#782` (`2026-10-26`) and `#951` (`2026-11-04`) claimed `A054759(15)` only and were closed as duplicates of `#366`.
  - **Open draft PR `#459` caveat**: Draft PR `#459` (`known-knowns/square-grid-lattice-gas-exact-counts-oeis/2026-10-18-mikhaillevit1987-e0c37398`, opened `2026-10-18T19:32:22Z`, 11 days before PR `#832`) also reports `A054759(16) = 2781781827849835218619790131266486746689884618378` (plus unpanelled `a(17)`), but remains an unmerged draft with `PROMISING` gate status, mismatched `SHA256SUMS`, and no contributor updates since `2026-10-29T17:47:42Z`. Priority between stalled draft `#459` and this replacement draft rests with the maintainer.
- **Recent literature (arXiv API, `2026-12-30T00:58Z`, HTTP `200`)**: Queries for `A054759`, `"Eulerian orientations" AND torus`, and `"square ice" AND torus` returned `0` preprints.
- **Attribution note**: Inside `object/a054759_results.json` (kept byte-identical to preserve the maintainer-requested `80eae7e4` digest prefix), legacy status strings for `n = 15, 16` are superseded by the dated, scoped statements in `README.md`, `INDEX.csv`, `panel/gate.md`, and `the-record-we-beat/record.md`.

## 4. Verdict
Under the explicitly dated `2026-10-29T08:06:00Z` snapshot scope directed by the maintainer reviews on PR `#832`, the package is honest, accurately scoped to `A054759(16)` as the novel cell relative to merged `known-knowns/` (crediting merged PR `#366` for `a(15)`, attributing `A089980(28, 1..20)` as reproduction, disclaiming `p2` and `A028420(28)`, and disclosing the `2026-12-01` OEIS `a(15..17)` update and stalled draft PR `#459`).

pass: true
