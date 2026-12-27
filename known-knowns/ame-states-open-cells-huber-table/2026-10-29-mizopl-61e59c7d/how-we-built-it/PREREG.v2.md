# Pre-Registration v2 — Independent Standalone Verification Plan (`2026-10-29-mizopl-61e59c7d`)

frozen_utc: 2026-12-27T18:32:28Z
target_id: ame-states-open-cells-huber-table
claim_tier: CONFIRMED_PARTIAL
partial_win: p2
original_prereg: how-we-built-it/PREREG.md (preserved unmodified, sha256: 64d6e0c47e7b4e3492102e6662bde505a792c9f2282a389c1fbacd116dabf9b0)
null_test: not needed because this Partial Win p2 claim is a deterministic 1,008-cell Huber-Wyderka table-maintenance audit and exact finite-field symplectic cut-rank and purity verification against pinned external sources (not a statistical search, cipher, period, language, or "beats chance" claim); deterministic impurity controls ([[15,0,8]]_5 and pre-2026-10-21 [[15,0,8]]_7), zero-shift and 400-vector random F_5^9 controls (seed 42), and explicit negative-mutation checks are still executed on every check run.

## 1. Criterion Verbatim (`p2`)

> "A table-maintenance audit identifying all blank cells in the Huber-Wyderka table that are already settled by existing entries in `codetables.de` or recent literature, with machine-verifiable citations and parameter mappings."

## 2. Why `PREREG.v2.md` Is Added (Preserving `PREREG.md`)

In review of PR `#841`, two verification-independence gaps were identified in the original package:

1. `verify-it-yourself/check_ame_claim.py` imported `how-we-built-it/audit_huber_wyderka.py` and compared `object/huber_wyderka_settled_blanks_audit.json` against `verify_and_build_audit()`, allowing a shared transcription error in the builder to survive regeneration.
2. `how-we-built-it/PREREG.md` omitted the explicit `null_test:` declaration required by `kit/RUN.md` step 3b.

Per `kit/RUN.md` step 3b, the original `how-we-built-it/PREREG.md` is preserved verbatim without modification, and this timestamped `PREREG.v2.md` freezes the independent rerun plan before execution.

## 3. Independent Rerun & Falsification Plan

1. **Zero-Builder-Import Standalone Checker (`verify-it-yourself/check_ame_claim.py`):**
   - Rewrite `verify-it-yourself/check_ame_claim.py` using Python 3 standard library only, with zero imports or reads of `how-we-built-it/audit_huber_wyderka.py`.
2. **Direct Verification Against the 17 Pinned External Sources (`--fetch-pinned-sources` and `--sources-dir`):**
   - Verify exact byte sizes and SHA-256 digests of all 17 pinned sources recorded in `object/huber_wyderka_settled_blanks_audit.json` (using pinned commit `d9f6ffa8dd7fc2b8b597dd1f7a824d27b12b88af` for `FormalConjectures/OpenQuantumProblems/35.lean`).
   - Parse `https://tp.nt.uni-siegen.de/ame/table.html` (`sha256: e71dda90...`) directly from its Bokeh `ColumnDataSource` to independently confirm all `485` populated cells (`73` `Yes`, `379` `No (Scott)`, `30` `No (Shadow)`, `1` `No`, `2` `Unknown` at `(8, 6)` and `(11, 3)`) and `523` blank cells (`1,008` total), and confirm all `23` `settled_positive_blank_cells` fall strictly in blank cells.
   - Parse the 7 live `codetables.de` stabilizer matrices (`D4_n11_k0`, `D5_n9_k0`, `D5_n11_k0`, `D5_n13_k0`, `D5_n14_k0`, `D5_n15_k0`, `D7_n15_k0`), reconstruct the pre-`2026-10-21` direct-sum `[[15, 0, 8]]_7` matrix directly from `codetables_D7_n14_k0` (`[[14, 0, 8]]_7` (+) coordinate-14 stabilizer), verify the upper bounds on `D3_n11_k0` (`d <= 5 < 6`) and `D4_n8_k0` (`d = 4 < 5`), and confirm `niketp03/atlas-fc-verified` and `KitaKen1/ame-11-10-lean` inside pinned `35.lean`.
   - In default offline mode (`bash verify-it-yourself/run_checks.sh`), enforce both exact canonical SHA-256 fingerprints derived independently from those raw pinned sources and full first-principles finite-field / integer recomputation from the saved object.
3. **First-Principles Mathematical Verification:**
   - Recompute the exact integer Scott bound $A_{\lfloor n/2 \rfloor + 2}$ across all `1,008` cells (`0` unrecorded violations across all `525` blank/unknown cells).
   - Recompute pairwise symplectic commutativity (`0` non-commuting pairs) and exhaustive $\binom{n}{\lfloor n/2 \rfloor}$ symplectic cut ranks across all `8` stabilizer matrices (`25,503` total cuts), confirming `0` bad cuts for all `6` pure codes, `190 / 6,435` bad cuts (`w_pure = 7 < 8`, row 9 support `[4, 8, 9, 11, 12, 13, 14]`) for `[[15, 0, 8]]_5`, and `3,003 / 6,435` bad cuts (`w_pure = 1 < 8`, row 14 support `[14]`) for pre-`2026-10-21` `[[15, 0, 8]]_7`.
   - Recompute all literature certificates (`AME(7, 6)`, `AME(7, 10)`, `AME(12, 5)` 923 $\mathbb{F}_{25}$ minors + Hermitian self-duality, `[[11, 1, 6]]_5`, `AME(11, 10)`, `AME(9, 10)`) and all null/perturbation controls (`0 / 72`, `0 / 129`, `0 / 400` random $\mathbb{F}_5^9$ vectors with `seed = 42`, max survival `69 / 72`).
4. **Mandatory Negative-Mutation Rejections (`--self-test-mutations`, also executed by `run_checks.sh`):**
   - Reject changing `(8, 6)` from `Unknown` to `Yes` (even when `status_counts`, `unknown_cells`, and `blank_or_unknown_cells` are mutated consistently).
   - Reject promoting impure `[[15, 0, 8]]_5` (`(15, 5)`) into `settled_positive_blank_cells` or falsifying its purity/bad-cut counts.
   - Reject promoting the pre-`2026-10-21` impure direct-sum `[[15, 0, 8]]_7` matrix as pure (either by replacing `D7_n15_k0_2026_10_21_cyclic` with the direct-sum matrix or by falsifying its `bad_cuts` / `impure_codetables_false_positives` record).
   - Reject corrupting any entry of a certified pure stabilizer matrix.
5. **Acceptance Threshold:**
   - Both `bash verify-it-yourself/run_checks.sh` (offline + `--self-test-mutations`) and `python3 verify-it-yourself/check_ame_claim.py --fetch-pinned-sources --self-test-mutations` (live 17-source verification) must exit `0` with final line `PASS`, and `kit/check_run.py --package` must print `CHECK_RUN: PASS` with refreshed `SHA256SUMS` and zero changes to `object/huber_wyderka_settled_blanks_audit.json` (`61e59c7d...`).
