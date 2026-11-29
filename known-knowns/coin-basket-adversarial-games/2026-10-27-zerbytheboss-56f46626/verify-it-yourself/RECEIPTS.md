# Receipts: Standalone Game Verifier Output

Command run:
```bash
sh verify-it-yourself/run_checks.sh
```

Actual stdout:
```text
All first-principles game rules, calibration sequences, and new terms verified successfully.
PASS
```

Exit code: `0`
Execution time: ~0.1s

Scope note:
- `verify-it-yourself/check_game.py` recomputes both games from first principles only for `n = 1..6`.
- For `n >= 7`, `check_game.py` checks `object/A392305_table.json` (`n = 7..20`) and `object/A391538_table.json` (`n = 7..21`) against values hard-coded inside `check_game.py` (and verifies that `object/A391538_table.json` matches $\lfloor n(n-1)/6 \rfloor + n$ for `n = 5..21`).
- Recomputing `n >= 7` from scratch requires compiling and running the Rust solvers in `how-we-built-it/code/`.
