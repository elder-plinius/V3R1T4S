# Criterion Skeptic Review — `square-grid-lattice-gas-exact-counts-oeis`

context: subagent-criterion-skeptic (fresh context)
target_id: square-grid-lattice-gas-exact-counts-oeis
review_utc: 2026-12-29T17:56:41Z

## 1. Bank Entry vs. Package Claim Alignment
- Package (`README.md`, `panel/gate.md`, `INDEX.csv`) claims only `p1` (`A054759(15, 16)`) dated to the `2026-10-29T08:06:00Z` OEIS `b054759.txt` snapshot, explicitly disclaiming `p2` (full Row 28 `k=1..27`) and `A028420(28)`.
- Growth constant consistency vs Lieb's constant `(4/3)^(3/2) ~ 1.53960072`: `W_15 = 1.54698694` (`0.48%`), `W_16 = 1.54609308` (`0.42%`), second-difference `1.53895975` (`n=15`, `4.16e-4 < 1e-3`) and `1.54030612` (`n=16`, `4.58e-4 < 1e-3`).

## 2. Locked Build, Explicit Paths, and Two Independent Runs
- Locked Cargo build (`how-we-built-it/Cargo.toml` + `how-we-built-it/Cargo.lock`) builds cleanly with `--release --locked`.
- Both `square_ice_flux.rs` (exact `BigUint`, DFS adjacency, full-torus trace) and `square_ice_crt.rs` (4-prime 56-bit Gauss CRT, column-DP adjacency, half-torus symmetric trace) require explicit `--bfile` and `--out` CLI flags (exit code `2` if omitted, zero hardcoded fallback).
- Timing-independent verification in `verify-it-yourself/check_lattice.py` passes with `+1 ms` runtime perturbation and rejects `+1` perturbations on `a(15)`, `a(16)`, `A089980(28, 4)`, and `A210662(28, 4)`. Package ID uses digest prefix `80eae7e4`.

pass: true
