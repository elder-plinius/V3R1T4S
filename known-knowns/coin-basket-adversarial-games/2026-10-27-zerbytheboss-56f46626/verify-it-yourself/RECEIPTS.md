# Receipts: Standalone Game Verifier Output

Command run:
```bash
sh verify-it-yourself/run_checks.sh
```

Actual stdout:
```text
All first-principles game rules, calibration sequences, p2 terms, and archive manifest verified successfully.
PASS
```

Exit code: `0`
Execution time: ~0.1s

Scope note:
- `verify-it-yourself/check_game.py` recomputes both games from first principles only for `n = 1..6`.
- For `n >= 7`, `check_game.py` checks `object/A392305_table.json` (`n = 7..20`), `object/A391538_table.json` (`n = 7..21`), and the Zenodo strategy-table archive metadata (`doi:10.5281/zenodo.24733935`, `n = 17, 18` placer and presenter `.bin.gz` filenames, byte sizes, SHA-256 digests, and rule/state counts) against constants hard-coded inside `check_game.py` (and verifies that `object/A391538_table.json` matches $\lfloor n(n-1)/6 \rfloor + n$ for `n = 5..21`).
- Recomputing `n >= 7` minimax values and generating or walking the full `n = 17, 18` two-sided strategy tables against all reachable states requires compiling and running the Rust tools in `how-we-built-it/code/` (`solve_a392305.rs`, `generate_bin_tables.rs`, and `verify_bin_tables.rs`).

## Full-Graph Rust Verification Receipts (Archived Tables)
Running `how-we-built-it/code/verify_bin_tables.rs` against the uncompressed tables from `https://doi.org/10.5281/zenodo.24733935`:
```text
n=17 PLACER VERIFIED: 99496 rules, 35562 visited states, 1844 terminal states, margin >= 7 in 24.050583ms
n=17 PRESENTER VERIFIED: 7701820 rules, 7701971 visited states, 151 terminal states, margin <= 7 in 23.937914334s
n=18 PLACER VERIFIED: 241387 rules, 84037 visited states, 2308 terminal states, margin >= 7 in 173.880916ms
n=18 PRESENTER VERIFIED: 25985878 rules, 25986077 visited states, 199 terminal states, margin <= 7 in 87.964250625s
```
