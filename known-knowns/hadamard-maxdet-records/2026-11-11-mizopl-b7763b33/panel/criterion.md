# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 89`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 89`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=89`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=89`, `file = object/M089.txt`, `sha256 = b7763b3336d5852105538221d915399dbefdec36b02b5c569bcd076af8a63ec6`), `object/` holds only order `n = 89` artifacts, and `verify-it-yourself/verify.py` verifies `object/M089.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M089.txt` is an explicit `89 x 89` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^88` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 177 * 88^88` (Barba ratio `0.772145`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
