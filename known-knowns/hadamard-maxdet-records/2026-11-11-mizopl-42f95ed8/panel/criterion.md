# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 117`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 117`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=117`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=117`, `file = object/M117.txt`, `sha256 = 42f95ed8b8e5f4e621f80d9cf82e3b092a02ab210f6dc649ccc18f09e14e35f9`), `object/` holds only order `n = 117` artifacts, and `verify-it-yourself/verify.py` verifies `object/M117.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M117.txt` is an explicit `117 x 117` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^116` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 233 * 116^116` (Barba ratio `0.756779`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
