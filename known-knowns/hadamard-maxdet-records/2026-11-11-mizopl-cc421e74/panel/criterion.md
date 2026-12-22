# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 93`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 93`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=93`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=93`, `file = object/M093.txt`, `sha256 = cc421e742b8cbab33385f5a449fa77b6162eba44a4901457af757e3722461c1e`), `object/` holds only order `n = 93` artifacts, and `verify-it-yourself/verify.py` verifies `object/M093.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M093.txt` is an explicit `93 x 93` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^92` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 185 * 92^92` (Barba ratio `0.776770`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
