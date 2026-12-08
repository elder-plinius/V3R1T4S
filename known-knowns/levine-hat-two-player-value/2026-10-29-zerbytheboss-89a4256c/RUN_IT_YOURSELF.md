# Run It Yourself — levine-hat-two-player-value

Exact reproduction commands from this folder in a fresh shell.

## 1. Fast Standalone Verification (< 1 second)
Run the pure Python checker from this package folder:
```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```
Verified V_{2,4} optimal strategy: 89/256 wins = 89/256 = 0.3476562500
All calibrations h=1..3 verified.
All 11 Bouquet comparator table entries mathematically verified.
Independent simulation complete: 256/256 games matched.
PASS
```

## 2. Rebuilding the Certificate from Scratch
`how-we-built-it/canonical_search.rs` uses `rayon`, `serde`, and `serde_json`, which are pinned in `how-we-built-it/Cargo.toml` (`rayon = "=1.12.0"`, `serde = "=1.0.229"` with `derive`, and `serde_json = "=1.0.154"`). Plain `rustc` cannot resolve those crates; build and run via Cargo from `how-we-built-it/`:
```sh
cd how-we-built-it
cargo build --release
cargo run --release
```

Running `cargo run --release` from `how-we-built-it/` evaluates all 178,973,355 canonical restricted growth string states (covering all $4^{16} = 4,294,967,296$ Player 1 strategies with exact optimal Player 2 best response) and writes two files to the parent directory:
- `../lens1_bucket_reduction_output.json`
- `../lens1_certificate_log.txt`

The certificate archived at `object/v24_exact_certificate.json` is the recorded copy of `../lens1_bucket_reduction_output.json` (moved/copied into `object/v24_exact_certificate.json` so `verify-it-yourself/check_v24.py` can check it). Re-running reproduces the exact maximum win count (`89` out of `256`), exact rational value (`89/256`), canonical count attaining `89` wins (`1,152`), node and prune counts, calibrations (`h = 1..3`), and comparator table; only wall-clock `elapsed_seconds` and which of the `1,152` optimal witnesses is stored last can vary across parallel runs.

- Recorded certificate run time (`v24_certificate.elapsed_seconds` in `object/v24_exact_certificate.json`): `5.17 s` (`5.16837375 s`).
- Output confirms max wins = `89` out of `256` with `1,152` attaining canonical strategies and no strategy attaining $\ge 90$ wins.
