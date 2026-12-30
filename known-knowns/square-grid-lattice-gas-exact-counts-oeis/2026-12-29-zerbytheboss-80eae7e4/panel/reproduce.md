# Reproduce Skeptic Report — `square-grid-lattice-gas-exact-counts-oeis`

context: independent reproduction verifier (offline locked Cargo dual-solver & C99 audit)
target_id: square-grid-lattice-gas-exact-counts-oeis
review_utc: 2026-12-29T17:57:15Z

## Reproduction Audit

1. **Package Verification Gate (`sh verify-it-yourself/run_checks.sh`)**:
   - Exited with code `0` and printed `PASS`.
   - Lens 1: `a(1..14)` reproduced against `object/b054759.txt`, and all 16 terms `a(1..16)` verified modulo `2147483647`.
   - Lieb constant convergence: `W15=1.546987 (0.48%)`, `W16=1.546093 (0.42%)`.
   - Lens 2: `A089980` Row 28 (`k=1..20`) and `A210662` Row 28 (`k=1..18`) verified modulo `(2147483647, 2147483629)`.

2. **Offline Rust Build, Dual-Solver Parity (`n=1..14`), and Object SHA-256 Check**:
   - Built release binaries offline and locked (`cargo build --manifest-path how-we-built-it/Cargo.toml --release --locked --offline`).
   - Executed `square_ice_flux --bfile object/b054759.txt` and `square_ice_crt --bfile object/b054759.txt`; both recovered `a(1..14)` and agreed on `a(15)` and `a(16)` digit-for-digit against `object/a054759_results.json`.
   - `object/a054759_results.json` SHA-256: `80eae7e4f7d07c7bf6f0411151cae9f50a9b05555b92dbc9177e66b948cd1acd` (prefix `80eae7e4`).

3. **Runtime Independence & Count-Perturbation Regression Checks (`verify-it-yourself/check_lattice.py`)**:
   - Adding `+1 ms` (`+0.001`) to `time_sec` passed `verify_a054759_results`.
   - Adding `+1` to `a(15)`, `a(16)`, `A089980(28, 4)`, or `A210662(28, 4)` failed.

pass: true
