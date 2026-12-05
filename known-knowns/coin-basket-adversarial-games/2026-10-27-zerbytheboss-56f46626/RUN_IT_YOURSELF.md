# Run It Yourself — `coin-basket-adversarial-games`

## 1. Quick Verification (Pure Python Standard Library)
To run the standalone schema, `n = 1..6` first-principles check, stored-table check, and Zenodo archive manifest check in under 1 second:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
All first-principles game rules, calibration sequences, p2 terms, and archive manifest verified successfully.
PASS
```

Note: `verify-it-yourself/check_game.py` recomputes minimax values from first principles only for $n = 1..6$, and checks $n \ge 7$ in `object/` and the Zenodo archive manifest against constants hard-coded in the script (plus the conjectured A391538 formula).

## 2. Verifying the Archived `n = 17, 18` Strategy Tables (Partial Win `p2`)
Download the four gzipped binary strategy tables from `https://doi.org/10.5281/zenodo.24733935` (`https://zenodo.org/records/24733935`) into a directory `tables/`, verify checksums, decompress, and run `how-we-built-it/code/verify_bin_tables.rs` across all reachable game states:

```sh
shasum -a 256 tables/a392305_n*.bin.gz
gzip -dk tables/a392305_n*.bin.gz
rustc -O how-we-built-it/code/verify_bin_tables.rs -o verify_bin_tables
./verify_bin_tables tables
```

To regenerate the four `.bin` strategy tables from scratch (`~160s` total):
```sh
rustc -O how-we-built-it/code/generate_bin_tables.rs -o generate_bin_tables
./generate_bin_tables tables
```

## 3. Recomputing the Exact Minimax Values from Source (Compiled Rust)
To rebuild and run the compiled decision-bracket minimax solver from scratch for $n = 17..20$:

```sh
cd how-we-built-it/code
rustc -O -C target-cpu=native solve_a392305.rs -o solve_a392305
./solve_a392305
```

This recomputes the exact minimax margin values $A392305(17)=7, A392305(18)=7, A392305(19)=8, A392305(20)=8$ directly over the quotiented game graph.
