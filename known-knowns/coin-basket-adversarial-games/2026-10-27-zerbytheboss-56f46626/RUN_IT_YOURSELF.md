# Run It Yourself — `coin-basket-adversarial-games`

## 1. Quick Verification (Pure Python Standard Library)
To run the standalone schema, `n = 1..6` first-principles check, and stored-table check in under 1 second:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
All first-principles game rules, calibration sequences, and new terms verified successfully.
PASS
```

Note: `verify-it-yourself/check_game.py` recomputes minimax values from first principles only for $n = 1..6$, and checks $n \ge 7$ in `object/` against numbers hard-coded in the script (plus the conjectured A391538 formula).

## 2. Recomputing the Exact Minimax Values from Source (Compiled Rust)
To rebuild and run the compiled decision-bracket minimax solver from scratch for $n = 17..20$:

```sh
cd how-we-built-it/code
rustc -O -C target-cpu=native solve_a392305.rs -o solve_a392305
./solve_a392305
```

This recomputes the exact minimax margin values $A392305(17)=7, A392305(18)=7, A392305(19)=8, A392305(20)=8$ directly over the quotiented game graph.
