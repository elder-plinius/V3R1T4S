# Skeptic 3 — Target Criterion & Hygiene Audit (`criterion.md`, `n = 109`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 109`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=109`
- `criterion_checked`: `bank/targets.json (id: hadamard-maxdet-records) and kit/SUBMIT.md Section 1`

## Audit Findings

1. **One Cell Per Package (`kit/SUBMIT.md` Section 1):** `INDEX.csv` contains exactly one data row (`cell = n=109`, `file = object/M109.txt`, `sha256 = 1fccabd94b96c84918d52a1b7d1f19073c5e9a096fc63bf93d7896d683926e7a`), `object/` holds only order `n = 109` artifacts, and `verify-it-yourself/verify.py` verifies `object/M109.txt` independently without requiring any other order.
2. **Exact Win Rule & Barba Upper Bound:** `object/M109.txt` is an explicit `109 x 109` `{-1, +1}` matrix with exact integer `|det(X)|` divisible by `2^108` verified via Bareiss, 14-prime CRT, and SymPy Bareiss, strictly exceeding all baseline records at verification time (`2026-11-10`) and strictly satisfying `|det(X)|^2 < 217 * 108^108` (Barba ratio `0.776900`).
3. **Hygiene & Scope Honesty:** Zero third-party files are copied into `object/` or `the-record-we-beat/`; `README.md` quotes `panel/gate.md`'s `confirmed_scope` verbatim under `## What`; and no optimality claim is made.

pass: true
